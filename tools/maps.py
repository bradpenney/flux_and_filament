#!/usr/bin/env python3
"""Draw the section charts and topic route maps from src/data/structure.json.

- A section chart: a close-up of the real islands around the section's own
  island on the home chart (the mouth of the LaHave). Each topic is one of
  them, numbered in reading order and joined by a dashed route through the
  water; each links to its topic page. Articles are not shown: you see them
  when you dive into a topic.
- A topic route map: one numbered buoy per article, in reading order, grouped
  under the topic's stage names. Each buoy links to its article.

    python3 tools/maps.py            # write src/assets/maps/
    python3 tools/maps.py --check    # fail if any map is stale

Run tools/structure.py first; this only draws what it recorded.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from bay import sections, DEPTH, INK, LAND, WATER, Sea, Terrain, View, inside, neat_line, path, topography, water  # noqa: E402
from chart import HOME  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "data" / "structure.json"
OUT = ROOT / "src" / "assets" / "maps"
COLOURS = {key: s["colour"] for key, s in sections().items()}


def frame(w: int, h: int) -> str:
    """A thin neat line with a graduated bar, the home chart's border in small."""
    o = 8
    bars = "".join(
        f'<rect x="{x}" y="{o}" width="{min(30, w - o - x)}" height="5" fill="{INK}"/>'
        f'<rect x="{x}" y="{h - o - 5}" width="{min(30, w - o - x)}" height="5" fill="{INK}"/>'
        for k, x in enumerate(range(o, w - o, 30)) if k % 2 == 0)
    return (f'<rect x="{o}" y="{o}" width="{w - 2 * o}" height="{h - 2 * o}" fill="none" stroke="{INK}" stroke-width="1"/>'
            + bars)


def wrap(text: str, width: int) -> list[str]:
    lines, line = [], ""
    for word in text.split():
        if line and len(line) + 1 + len(word) > width:
            lines.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    return lines + [line] if line else lines


def smooth(points) -> str:
    """A Catmull-Rom curve through the points, as cubic Béziers."""
    d = f"M {points[0][0]:.1f},{points[0][1]:.1f}"
    for i in range(len(points) - 1):
        p0 = points[i - 1] if i else points[i]
        p1, p2 = points[i], points[i + 1]
        p3 = points[i + 2] if i + 2 < len(points) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C {c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d


def topic_href(section: str, t: dict) -> str:
    return (t["overview"] or t["pages"][0])["url"]


# Each section's topics, in reading order, as real islands near the section's
# own island on the home chart (src/data/sections.json, "topic_islands").
TOPIC_ISLES = {key: [tuple(p) for p in s["topic_islands"]] for key, s in sections().items()}
SECTION_INSET = 34   # room outside the frame for the graduation and its labels
SECTION_W, SECTION_H = 1180 + 2 * SECTION_INSET, 540 + 2 * SECTION_INSET   # the same 1180 x 540 of chart inside the frame as before
BACKGROUNDS = ROOT / "public" / "charts"  # each chart's still layer, served as a cached file
BACKGROUND: dict[tuple[str, str], str] = {}  # (section, sid) -> its background, filled as charts are drawn
THUMB: dict[str, str] = {}  # section -> a plain water-and-land silhouette, inlined under the home page's thumbnail
_home_sea = None


def home_sea() -> Sea:
    global _home_sea
    if _home_sea is None:
        _home_sea = Sea(HOME)
    return _home_sea


def fit(points, W: int = 0, H: int = 0) -> View:
    """The smallest view of the chart's shape that holds the islands with room for their names."""
    lons, lats = [p[0] for p in points], [p[1] for p in points]
    k = math.cos(math.radians(44.23))
    # a floor, well under any multi-island frame: one island alone still shows its water and shore
    lon_span = max((max(lons) - min(lons)) * 1.25 + 0.007, 0.022)
    lat_span = max((max(lats) - min(lats)) * 1.3 + 0.006, 0.012)
    W, H = W or SECTION_W, H or SECTION_H
    aspect = (W - 2 * SECTION_INSET) / (H - 2 * SECTION_INSET)
    if lon_span * k < lat_span * aspect:
        lon_span = lat_span * aspect / k
    else:
        lat_span = lon_span * k / aspect
    cx, cy = (max(lons) + min(lons)) / 2, (max(lats) + min(lats)) / 2
    # View derives north from south and the scale; centre the frame on the islands
    px_lat = (W - 2 * SECTION_INSET) / lon_span / math.cos(math.radians(cy))
    south = cy - (H - 2 * SECTION_INSET) / px_lat / 2
    return View(W, H, SECTION_INSET, cx - lon_span / 2, cx + lon_span / 2, south)


def section_chart(key: str, sec: dict, W: int = 0, H: int = 0, sid: str = "") -> str:
    """W x H overrides the frame (a tall one for phones); sid suffixes the ids so both can share a page."""
    topics = sec["topics"]
    anchors = TOPIC_ISLES.get(key, [])
    if len(anchors) != len(topics):
        raise SystemExit(f"{key}: {len(topics)} topics but {len(anchors)} islands in TOPIC_ISLES; give each topic an island")
    view = fit(anchors, W, H)
    w, h = view.w, view.h
    sea = Sea(view, home_sea())
    coast = sea.coast()
    closed = [l for l in coast if math.dist(l[0], l[-1]) < 1e-6]
    colour = COLOURS[key]
    clip_frame, clip_land = f"{key}-frame{sid}", f"{key}-land{sid}"
    every = " ".join(path(l, 1.6) for l in coast)
    parts = [f'<defs><clipPath id="{clip_frame}"><rect x="{view.inset}" y="{view.inset}" width="{w - 2 * view.inset}" height="{h - 2 * view.inset}"/></clipPath>'
             f'<clipPath id="{clip_land}"><path d="{every}" clip-rule="evenodd"/></clipPath></defs>',
             f'<rect width="{w}" height="{h}" fill="{WATER}"/>', f'<g clip-path="url(#{clip_frame})">']
    parts += water(sea)
    centres = [view.project(*a) for a in anchors]
    if len(centres) > 1:  # the route, under the land: it shows in the water between topics
        parts.append(f'<path d="{smooth(centres)}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="9 5"/>')
    parts.append(f'<path d="{every}" fill="{LAND}" fill-rule="evenodd"/>')
    parts += topography(sea, Terrain(), clip_land, heights=range(10, 130, 10), index=50)
    parts.append(f'<path d="{every}" fill="none" stroke="{INK}" stroke-width="1"/>')
    parts.append("</g>")
    # the still background goes to a cached file (BACKGROUNDS); the page keeps the links and names
    BACKGROUND[(key, sid)] = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
                              + "".join(parts) + "</svg>\n")
    if not sid:  # the home page's thumbnail fallback: slice fills the box like the img's object-fit: cover
        THUMB[key] = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" aria-hidden="true" class="thumb-fallback">'
                      f'<rect width="{w}" height="{h}" fill="{WATER}"/>'
                      f'<path d="{" ".join(path(l, 6) for l in coast)}" fill="{LAND}" fill-rule="evenodd" stroke="{INK}" stroke-width="2"/></svg>\n')
    parts = [f'<defs><clipPath id="{clip_frame}"><rect x="{view.inset}" y="{view.inset}" width="{w - 2 * view.inset}" height="{h - 2 * view.inset}"/></clipPath></defs>',
             # a plain water-and-land silhouette under the cached image, so the map still reads where a network
             # blocks or rewrites /charts/ (Brad's work network, 2026-12-24); the image paints over it when it loads
             f'<rect width="{w}" height="{h}" fill="{WATER}"/>',
             f'<path d="{" ".join(path(l, 6) for l in coast)}" fill="{LAND}" fill-rule="evenodd" stroke="{INK}" stroke-width="1" clip-path="url(#{clip_frame})"/>',
             f'<image href="/charts/{key}{sid}.svg" x="0" y="0" width="{w}" height="{h}" onerror="this.remove()"/>']  # no broken-image icon over the fallback

    boxes = []  # placed names, and the buoys they must not cover
    for (x, y) in centres:
        boxes.append((x - 17, y - 17, x + 17, y + 17))
    for i, (t, (x, y)) in enumerate(zip(topics, centres)):
        outline = min((l for l in closed if inside((x, y), l)), key=len, default=None)
        href = topic_href(key, t)
        name = escape(t["name"])
        count = f'{len(t["pages"])} {"article" if len(t["pages"]) == 1 else "articles"}'
        tw = 10.5 * len(t["name"])
        if outline:
            xs, ys = [p[0] for p in outline], [p[1] for p in outline]
            top, bottom = max(min(ys), view.inset), min(max(ys), h - view.inset)
            left, right = max(min(xs), view.inset), min(max(xs), w - view.inset)
        else:
            top, bottom, left, right = y - 30, y + 30, x - 30, x + 30
        spots = [(x, bottom + 26), (x, top - 30), (right + tw / 2 + 14, y + 2), (left - tw / 2 - 14, y + 2),
                 (x + tw / 2 + 24, y + 6), (x - tw / 2 - 24, y + 6), (x, y + 44), (x, y - 40),
                 (right + tw / 2 + 10, y - 34), (right + tw / 2 + 10, y + 40),
                 (left - tw / 2 - 10, y - 34), (left - tw / 2 - 10, y + 40), (x, bottom + 64), (x, top - 68)]
        fits = []
        for lx, ly in spots if not sid else []:
            box = (lx - tw / 2 - 4, ly - 20, lx + tw / 2 + 4, ly + 22)
            if box[0] < view.inset + 4 or box[2] > w - view.inset - 4 or box[1] < view.inset + 4 or box[3] > h - view.inset - 4:
                continue
            if any(not (box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3]) for b in boxes):
                continue
            # the nearest spot that fits, so a name reads as its own buoy's
            gap = math.hypot(max(box[0] - x, 0, x - box[2]), max(box[1] - y, 0, y - box[3]))
            fits.append((gap, (lx, ly), box))
        if sid:  # on a phone: numbers only; the numbered topic cards below are the legend
            gap, (lx, ly), box = 0, (x, y), None
        elif not fits:
            raise SystemExit(f"{key}: no room for the name {t['name']!r}; move its island in TOPIC_ISLES")
        else:
            gap, (lx, ly), box = min(fits)
            boxes.append(box)
        shape = f'<path d="{path(outline, 1.6)}" class="isle-shape" fill="{colour}" fill-opacity="0" stroke="{INK}" stroke-width="1.4"/>' if outline else ""
        leader = ""
        if box and gap > 26:  # a name set off from its buoy gets a leader line to it
            ex = min(max(x, box[0]), box[2])
            ey = min(max(y, box[1] + 4), box[3] - 4)
            d = math.hypot(ex - x, ey - y)
            leader = f'<line x1="{x + (ex - x) * 16 / d:.0f}" y1="{y + (ey - y) * 16 / d:.0f}" x2="{ex:.0f}" y2="{ey:.0f}" stroke="{INK}" stroke-width="0.9"/>'
        parts.append(
            f'<a href="{href}" class="isle" aria-label="{name}, topic {i + 1}">'
            f'<g clip-path="url(#{clip_frame})">{shape}</g>{leader}'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{22 if sid else 15}" fill="{colour}" stroke="{WATER}" stroke-width="2"/>'
            f'<text class="buoy-n{" big" if sid else ""}" x="{x:.0f}" y="{y + (8 if sid else 5):.0f}" text-anchor="middle">{i + 1}</text>'
            + ("" if sid else
            f'<text class="isle-name halo" x="{lx:.0f}" y="{ly:.0f}" text-anchor="middle">{name}</text>'
            f'<text class="isle-name" x="{lx:.0f}" y="{ly:.0f}" text-anchor="middle">{name}</text>'
            f'<text class="isle-count halo" x="{lx:.0f}" y="{ly + 18:.0f}" text-anchor="middle">{count}</text>'
            f'<text class="isle-count" x="{lx:.0f}" y="{ly + 18:.0f}" text-anchor="middle">{count}</text>')
            + '</a>')
    parts += neat_line(view, big=bool(sid))   # graduated in true minutes, like the home chart
    names = "; ".join(f"{i + 1}, {t['name']}" for i, t in enumerate(topics))
    title = (f"A close-up chart of the islands at the mouth of the LaHave River that stand for the {key} section's "
             f"{len(topics)} topics, joined by a route in reading order: {names}. Each island links to its topic.")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" class="chart section-chart{' tall' if sid else ''}"{' style="display:none"' if sid else ''} role="group" aria-label="{escape(title)}">'
            + "".join(parts) + "</svg>\n")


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
    parts = [f'<rect width="{w}" height="{h}" fill="{WATER}"/>']
    for k, y in enumerate([top - 52] + [top + 88 + r * row_h for r in range(len(rows) - 1)]):
        wob = " ".join(f"{x},{y + 5 * math.sin(x / 60 + k):.1f}" for x in range(14, w - 13, 20))
        parts.append(f'<polyline points="{wob}" fill="none" stroke="{DEPTH}" stroke-width="0.6" stroke-dasharray="2 6" opacity="0.6"/>')
    if len(placed) > 1:
        d = f"M {placed[0][0]:.1f},{placed[0][1]:.1f}"
        for a, b in zip(placed, placed[1:]):
            if a[4] == b[4]:
                d += f" L {b[0]:.1f},{b[1]:.1f}"
            else:
                d += f" L {b[0]:.1f},{b[1]:.1f}"  # straight down, or one diagonal leg where a full row follows a short one
        parts.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="9 5"/>')
    for x, y, anchor, text in labels:
        parts.append(f'<text class="stage-name halo" x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}">{escape(text)}</text>'
                     f'<text class="stage-name" x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}">{escape(text)}</text>')
    for x, y, n, p, _ in placed:
        lines = wrap(p["title"], 17)[:3]
        label = "".join(f'<tspan x="{x + 21:.0f}" dy="{0 if k == 0 else 17}">{escape(l)}</tspan>' for k, l in enumerate(lines))
        parts.append(
            f'<a href="{p["url"]}" class="stop">'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="{WATER}" stroke="{colour}" stroke-width="2.5"/>'
            f'<text class="buoy-n dark" x="{x:.0f}" y="{y + 5:.0f}" text-anchor="middle">{n}</text>'
            f'<text class="stop-title halo" x="{x + 21:.0f}" y="{y + 30:.0f}">{label}</text>'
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
    x, y, w = 34, 30, 380
    parts, stops, n = [], [], 0
    for si, st in enumerate(t["stages"]):
        if len(t["stages"]) > 1:
            y += 18
            parts.append(f'<text class="stage-name" x="{x - 14}" y="{y}">{escape(f"{si + 1}. {st['name']}")}</text>')
            y += 30
        for slug in st["slugs"]:
            p = pages[slug]
            n += 1
            lines = wrap(p["title"], 30)[:2]
            stops.append((x, y))
            label = "".join(f'<tspan x="{x + 26}" dy="{0 if k == 0 else 17}">{escape(l)}</tspan>' for k, l in enumerate(lines))
            parts.append(
                f'<a href="{p["url"]}" class="stop">'
                f'<circle cx="{x}" cy="{y}" r="14" fill="{WATER}" stroke="{colour}" stroke-width="2.5"/>'
                f'<text class="buoy-n dark" x="{x}" y="{y + 5}" text-anchor="middle">{n}</text>'
                f'<text class="stop-title" x="{x + 26}" y="{y + 5}">{label}</text></a>')
            y += 34 + 17 * len(lines)
    h = y + 4
    line = f'<path d="M {x},{stops[0][1]} L {x},{stops[-1][1]}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="9 5"/>' if len(stops) > 1 else ""
    title = f"The {t['name']} route: {n} articles in reading order. Each stop links to its article."
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" class="chart topic-map tall" style="display:none" role="group" aria-label="{escape(title)}">'
            f'<rect width="{w}" height="{h}" fill="{WATER}"/>{line}' + "".join(parts) + "</svg>\n")


def tall_chart(key: str, sec: dict) -> str:
    """The tallest phone frame (640 wide) whose names all fit: islands spread east-west need a squatter one."""
    for h in (820, 740, 660, 580):
        try:
            return section_chart(key, sec, 640, h, "-tall")
        except SystemExit:
            continue
    raise SystemExit(f"{key}: no phone frame fits its names; move its islands in sections.json")


def outputs() -> dict[Path, str]:
    """Each map twice: wide for a screen, tall (-tall.svg) for a phone. The page shows the one that fits."""
    data = json.loads(DATA.read_text())
    out = {}
    for key, sec in data["sections"].items():
        out[OUT / f"{key}.svg"] = section_chart(key, sec)
        out[OUT / f"{key}-tall.svg"] = tall_chart(key, sec)
        out[OUT / f"{key}-thumb.svg"] = THUMB[key]
        for sid in ("", "-tall"):
            out[BACKGROUNDS / f"{key}{sid}.svg"] = BACKGROUND[(key, sid)]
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
