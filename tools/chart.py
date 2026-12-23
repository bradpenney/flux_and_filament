"""Draw the home page chart: the bench as a nautical chart of the LaHave River's mouth.

The coastline is OpenStreetMap's (tools/coast.py fetched it into
tools/data/). Nothing on the chart is named except the sections: each is one
of the bay's islands. The coastline is drawn as barriers on a grid and the sea
flood-filled from the open Atlantic, so whatever the sea cannot reach is land;
depth lines are distances from shore (the data has no soundings), and the
soundings are values from each section. The neat line is graduated in the
frame's true minutes of latitude and longitude (bay.neat_line, shared with the section charts).

    python3 tools/chart.py            # write src/assets/chart.svg
    python3 tools/chart.py --check    # fail if the file is stale

Stdlib only; deterministic, so the file only changes when this script or the
coastline data does.
"""
from __future__ import annotations

import argparse
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from bay import (FINE, sections, DEPTH, INK, LAND, MAGENTA, ROOT, WATER, Sea, Terrain, View,  # noqa: E402
                 inside, neat_line, path, topography, water)

OUT = ROOT / "src" / "assets" / "chart.svg"
OUT_TALL = ROOT / "src" / "assets" / "chart-tall.svg"
BACKGROUNDS = ROOT / "public" / "charts"  # each chart's still layer, served as a cached file  # for phones: the mouth, framed tall

W, H = 1200, 600
FRAME = 34            # neat-line inset

# the frame, in true degrees: 64°32′–64°10′ W, and a 2:1 chart's worth of latitude from 44°11.2′ N
WEST, EAST, SOUTH = -(64 + 32 / 60), -(64 + 10 / 60), 44 + 11.2 / 60  # north edge just past Riverport
HOME = View(W, H, FRAME, WEST, EAST, SOUTH)
# for a phone: the islands and the river above them, in a frame taller than wide
TALL = View(640, 900, FRAME, -64.388, -64.252, 44 + 11.4 / 60)
NORTH = HOME.north
project = HOME.project

# name, href, a point on its island (lon, lat), label offset from it, soundings, colour
ISLANDS = [(s["name"], f"/{key}/", tuple(s["island"]["at"]), tuple(s["island"]["label"]), s["soundings"], s["colour"])
           for key, s in sections().items()]


def bezier(a, c, b, t):
    return tuple((1 - t) ** 2 * a[k] + 2 * (1 - t) * t * c[k] + t * t * b[k] for k in (0, 1))


def build(v: View, sid: str = "", cartouche: bool = True) -> tuple[str, str]:
    """The chart in view v. sid suffixes its ids, so a page can hold the wide and the tall chart at once."""
    sea = Sea(v)
    coast = sea.coast()
    closed = [l for l in coast if math.dist(l[0], l[-1]) < 1e-6]
    clip = (f'<clipPath id="chart-frame{sid}"><rect x="{v.inset}" y="{v.inset}" width="{v.w - 2 * v.inset}" height="{v.h - 2 * v.inset}"/></clipPath>'
            f'<clipPath id="chart-land{sid}"><path d="{" ".join(path(l, 1.6) for l in coast)}" clip-rule="evenodd"/></clipPath>')
    body = [f'<defs>{clip}</defs>', f'<rect width="{v.w}" height="{v.h}" fill="{WATER}"/>', '<g clip-path="url(#chart-frame{sid})">']
    body += water(sea)

    # the sections' islands, and where their names and the voyage go
    isles = []
    for name, href, lonlat, (lx, ly), values, colour in ISLANDS:
        lab = sea.island(lonlat)
        x, y = v.project(*lonlat)
        shapes = [l for l in closed if inside((x, y), l)]
        outer = min(shapes, key=len)
        # the island and any water (and islets) enclosed in it, drawn even-odd
        shape = [outer] + [l for l in closed if l is not outer and inside(l[0], outer)]
        isles.append((name, href, (x, y), (x + lx, y + ly), values, colour, lab, sea.size(lab), shape))
    named = {id(l) for i in isles for l in i[8]}
    rest = " ".join(path(l, 1.6) for l in coast if id(l) not in named)
    every = " ".join(path(l, 1.6) for l in coast)
    body.append(f'<path class="land" d="{every}" fill="{LAND}" fill-rule="evenodd"/>')
    body += topography(sea, Terrain(), f"chart-land{sid}")
    body.append(f'<path d="{rest}" fill="none" stroke="{INK}" stroke-width="1"/>')
    body.append("</g>")
    # all of that is the chart's still background: a cached file, painted as an image.
    # What follows (names, soundings, the voyage, the links) stays in the page.
    background = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {v.w} {v.h}" width="{v.w}" height="{v.h}">'
                  + "".join(body) + "</svg>\n")
    body = [f'<defs><clipPath id="chart-frame{sid}"><rect x="{v.inset}" y="{v.inset}" width="{v.w - 2 * v.inset}" height="{v.h - 2 * v.inset}"/></clipPath></defs>',
            # fallback silhouette under the cached image, for networks that block /charts/ (see tools/maps.py)
            f'<rect width="{v.w}" height="{v.h}" fill="{WATER}"/>',
            f'<path d="{" ".join(path(l, 6) for l in coast)}" fill="{LAND}" fill-rule="evenodd" stroke="{INK}" stroke-width="1" clip-path="url(#chart-frame{sid})"/>',
            f'<image href="/charts/home{sid}.svg" x="0" y="0" width="{v.w}" height="{v.h}" onerror="this.remove()"/>']

    # recommended voyage: Electronics to Radio, through open water
    by_href = {i[1]: i for i in isles}
    elec, radio = by_href["/electronics/"], by_href["/radio/"]
    (ex, ey), (rx, ry) = elec[2], radio[2]
    ux, uy = (rx - ex) / math.dist((ex, ey), (rx, ry)), (ry - ey) / math.dist((ex, ey), (rx, ry))
    a = (ex + ux * (elec[7] + 30), ey + uy * (elec[7] + 30))
    b = (rx - ux * (radio[7] + 26), ry - uy * (radio[7] + 26))
    best = None
    for bend in (60, -60, 45, -45, 30, -30):
        c = ((a[0] + b[0]) / 2 - uy * bend, (a[1] + b[1]) / 2 + ux * bend)
        wet = sum(sea.dist[sea.at(*bezier(a, c, b, t / 40))] for t in range(41))
        dry = sum(1 for t in range(41) if sea.dist[sea.at(*bezier(a, c, b, t / 40))] < 6)
        if best is None or (dry, -wet) < best[0]:
            best = ((dry, -wet), c)
    c = best[1]
    voyage = [bezier(a, c, b, t / 40) for t in range(41)]
    d = f"M {a[0]:.1f},{a[1]:.1f} Q {c[0]:.1f},{c[1]:.1f} {b[0]:.1f},{b[1]:.1f}"
    tx, ty = b[0] - c[0], b[1] - c[1]
    n = math.hypot(tx, ty)
    tx, ty = tx / n, ty / n
    head = f"M {b[0]:.1f},{b[1]:.1f} L {b[0] - 13 * tx - 5 * ty:.1f},{b[1] - 13 * ty + 5 * tx:.1f} L {b[0] - 13 * tx + 5 * ty:.1f},{b[1] - 13 * ty - 5 * tx:.1f} Z"

    # the radio beacon stands on Radio's island, at its seaward (south-east) end, as a light would
    lab = radio[6]
    own = [c for c, l in enumerate(sea.label) if l == lab
           and all(sea.label[c + d] == lab for d in (-2, 2, -2 * sea.nx, 2 * sea.nx))]  # well inside the shore
    c_ = max(own, key=lambda c: (c % sea.nx) + (c // sea.nx))
    bx, by = (c_ % sea.nx) * FINE, (c_ // sea.nx) * FINE
    cart = (v.inset + 26, v.h - v.inset - 150, 352, 128) if cartouche else (-999, -999, 0, 0)  # over the western shore

    # soundings: in each island's own water, clear of names, the voyage, the beacon and the cartouche
    rnd = random.Random(5)
    taken = [i[3] for i in isles] + [(bx, by), (bx - 30, by), (bx + 30, by)] + voyage[::4]
    for name, _, (x0, y0), _, values, _, lab, r, _ in isles:
        for val in values:
            for _ in range(20000):
                x = x0 + rnd.uniform(-3.6, 3.6) * (r + 30)
                y = y0 + rnd.uniform(-2.4, 2.4) * (r + 30)
                if not (v.inset + 40 < x < v.w - v.inset - 40 and v.inset + 24 < y < v.h - v.inset - 14):
                    continue
                if cart[0] - 30 < x < cart[0] + cart[2] + 30 and cart[1] - 14 < y < cart[1] + cart[3] + 14:
                    continue
                if math.dist((x, y), (x0, y0)) > r + 150:
                    continue  # near enough its island to read as its own
                cell = sea.at(x, y)
                if sea.near[cell] != lab or not 12 < sea.dist[cell] < 120:
                    continue
                span = 6.5 * len(val)  # the sounding's width, about: all of it on water
                if any(sea.dist[sea.at(x + span * k / 4, y - 4)] < 10 for k in range(5)):
                    continue
                if any(math.dist((x, y), p) < 56 for p in taken):
                    continue
                if any(abs(x - lx) < 80 and -34 < y - ly < 34 for _, _, _, (lx, ly), *_ in isles):
                    continue  # clear of every island's name and its mark
                taken.append((x, y))
                body.append(f'<text class="sounding" x="{x:.0f}" y="{y:.0f}">{val}</text>')
                break

    # the biggest island first, so a smaller one drawn later sits on top of its shape; and the
    # click circle is capped, because 3D Printing's island is joined to the mainland and its area
    # gave a 309 px circle that swallowed clicks meant for CNC (Brad, 2026-12-24)
    for name, href, (x, y), (lx, ly), _, colour, lab, r, shape in sorted(isles, key=lambda i: -i[7]):
        body.append(
            f'<a href="{href}" class="isle" aria-label="{name}">'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{min(max(r + 18, 44), 60):.0f}" fill="#fff" fill-opacity="0"/>'
            f'<g class="land" clip-path="url(#chart-frame{sid})" fill="{MAGENTA}" fill-opacity="0" stroke="{INK}" stroke-width="1.4"><path d="{" ".join(path(l, 1.6) for l in shape)}" fill-rule="evenodd"/></g>'
            f'<text class="isle-name halo" x="{lx:.0f}" y="{ly:.0f}" text-anchor="middle">{name}</text>'
            f'<text class="isle-name" x="{lx:.0f}" y="{ly:.0f}" text-anchor="middle">{name}</text>'
            f'<rect class="isle-mark" x="{lx - 18:.0f}" y="{ly + 9:.0f}" width="36" height="4" rx="2" fill="{colour}"/>'
            f'</a>')

    body.append(
        f'<a href="/voyages/electricity-to-radio/" class="voyage" aria-label="Electricity to Radio, a voyage">'
        f'<path d="{d}" fill="none" stroke="#fff" stroke-opacity="0" stroke-width="22"/>'
        f'<path id="voyage-line{sid}" d="{d}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="9 5"/>'
        f'<path d="{head}" fill="{INK}"/>'
        f'<text class="voyage-label" dy="{-7 if c[1] > (a[1] + b[1]) / 2 else 16}"><textPath href="#voyage-line{sid}" startOffset="50%" text-anchor="middle">Electricity to Radio</textPath></text>'
        f'</a>')
    body.append(f'<g class="beacon" fill="none" stroke="{MAGENTA}">'
                f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="5" fill="{MAGENTA}" stroke="none"/>'
                f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="16" stroke-width="1.6"/>'
                f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="28" stroke-width="1" stroke-dasharray="3 4"/></g>')

    x0, y0, cw, ch = cart
    if cartouche:
      body.append(
          f'<g class="cartouche"><rect x="{x0}" y="{y0}" width="{cw}" height="{ch}" fill="{WATER}" stroke="{INK}" stroke-width="1"/>'
          f'<rect x="{x0 + 5}" y="{y0 + 5}" width="{cw - 10}" height="{ch - 10}" fill="none" stroke="{INK}" stroke-width="0.6"/>'
          f'<text class="c-title" x="{x0 + 22}" y="{y0 + 48}">Flux &amp; Filament</text>'
          f'<text class="c-sub" x="{x0 + 22}" y="{y0 + 74}">Soundings from an Atlantic-based maker’s bench</text>'
          f'<text class="c-note" x="{x0 + 22}" y="{y0 + 96}">Each sounding is in whatever unit the bench is using</text>'
          f'<text class="c-credit" x="{x0 + 22}" y="{y0 + 114}">Coastline © OpenStreetMap contributors; heights NRCan CDEM</text></g>')
    body += neat_line(v, big=bool(sid))

    names = [i[0] for i in isles]
    title = ("A topographic nautical chart of the mouth of the LaHave River, Nova Scotia, up past Riverport: "
             "coastline from OpenStreetMap, land shaded and contoured by height, and nothing on it named but the sections. "
             f"{len(names)} of the islands at the river's mouth are {', '.join(names[:-1])} and {names[-1]}, ringed by depth lines. "
             "The soundings around each are values from that section, such as 220 ohms, 6 dB and G21. A magenta radio "
             "beacon stands on Radio's island, and a dashed voyage line runs from Electronics to Radio.")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {v.w} {v.h}" class="chart{' tall' if sid else ''}"{' style="display:none"' if sid else ''} role="group" aria-labelledby="chart-title{sid}">'
            f'<title id="chart-title{sid}">{title}</title>' + "".join(body) + "</svg>\n"), background


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--check", action="store_true", help="fail if the file is stale; write nothing")
    args = ap.parse_args()
    outs = {}
    for out, (page, background) in ((OUT, build(HOME)), (OUT_TALL, build(TALL, "-tall", cartouche=False))):
        outs[out] = page
        outs[BACKGROUNDS / f"home{'-tall' if out == OUT_TALL else ''}.svg"] = background
    if args.check:
        stale = [o for o, svg in outs.items() if not o.exists() or o.read_text() != svg]
        for o in stale:
            print(f"stale: {o.relative_to(ROOT)}")
        return 1 if stale else 0
    for o, svg in outs.items():
        o.parent.mkdir(parents=True, exist_ok=True)
        o.write_text(svg)
        print(f"wrote {o.relative_to(ROOT)} ({len(svg) // 1024} KiB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
