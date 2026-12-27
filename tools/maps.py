#!/usr/bin/env python3
"""Draw the topic route maps from src/data/structure.json.

One numbered buoy per article, in reading order, grouped under the topic's stage names, on a
board of the same stained sea as the charts (tools/relief.py). Each buoy links to its article.
The section charts themselves are tools/relief.py's.

    python3 tools/maps.py            # write src/assets/maps/
    python3 tools/maps.py --check    # fail if any map is stale

Run tools/structure.py first; this only draws what it recorded.
"""
from __future__ import annotations

import argparse
import json
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from bay import sections  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "data" / "structure.json"
OUT = ROOT / "src" / "assets" / "maps"
COLOURS = {key: s["colour"] for key, s in sections().items()}


SEA, BIRCH, BRASS, WALNUT = "#1f586d", "#efe0bd", "#f0cc86", "#4d3120"


def board(w: int, h: int) -> str:
    """The sea the route is let into. The plain colour shows where a network blocks the picture."""
    return (f'<rect width="{w}" height="{h}" fill="{SEA}"/>'
            f'<image href="/images/relief/board.webp" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" onerror="this.remove()"/>')


def frame(w: int, h: int) -> str:
    """The charts' walnut frame in small, with its bars of birch."""
    o = 5
    bars = "".join(f'<rect x="{x}" y="{y}" width="{min(30, w - o - x)}" height="3"/>'
                   for k, x in enumerate(range(o, w - o, 30)) if k % 2 == 0 for y in (o - 1, h - o - 2))
    return (f'<rect x="5" y="5" width="{w - 10}" height="{h - 10}" fill="none" stroke="{WALNUT}" stroke-width="10"/><g fill="{BIRCH}">{bars}</g>'
            f'<rect x="10.5" y="10.5" width="{w - 21}" height="{h - 21}" fill="none" stroke="#000" stroke-opacity="0.45"/>')


def buoy(x: float, y: float, r: int, n: int, colour: str) -> str:
    return (f'<circle cx="{x + 2:.0f}" cy="{y + 3:.0f}" r="{r + 1}" fill="#04141b" fill-opacity="0.45"/>'
            f'<circle class="buoy" cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{BIRCH}" stroke="{colour}" stroke-width="3.5"/>'
            f'<text class="buoy-n" x="{x:.0f}" y="{y + 5:.0f}" text-anchor="middle">{n}</text>')


def wrap(text: str, width: int) -> list[str]:
    lines, line = [], ""
    for word in text.split():
        if line and len(line) + 1 + len(word) > width:
            lines.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    return lines + [line] if line else lines


def topic_map(key: str, t: dict) -> str:
    """One row per stage (wrapping past PER stops). Each row starts under the
    column where the last one ended, where it fits, so the route drops
    straight down; a row too long for that starts at the nearer edge, and the
    route takes one diagonal leg to it. A stop's title hangs below and to the right of it, clear of
    both the row's line and the drop; stage labels sit on the side the row
    runs toward."""
    PER = 4
    pages = {p["slug"]: p for p in t["pages"]}
    rows = []  # (stage index, first row of its stage?, [pages])
    for si, st in enumerate(t["stages"]):
        for k in range(0, len(st["slugs"]), PER):
            rows.append((si, k == 0, [pages[s] for s in st["slugs"][k:k + PER]]))
    margin, top, row_h, gap = 46, 78, 140, 173
    widest = max(len(row) for *_, row in rows)
    w = margin + (widest - 1) * gap + 195  # room for the last column's title
    h = top + (len(rows) - 1) * row_h + 105
    colour = COLOURS[key]
    placed = []  # (x, y, stop number, page, row index)
    labels = []
    end = None
    for r, (si, first, row) in enumerate(rows):
        k = len(row)
        if end is None:
            begin, way = 0, 1
        else:
            for d in (-way, way):
                if 0 <= end + d * (k - 1) <= PER - 1:
                    begin, way = end, d
                    break
            else:
                # a row too long to start under the last stop (a full row after a short one): start it at the
                # edge nearer that stop and run it across, so the route takes one diagonal leg down to it
                begin, way = (0, 1) if end < (PER - 1) / 2 else (PER - 1, -1)
        cols = [begin + way * i for i in range(k)]
        end = cols[-1]
        y = top + r * row_h
        for c, p in zip(cols, row):
            placed.append((margin + c * gap, y, len(placed) + 1, p, r))
        if first and len(t["stages"]) > 1:
            x0 = margin + cols[0] * gap
            right = way == 1 if k > 1 else cols[0] < PER / 2
            labels.append((x0 + 24 if right else x0 - 24, y - 24, "start" if right else "end", f"{si + 1}. {t['stages'][si]['name']}"))
    parts = [board(w, h)]
    if len(placed) > 1:
        d = f"M {placed[0][0]:.1f},{placed[0][1]:.1f}"
        for a, b in zip(placed, placed[1:]):
            if a[4] == b[4]:
                d += f" L {b[0]:.1f},{b[1]:.1f}"
            else:
                d += f" L {b[0]:.1f},{b[1]:.1f}"  # straight down, or one diagonal leg where a full row follows a short one
        parts.append(f'<path d="{d}" fill="none" stroke="{BRASS}" stroke-width="2.6" stroke-dasharray="9 5"/>')
    for x, y, anchor, text in labels:
        parts.append(f'<text class="stage-name" x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}">{escape(text)}</text>')
    for x, y, n, p, _ in placed:
        lines = wrap(p["title"], 17)[:3]
        label = "".join(f'<tspan x="{x + 21:.0f}" dy="{0 if k == 0 else 17}">{escape(l)}</tspan>' for k, l in enumerate(lines))
        parts.append(
            f'<a href="{p["url"]}" class="stop">'
            f'{buoy(x, y, 15, n, colour)}'
            f'<text class="stop-title" x="{x + 21:.0f}" y="{y + 30:.0f}">{label}</text></a>')
    order = [(None, p) for *_, p, _r in placed]
    parts.append(frame(w, h))
    stops = "; ".join(f"{i + 1}, {p['title']}" for i, (_, p) in enumerate(order))
    title = f"The {t['name']} route: {n} articles in reading order. {stops}. Each stop links to its article."
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" style="--w: {w}px; max-width: {w}px" class="chart topic-map" role="group" aria-label="{escape(title)}">'
            + "".join(parts) + "</svg>\n")


def topic_map_tall(key: str, t: dict) -> str:
    """The route for a phone: one column of stops down the page, each stage's name above its stops."""
    pages = {p["slug"]: p for p in t["pages"]}
    colour = COLOURS[key]
    x, y, w = 42, 42, 390
    parts, stops, n = [], [], 0
    for si, st in enumerate(t["stages"]):
        if len(t["stages"]) > 1:
            y += 18
            parts.append(f'<text class="stage-name" x="{x + 26}" y="{y}">{escape(f"{si + 1}. {st['name']}")}</text>')
            y += 30
        for slug in st["slugs"]:
            p = pages[slug]
            n += 1
            lines = wrap(p["title"], 30)[:2]
            stops.append((x, y))
            label = "".join(f'<tspan x="{x + 26}" dy="{0 if k == 0 else 17}">{escape(l)}</tspan>' for k, l in enumerate(lines))
            parts.append(
                f'<a href="{p["url"]}" class="stop">'
                f'{buoy(x, y, 14, n, colour)}'
                f'<text class="stop-title" x="{x + 26}" y="{y + 5}">{label}</text></a>')
            y += 34 + 17 * len(lines)
    h = y + 8
    line = f'<path d="M {x},{stops[0][1]} L {x},{stops[-1][1]}" fill="none" stroke="{BRASS}" stroke-width="2.6" stroke-dasharray="9 5"/>' if len(stops) > 1 else ""
    title = f"The {t['name']} route: {n} articles in reading order. Each stop links to its article."
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" class="chart topic-map tall" style="display:none" role="group" aria-label="{escape(title)}">'
            f'{board(w, h)}{line}' + "".join(parts) + frame(w, h) + "</svg>\n")


def outputs() -> dict[Path, str]:
    """Each map twice: wide for a screen, tall (-tall.svg) for a phone. The page shows the one that fits."""
    data = json.loads(DATA.read_text())
    out = {}
    for key, sec in data["sections"].items():
        for t in sec["topics"]:
            if t["overview"]:
                out[OUT / key / f"{t['overview']['slug']}.svg"] = topic_map(key, t)
                out[OUT / key / f"{t['overview']['slug']}-tall.svg"] = topic_map_tall(key, t)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--check", action="store_true", help="fail if any map is stale; write nothing")
    args = ap.parse_args()
    stale = []
    for dest, svg in outputs().items():
        if args.check:
            if not dest.exists() or dest.read_text() != svg:
                stale.append(str(dest.relative_to(ROOT)))
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(svg)
    if stale:
        print("stale:", *stale, sep="\n  ")
        return 1
    if not args.check:
        print(f"wrote {len(outputs())} maps to {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
