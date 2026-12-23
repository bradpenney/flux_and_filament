#!/usr/bin/env python3
"""Build the knowledge structure into src/data/structure.json.

Every section's reading order is in src/data/sections.json: its topics in
order, each an overview page (or none) and its pages. The overview's
'## 1. Stage' lists set the stages, and Radio's Start Here page lays out the
Electricity to Radio voyage. Everything is read from this repository: the old
exploring_* sites' navs were frozen into sections.json on 2026-12-22.

    python3 tools/structure.py            # write src/data/structure.json
    python3 tools/structure.py --check    # fail if it is stale
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from bay import sections  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src" / "data" / "structure.json"
CONTENT = ROOT / "src" / "content"

STAGE = re.compile(r"^## (\d+)\. (.+)$")
CARD = re.compile(r"^- \[(?P<t>[^\]]+)\]\((?P<u>/[^)\s]+)\)$")
ITEM = re.compile(r"^- \*\*\[(?P<t>[^\]]+)\]\((?P<u>[^)\s]+?)(?:\.md)?\)\*\* — (?P<hook>.+)$")


def plain(md: str) -> str:
    md = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", md)
    return re.sub(r"[*_`]", "", md).strip()


def front(section: str, slug: str) -> dict:
    """A page's front matter (flat key: value lines are all it needs)."""
    f = CONTENT / section / f"{slug}.md"
    if not f.exists():
        raise SystemExit(f"sections.json lists {section}/{slug}, but src/content/{section}/{slug}.md does not exist")
    head = f.read_text().split("\n---\n", 1)[0]
    return {k: v.strip().strip('"') for k, v in re.findall(r"^(\w+): (.+)$", head, re.M)}


def overview_detail(section: str, overview: dict) -> dict:
    """A topic's lede and stages, read from its overview page."""
    text = (CONTENT / section / f"{overview['slug']}.md").read_text()
    body = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    body = re.sub(r"(?s)\A\s*:::about\n.*?\n:::\n", "", body)
    first = next(p for p in body.split("\n\n") if p.strip() and not p.lstrip().startswith(("<", "!!!", "---")))
    stages, current = [], None
    for line in body.splitlines():
        m = STAGE.match(line)
        if m:
            current = {"name": m.group(2).strip(), "slugs": []}
            stages.append(current)
            continue
        if line.startswith("## "):
            current = None
            continue
        i = ITEM.match(line) or CARD.match(line)  # a '- **[T](url)** — hook' list, or :::cards
        if i and current is not None:
            current["slugs"].append(i.group("u").rstrip("/").rsplit("/", 1)[-1])
    lede = plain(first)
    sentence = re.match(r"(.+?[.!?])(\s|$)", lede)
    return {"lede": lede, "summary": sentence.group(1) if sentence else lede, "stages": [s for s in stages if s["slugs"]]}


def page(section: str, entry: str | dict) -> dict:
    """A nav entry: a slug (titled by the page's heading) or {slug, title} (a shorter nav label)."""
    slug = entry if isinstance(entry, str) else entry["slug"]
    title = front(section, slug)["heading"] if isinstance(entry, str) else entry["title"]
    return {"title": title, "slug": slug, "url": f"/{section}/{slug}/"}


def section_structure(section: str) -> dict:
    """A section's topics, its reference shelf (if any) and its Start Here page (if any)."""
    s = sections()[section]
    if "nav" not in s:
        raise SystemExit(f"sections.json: {section} has no nav")
    topics, shelf = [], None
    for t in s["nav"]:
        overview = page(section, t["overview"]) if t.get("overview") else None
        pages = [page(section, p) for p in t["pages"]]
        slugs = [p["slug"] for p in pages]
        entry = {"name": t["name"], "overview": overview, "pages": pages}
        if overview and not t.get("shelf"):
            entry |= overview_detail(section, overview)
            listed = [slug for st in entry["stages"] for slug in st["slugs"]]
            if sorted(listed) != sorted(slugs):
                raise SystemExit(f"{section}/{overview['slug']}: stages list {listed}, sections.json has {slugs}")
        else:
            # no overview page: a one-article topic's card borrows its article's description
            only = front(section, slugs[0]).get("description", "") if len(slugs) == 1 else ""
            entry |= {"lede": "", "summary": only, "stages": [{"name": t["name"], "slugs": slugs}]}
        if t.get("shelf"):
            shelf = entry
        else:
            topics.append(entry)
    start = page(section, s["start"]) if s.get("start") else None
    return {"topics": topics, "shelf": shelf, "start": start}


def radio_voyage(structure: dict) -> dict:
    """Radio's Start Here: the electricity leg, then the radio topics."""
    text = (CONTENT / "radio" / "start_here.md").read_text()
    rows = re.findall(r"^\| (\d+) \| \[([^\]]+)\]\((/electronics/[^)]+)\) \| ([^|]+) \|", text, re.M)
    if len(rows) < 10:
        raise SystemExit(f"start_here.md: expected the foundations table, found {len(rows)} rows")
    known = {p["slug"]: p for t in structure["electronics"]["topics"] for p in t["pages"]}
    known |= {p["slug"]: p for p in (structure["electronics"]["shelf"] or {}).get("pages", [])}
    electricity = []
    for n, title, url, why in rows:
        slug = url.rstrip("/").rsplit("/", 1)[1]
        if slug not in known:
            raise SystemExit(f"start_here.md stop {n}: {slug} is not in the Electronics nav")
        electricity.append({**known[slug], "section": "electronics", "why": why.strip()})
    topics = {t["overview"]["slug"]: t for t in structure["radio"]["topics"] if t["overview"]}
    radio = []
    for slug, why in re.findall(r"^\d\. \*\*\[[^\]]+\]\(/radio/([a-z_]+)/\):\*\* (.+)$", text, re.M):
        if slug not in topics:
            raise SystemExit(f"start_here.md: radio topic {slug} is not a topic overview in the nav")
        t = topics[slug]
        radio.append({**t["overview"], "title": t["name"], "section": "radio", "why": why.strip(), "count": len(t["pages"])})
    if len(radio) != len(topics):
        raise SystemExit(f"start_here.md: lists {len(radio)} radio topics, the nav has {len(topics)}")
    return {
        "slug": "electricity-to-radio",
        "name": "Electricity to Radio",
        "summary": "From what a current is to a working station: the electricity radio rests on, in Electronics' own order, then the six radio topics in reading order.",
        "source": "src/content/radio/start_here.md",
        "legs": [
            {"name": "The electricity", "section": "electronics", "stops": electricity},
            {"name": "The radio topics", "section": "radio", "stops": radio},
        ],
    }


# Model to Part: hand-written, because no old site had a page for it. Each reason names what the stop
# gives the next one, and is checked against the article it describes.
MODEL_TO_PART = [
    ("cnc", "axes_and_coordinate_systems", "homing and machine zero, which a printer also finds before every print"),
    ("cnc", "reading_gcode_basics", "G0, G1 and absolute positioning: the lines a slicer writes"),
    ("printing", "how_fdm_printing_works", "the printer itself: a nozzle moved in X, Y and Z, laying a melted line"),
    ("printing", "slicing", "how a model becomes the layers and the G-code you can now read"),
    ("printing", "orientation_and_supports", "which way up the part goes, deciding its strength and the supports the slicer adds"),
    ("printing", "first_print", "the start-up G-code and the first layer, where a print succeeds or fails"),
]


def model_voyage(structure: dict) -> dict:
    """CNC's coordinates and G-code, then the printer that runs on the same language."""
    legs = []
    for section, name in (("cnc", "The machine's language"), ("printing", "The printer")):
        known = {p["slug"]: p for t in structure[section]["topics"] for p in t["pages"]}
        stops = []
        for sec, slug, why in MODEL_TO_PART:
            if sec != section:
                continue
            if slug not in known:
                raise SystemExit(f"Model to Part: {section}/{slug} is not in the nav")
            stops.append({**known[slug], "section": section, "why": why})
        legs.append({"name": name, "section": section, "stops": stops})
    return {
        "slug": "model-to-part",
        "name": "Model to Part",
        "summary": "A CNC router and a 3D printer read the same G-code: where the machine thinks it is, the lines that move it, then how a slicer writes them for a printer.",
        "source": "tools/structure.py MODEL_TO_PART",
        "legs": legs,
    }


def build() -> str:
    structure = {s: section_structure(s) for s in sections()}
    data = {"sections": structure, "voyages": [radio_voyage(structure), model_voyage(structure)]}
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--check", action="store_true", help="fail if the file is stale; write nothing")
    args = ap.parse_args()
    text = build()
    if args.check:
        if not OUT.exists() or OUT.read_text() != text:
            print(f"stale: {OUT.relative_to(ROOT)}")
            return 1
        return 0
    OUT.write_text(text)
    data = json.loads(text)
    for s, v in data["sections"].items():
        print(f"{s}: {len(v['topics'])} topics, {sum(len(t['pages']) for t in v['topics'])} pages"
              f"{', shelf ' + str(len(v['shelf']['pages'])) if v['shelf'] else ''}")
    for t in data["voyages"]:
        print(f"voyage {t['slug']}: " + ", ".join(f"{l['name']} {len(l['stops'])}" for l in t["legs"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
