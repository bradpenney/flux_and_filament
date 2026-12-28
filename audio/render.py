#!/usr/bin/env python3
"""Narrate articles: spoken scripts in audio/scripts/ -> MP3s in the private R2 bucket flux-audio.

    cd audio && poetry run python render.py radio/feedlines      # render, encode, upload one script
    cd audio && poetry run python render.py --all                # every script whose text changed
    cd audio && poetry run python render.py --no-upload KEY ...  # render only (background jobs have no network)
    cd audio && poetry run python render.py --upload-only KEY ...  # then upload what was rendered
    python3 audio/render.py --check                              # stdlib only: fail if any MP3 is stale
    python3 audio/render.py --accept KEY ...                     # the article changed, but not what's spoken

A script is plain text, one spoken paragraph per block. Lines starting with '#' are spoken
headings, with a longer pause around them; '[pause N]' is N seconds of silence. Front matter
gives the title and the article it was written from.

The voice is Kokoro (kokoro-onnx, on the CPU), British male "bm_george" (Brad's pick, 2026-12-23).
Model files live in ~/.cache/flux-audio. Output: 64 kbps mono MP3, about 0.5 MB a minute.

src/data/audio.json is the manifest the site reads: for each article path, the script's hash,
the hash of the article it was narrated from ("source"), the voice, the duration and the size.
--check fails `npm run check` in two cases:
  - the script changed since its MP3 was rendered: render it again;
  - the ARTICLE changed since it was narrated (Brad, 2026-12-23: "if the article changes, the
    audio gets regenerated"): bring audio/scripts/<key>.md in line with the article and render
    it, or, if the edit changes nothing that's spoken (a link, a typo in a figure caption), run
    --accept <key> to record the article as narrated as it stands.
The same check runs as a git pre-commit hook (.githooks/pre-commit; enable in a fresh clone with
`git config core.hooksPath .githooks`). The build can't render (no Kokoro, no R2 key on Cloudflare), so components/Listen.astro repeats
the source check at build time and tells listeners when a narration predates the article's edit.

Uploads read ~/.config/flux-audio/r2.env (R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY,
a token limited to the flux-audio bucket) and hand them to rclone through its environment; they
are never printed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SCRIPTS = HERE / "scripts"
OUT = HERE / "out"                      # local MP3s, gitignored
MANIFEST = ROOT / "src" / "data" / "audio.json"
MODEL = Path.home() / ".cache" / "flux-audio"
CREDS = Path.home() / ".config" / "flux-audio" / "r2.env"
BUCKET = "flux-audio"

VOICE, LANG, SPEED = "bm_george", "en-gb", 1.0
GAP, HEADING_GAP = 0.55, 1.1           # seconds of silence after a paragraph, and around a heading

# Words Kokoro's dictionary reads wrongly, and the spelling that makes it say them right.
# Scripts keep the real word; this is applied at render time. The hash covers the text as
# spoken, so a new entry marks only the scripts that contain the word as stale.
# Test a word first: Kokoro(...).tokenizer.phonemize("word", "en-gb").
SAY_AS = {
    "coax": "co-ax",    # the verb "to coax" rhymes with hoax; the cable is co-axe
    "penticton": "pen-tikton",  # stress on the second syllable, as said in B.C., not PEN-tik-ton
    "kilohms": "kill-ohms",     # KILL-ohms, not KY-lohms
    "kilohm": "kill-ohm",
    "kirchhoff": "kirkoff",     # KUR-koff, not KER-choff
    "mho": "moe",               # the unit, not M H O
    "nichrome": "nye-chrome",
    "alnico": "al-nickoh",      # AL-nih-koh
    "toroidal": "toe-roydal",   # tor-OY-dal
    "thévenin": "tayvenan",     # French TAY-vuh-nan, not an English th
    "digipeater": "didgy-peater",  # not dig-EYE-pater
    "digipeaters": "didgy-peaters",
    "janka": "yanka", "basswood": "bas-wood", "niosh": "nye-osh", "vicat": "vee-kah", "kudo": "koo-doh", "whmis": "wiz-miss",  # YANG-ka; the fish, not the voice
    "desoldering": "dee-soldering", "desoldered": "dee-soldered", "pasty": "pay-stee",
    "schottky": "shot-key", "zener": "zeener",
    "mosfet": "moss-fet", "mosfets": "moss-fets",
    "varactor": "vuh-rack-tor", "varactors": "vuh-rack-tors",
    "debounce": "dee-bounce", "debouncing": "dee-bouncing",
    "millis": "mill-iss",
}
SAY_RE = re.compile(r"\b(" + "|".join(map(re.escape, SAY_AS)) + r")\b", re.IGNORECASE)


def say_as(text: str) -> str:
    def swap(m: re.Match) -> str:
        out = SAY_AS[m.group(0).lower()]
        return out[0].upper() + out[1:] if m.group(0)[0].isupper() else out
    return ACRONYM_RE.sub(lambda m: ACRONYMS[m.group(0)], SAY_RE.sub(swap, text))


# Words no spelling fixes: the sounds the dictionary gives, and the right ones. "Linux" came out as
# "lin-UHKS", its second half as strong as its first (Brad, 2026-12-27).
SOUNDS = {"linux": ("lˈɪnʌks", "lˈɪnɪks")}

# Acronyms with the letter A in them. Spelled with spaces, "A R R L", Kokoro reads that A as the
# article "a"; "eh" makes it say the letter. Case-sensitive, so the verb "am" is left alone, and
# a real article before an acronym ("a V H F signal") stays an article. Scripts write these
# unspaced; in a call sign, a script writes the letter itself as "eh" ("V eh one X Y Z").
ACRONYMS = {
    "AC": "eh C",
    "AFSK": "eh F S K",
    "ACS": "eh C S",
    "ADC": "eh D C",
    "ADS": "eh D S",
    "AGC": "eh G C",
    "AIS": "eh I S",
    "ALC": "eh L C",
    "AM": "eh M",
    "APRS": "eh P R S",
    "ARQ": "eh R Q",
    "AX": "eh X",
    "ARRL": "eh R R L",
    "EMCAB": "E M C eh B",
    "IARU": "I eh R U",
    "IARP": "I eh R P",
    "RAC": "R eh C",
    "SAR": "S eh R",
    "SMA": "S M eh",
    "ATmega328P": "eh T mega three twenty-eight P",
}
ACRONYM_RE = re.compile(r"\b(" + "|".join(ACRONYMS) + r")\b")


def parse(text: str) -> tuple[dict, list[tuple[str, object]]]:
    """Front matter, then ('say', text) / ('heading', text) / ('pause', seconds) items."""
    meta = {}
    if text.startswith("---\n"):
        head, text = text[4:].split("\n---\n", 1)
        for line in head.splitlines():
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip()
    items = []
    for block in re.split(r"\n\s*\n", text.strip()):
        block = " ".join(block.split())
        if m := re.fullmatch(r"\[pause (\d+(?:\.\d+)?)\]", block):
            items.append(("pause", float(m.group(1))))
        elif block.startswith("#"):
            items.append(("heading", say_as(block.lstrip("#").strip())))
        elif block:
            items.append(("say", say_as(block)))
    return meta, items


def digest(text: str) -> str:
    """Hash of what is spoken (after SAY_AS) and how: voice, language, speed, and the title in the MP3's tags."""
    meta, items = parse(text)
    spoken = json.dumps([meta.get("title", ""), items], ensure_ascii=False)
    sounds = "".join(right for word, (_, right) in SOUNDS.items() if word in spoken.lower())
    return hashlib.sha256(f"{VOICE}|{LANG}|{SPEED}|{spoken}{sounds}".encode()).hexdigest()[:16]


def article_hash(key: str) -> str:
    """Hash of an article's body (front matter left out), as Listen.astro computes it at build time."""
    text = (ROOT / "src" / "content" / f"{key}.md").read_text()
    if text.startswith("---\n"):
        text = text[4:].split("\n---\n", 1)[1]
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def load_manifest() -> dict:
    return json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {}


def key_of(script: Path) -> str:
    """radio/feedlines (the R2 key without .mp3, and the article's path without slashes)."""
    return script.relative_to(SCRIPTS).with_suffix("").as_posix()


def render(script: Path) -> dict:
    import numpy as np  # noqa: PLC0415 - only the render path needs the heavy imports
    import soundfile as sf  # noqa: PLC0415
    import onnxruntime as rt  # noqa: PLC0415
    from kokoro_onnx import Kokoro  # noqa: PLC0415

    text = script.read_text()
    meta, items = parse(text)
    opts = rt.SessionOptions()
    opts.intra_op_num_threads = 3
    opts.enable_cpu_mem_arena = False  # its pool grows with every new sentence length and never shrinks:
    opts.enable_mem_pattern = False    # it took server1 down (2026-12-26)
    session = rt.InferenceSession(str(MODEL / "kokoro-v1.0.onnx"), opts, providers=["CPUExecutionProvider"])
    kokoro = Kokoro.from_session(session, str(MODEL / "voices-v1.0.bin"))
    rate = 24000
    silence = lambda s: np.zeros(int(rate * s), dtype=np.float32)  # noqa: E731
    parts = [silence(0.4)]
    for i, (kind, value) in enumerate(items):
        if kind == "pause":
            parts.append(silence(value))
            continue
        said = kokoro.tokenizer.phonemize(value, LANG)
        for wrong, right in SOUNDS.values():
            said = said.replace(wrong, right)
        samples, rate = kokoro.create(said, voice=VOICE, speed=SPEED, lang=LANG, is_phonemes=True)
        if kind == "heading":
            parts += [silence(HEADING_GAP - GAP), samples.astype(np.float32), silence(HEADING_GAP)]
        else:
            parts += [samples.astype(np.float32), silence(GAP)]
        print(f"  {i + 1}/{len(items)}", end="\r", flush=True)
    audio = np.concatenate(parts)
    OUT.mkdir(exist_ok=True)
    mp3 = OUT / f"{key_of(script).replace('/', '__')}.mp3"
    with tempfile.NamedTemporaryFile(suffix=".wav") as wav:
        sf.write(wav.name, audio, rate)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav.name, "-ac", "1", "-b:a", "64k",
                        "-metadata", f"title={meta.get('title', key_of(script))}",
                        "-metadata", "artist=Flux & Filament", "-metadata", "album=Flux & Filament",
                        str(mp3)], check=True)
    seconds = round(len(audio) / rate)
    print(f"  {key_of(script)}: {seconds // 60}:{seconds % 60:02d}, {mp3.stat().st_size / 1e6:.1f} MB")
    return {"hash": digest(text), "source": article_hash(key_of(script)), "voice": VOICE, "seconds": seconds, "bytes": mp3.stat().st_size,
            "title": meta.get("title", ""), "file": mp3}


def upload(mp3: Path, key: str) -> None:
    env = dict(os.environ)
    for line in CREDS.read_text().splitlines():
        k, _, v = line.partition("=")
        if k.strip():
            env[k.strip()] = v.strip()
    env.update({
        "RCLONE_CONFIG_R2_TYPE": "s3", "RCLONE_CONFIG_R2_PROVIDER": "Cloudflare",
        "RCLONE_CONFIG_R2_ACCESS_KEY_ID": env["R2_ACCESS_KEY_ID"],
        "RCLONE_CONFIG_R2_SECRET_ACCESS_KEY": env["R2_SECRET_ACCESS_KEY"],
        "RCLONE_CONFIG_R2_ENDPOINT": f"https://{env['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com",
        "RCLONE_CONFIG_R2_NO_CHECK_BUCKET": "true",
    })
    r = subprocess.run(["rclone", "copyto", "--header-upload", "Content-Type: audio/mpeg", str(mp3),
                        f"r2:{BUCKET}/{key}.mp3"], env=env, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"upload failed for {key} (rclone exit {r.returncode}); output withheld, it may hold the endpoint")
    print(f"  uploaded {key}.mp3")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("keys", nargs="*", help="scripts to render, as section/slug")
    ap.add_argument("--all", action="store_true", help="render every script whose text changed")
    ap.add_argument("--check", action="store_true", help="fail if any script differs from its rendered MP3; render nothing")
    ap.add_argument("--accept", action="store_true",
                    help="record the articles as narrated as they stand (an edit that changes nothing spoken)")
    ap.add_argument("--no-upload", action="store_true", help="render locally only")
    ap.add_argument("--upload-only", action="store_true",
                    help="upload already-rendered MP3s from audio/out/ (after a --no-upload render, e.g. in the background)")
    args = ap.parse_args()

    manifest = load_manifest()
    scripts = sorted(SCRIPTS.rglob("*.md"))
    if args.check:
        stale = [key_of(s) for s in scripts if manifest.get(f"/{key_of(s)}/", {}).get("hash") != digest(s.read_text())]
        orphans = [k for k in manifest if not (SCRIPTS / f"{k.strip('/')}.md").exists()]
        for k in stale:
            print(f"audio: stale or never rendered: {k} (cd audio && poetry run python render.py {k})")
        for k in orphans:
            print(f"audio: in the manifest with no script: {k}")
        moved = [key_of(s) for s in scripts if key_of(s) not in stale
                 and manifest[f"/{key_of(s)}/"].get("source") != article_hash(key_of(s))]
        for k in moved:
            print(f"audio: the article changed since it was narrated: {k} (update audio/scripts/{k}.md and render it, "
                  f"or if nothing spoken changed: python3 audio/render.py --accept {k})")
        if not stale and not orphans and not moved:
            print(f"audio: in step ({len(scripts)} scripts)")
        return 1 if stale or orphans or moved else 0

    if args.accept:
        for k in args.keys:
            entry = manifest.get(f"/{k}/")
            if not entry or entry.get("hash") != digest((SCRIPTS / f"{k}.md").read_text()):
                sys.exit(f"{k}: its script isn't rendered as it stands; render it instead of accepting")
            entry["source"] = article_hash(k)
            print(f"  accepted {k}: narration stands for the article as it is now")
        MANIFEST.write_text(json.dumps(dict(sorted(manifest.items())), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return 0

    if args.upload_only:
        for k in args.keys:
            if manifest.get(f"/{k}/", {}).get("hash") != digest((SCRIPTS / f"{k}.md").read_text()):
                sys.exit(f"{k}: the rendered MP3 doesn't match its script; render it first")
            upload(OUT / f"{k.replace('/', '__')}.mp3", k)
        return 0

    todo = [SCRIPTS / f"{k}.md" for k in args.keys]
    if args.all:
        todo = [s for s in scripts if manifest.get(f"/{key_of(s)}/", {}).get("hash") != digest(s.read_text())]
    for s in todo:
        if not s.exists():
            sys.exit(f"no script: {s}")
        print(f"rendering {key_of(s)}")
        info = render(s)
        if not args.no_upload:
            upload(info.pop("file"), key_of(s))
        else:
            info.pop("file")
        manifest[f"/{key_of(s)}/"] = info
        MANIFEST.write_text(json.dumps(dict(sorted(manifest.items())), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
