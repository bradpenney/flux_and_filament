#!/usr/bin/env python3
"""Build the flashcard decks and keep each page's deck front matter in step.

The card sources live in decks/<section>/anki/ (one Python file per article,
read by the shared builder in source_code/exploring_toolkit) and the exam-prep
deck in decks/radio_exam/. The builder needs genanki, so it runs inside the
toolkit's own Poetry environment; this script itself is stdlib only.

    python3 tools/decks.py            # build every deck, rewrite the pages' `deck:` front matter
    python3 tools/decks.py --check    # write nothing; fail if a deck or a page is stale

A page's `deck:` block (file, cards, blurb, detail) is generated: edit the
card source, not the page. --check opens each .apkg (a zip holding an SQLite
collection) and compares its notes, deck names and note type with what the
card sources would build, since the files themselves carry timestamps.
"""
from __future__ import annotations

import argparse
import json
import re
import sqlite3
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLKIT = ROOT.parent / "exploring_toolkit"
DECKS = ROOT / "decks"
CONTENT = ROOT / "src" / "content"
SECTIONS = ("electronics", "radio", "printing", "cnc")  # sections with per-article decks, each decks/<key>/anki/site.toml
EXAM = DECKS / "radio_exam" / "build_deck.py"
TOP = "Flux & Filament"

# Run inside the toolkit's environment: print what each section's card sources build,
# and with "write" also write the published decks (drafts go to the gitignored anki/out).
DUMP = r"""
import json, sys
from exploring_toolkit.anki.build import load_site, load_sources, plan, outputs_for, write, model_for
out = {}
for root in sys.argv[2:]:
    site = load_site(root)
    built = plan(site, load_sources(site))
    if sys.argv[1] == "write":
        write(site, outputs_for(site, built))
    out[root] = {
        "model": model_for(site).name,
        "articles": [{
            "slug": a.slug, "title": a.title, "topic": a.topic, "summary": a.summary, "status": a.status,
            "deck": site.deck_name(a),
            "concept": sum(c.kind == "Concept" for c in cards), "problem": sum(c.kind != "Concept" for c in cards),
            "notes": sorted([n.guid, n.fields] for n in notes),
        } for a, notes, cards in built],
    }
print(json.dumps(out))
"""


def toolkit(*args: str) -> str:
    """Run python in the toolkit's Poetry environment; stop with its error if it fails."""
    if not TOOLKIT.is_dir():
        raise SystemExit(f"{TOOLKIT} not found: clone exploring_toolkit beside this repo")
    r = subprocess.run(["poetry", "-C", str(TOOLKIT), "run", "python", *args], capture_output=True, text=True, cwd=ROOT)
    if r.returncode:
        raise SystemExit(f"exploring_toolkit failed:\n{r.stderr.strip()}")
    return r.stdout


def plural(n: int, word: str) -> str:
    return f"{n} {word}" + ("" if n == 1 else "s")


def yaml_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)  # a JSON string is a valid YAML double-quoted scalar


def deck_block(section: str, a: dict) -> str:
    mix = " and ".join(p for p in (a["concept"] and plural(a["concept"], "concept card"),
                                   a["problem"] and plural(a["problem"], "practice problem")) if p)
    name = section_name(section)
    detail = (f"{mix[0].upper() + mix[1:]}. They join your *{TOP}* deck under *{name}*, in *{a['topic']}*, "
              "beside the cards from any other article you've added.")
    return ("deck:\n"
            f"  file: /downloads/{section}/{a['slug']}.apkg\n"
            f"  cards: {a['concept'] + a['problem']}\n"
            f"  blurb: {yaml_str(a['summary'])}\n"
            f"  detail: {yaml_str(detail)}\n")


def section_name(section: str) -> str:
    return json.loads((ROOT / "src" / "data" / "sections.json").read_text())["sections"][section]["name"]


DECK_FM = re.compile(r"^deck:\n(?:  .*\n)+", re.M)


def page_for(section: str, slug: str) -> Path:
    hits = sorted((CONTENT / section).rglob(f"{slug}.md"))
    if len(hits) != 1:
        raise SystemExit(f"{section}/{slug}: expected one page named {slug}.md, found {len(hits)}")
    return hits[0]


def with_deck(text: str, block: str, where: Path) -> str:
    """The page with its front matter's deck: block replaced (or added before the closing ---)."""
    head, sep, body = text.partition("\n---\n")
    if not text.startswith("---\n") or not sep:
        raise SystemExit(f"{where}: no front matter")
    head += "\n"
    head = DECK_FM.sub(lambda _: block, head) if DECK_FM.search(head) else head + block
    if "::flashcards" not in body:
        raise SystemExit(f"{where}: has a published deck but no ::flashcards line to show it")
    return head.rstrip("\n") + sep + body


def apkg_contents(path: Path) -> dict:
    """An .apkg's notes, deck names and note type names (genanki writes the old collection.anki2 schema)."""
    with zipfile.ZipFile(path) as z, tempfile.TemporaryDirectory() as tmp:
        db = Path(tmp) / "c.anki2"
        db.write_bytes(z.read("collection.anki2"))
        con = sqlite3.connect(db)
        try:
            notes = sorted([g, f.split("\x1f")] for g, f in con.execute("select guid, flds from notes"))
            models, decks = con.execute("select models, decks from col").fetchone()
        finally:
            con.close()
    return {"notes": notes, "models": sorted(m["name"] for m in json.loads(models).values()),
            "decks": sorted(d["name"] for d in json.loads(decks).values() if d["name"] != "Default")}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--check", action="store_true", help="write nothing; fail if a deck or a page is stale")
    args = ap.parse_args()

    roots = [str(DECKS / s) for s in SECTIONS]
    built = json.loads(toolkit("-c", DUMP, "check" if args.check else "write", *roots))
    stale: list[str] = []
    for section, root in zip(SECTIONS, roots):
        b = built[root]
        for a in b["articles"]:
            if a["status"] != "published":
                continue
            page = page_for(section, a["slug"])
            text = page.read_text()
            new = with_deck(text, deck_block(section, a), page)
            apkg = ROOT / "public" / "downloads" / section / f"{a['slug']}.apkg"
            if args.check:
                if new != text:
                    stale.append(f"{page.relative_to(ROOT)}: deck front matter")
                if not apkg.exists():
                    stale.append(f"{apkg.relative_to(ROOT)}: missing")
                else:
                    have = apkg_contents(apkg)
                    if have != {"notes": a["notes"], "models": [b["model"]], "decks": [a["deck"]]}:
                        stale.append(f"{apkg.relative_to(ROOT)}: notes, deck or note type differ from the card source")
            elif new != text:
                page.write_text(new)
                print(f"wrote {page.relative_to(ROOT)}")
        n = sum(a["status"] == "published" for a in b["articles"])
        print(f"{section}: {n} published decks ({b['model']})")

    # the exam-prep deck: one file, built whole from ISED's bank
    exam = sorted((ROOT / "public" / "downloads" / "radio").glob("ised_basic_qualification_*.apkg"))
    if args.check:
        if len(exam) != 1:
            stale.append(f"public/downloads/radio: expected one exam-prep deck, found {len(exam)}")
        else:
            have = apkg_contents(exam[0])
            if len(have["notes"]) != 984 or have["models"] != ["Flux & Filament: ISED Basic (multiple choice)"]:
                stale.append(f"{exam[0].relative_to(ROOT)}: not built by decks/radio_exam (notes or note type differ)")
    else:
        print(toolkit(str(EXAM)).strip())

    for s in stale:
        print(f"stale: {s}")
    if stale:
        print("run python3 tools/decks.py to rebuild")
        return 1
    print("decks: in step" if args.check else "decks: built")
    return 0


if __name__ == "__main__":
    sys.exit(main())
