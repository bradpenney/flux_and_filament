#!/usr/bin/env python3
"""Draw the Flux & Filament mark: a chart's compass rose whose north point is a printer nozzle.

    python3 tools/logo.py            # write the three files
    python3 tools/logo.py --check    # fail if any is stale

Writes:
- public/logo.svg       the full rose: eight points, a degree ring ticked every 5 degrees, the nozzle at north
- public/favicon.svg    the tab icon: four points and the nozzle only, bold enough to read at 16 px
- src/assets/mark.svg   the header mark: the icon's shapes without its tile, drawn in the page's ink

The north point is a nozzle pointing north: a hex-nut band across the point, then the cone to the tip,
with a magenta bead of plastic at the tip. Everything else is a conventional rose, each point split
into a dark and a light half the way chart roses shade them. Colours are bay.py's Dusk palette.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from bay import INK, MAGENTA, ROOT, WATER  # noqa: E402

LIGHT = "#f2efe9"   # the light half of each point: lighter than the paper, so the rose reads on it


def _pt(r: float, deg: float, cx: float, cy: float) -> tuple[float, float]:
    a = math.radians(deg)                      # 0 = north, clockwise
    return cx + r * math.sin(a), cy - r * math.cos(a)


def _f(p) -> str:
    return f"{p[0]:.2f},{p[1]:.2f}"


def point(cx, cy, deg, length, half_width, dark=INK, light=LIGHT, stroke=INK, sw=1.0) -> str:
    """One rose point, split down its axis: the dark half on the left (anticlockwise) side."""
    tip = _pt(length, deg, cx, cy)
    left, right = _pt(half_width, deg - 90, cx, cy), _pt(half_width, deg + 90, cx, cy)
    c = (cx, cy)
    return (f'<polygon points="{_f(c)} {_f(left)} {_f(tip)}" fill="{dark}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
            f'<polygon points="{_f(c)} {_f(tip)} {_f(right)}" fill="{light}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')


def nozzle(cx, cy, length, half_width, sw, bead=True) -> str:
    """The north point as a nozzle: the point's own two halves, a hex band across it, a bead at the tip."""
    out = [point(cx, cy, 0, length, half_width, sw=sw)]
    # the hex band sits where the point is still wide enough to read: from 42 % to 56 % of the way out
    y0, y1 = cy - length * 0.42, cy - length * 0.56
    w_at = lambda y: half_width * (y - (cy - length)) / length   # the point's half-width at height y
    band = half_width * 1.05
    chamfer = (y0 - y1) * 0.28
    hexagon = [(cx - band, y0 - chamfer), (cx - band + chamfer, y0), (cx + band - chamfer, y0), (cx + band, y0 - chamfer),
               (cx + band, y1 + chamfer), (cx + band - chamfer, y1), (cx - band + chamfer, y1), (cx - band, y1 + chamfer)]
    out.append(f'<polygon points="{" ".join(_f(p) for p in hexagon)}" fill="{INK}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>')
    del w_at
    if bead:
        out.append(f'<circle cx="{cx:.2f}" cy="{cy - length - half_width * 0.55:.2f}" r="{half_width * 0.55:.2f}" fill="{MAGENTA}"/>')
    return "".join(out)


def full(size: int = 256) -> str:
    c = size / 2
    R = size * 0.40                     # cardinal points
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}" role="img" '
         f'aria-label="Flux &amp; Filament: a compass rose whose north point is a 3D printer nozzle">']
    ring_o, ring_i = size * 0.47, size * 0.43
    p.append(f'<circle cx="{c}" cy="{c}" r="{ring_o:.2f}" fill="none" stroke="{INK}" stroke-width="{size / 200:.2f}"/>')
    p.append(f'<circle cx="{c}" cy="{c}" r="{ring_i:.2f}" fill="none" stroke="{INK}" stroke-width="{size / 320:.2f}"/>')
    for d in range(0, 360, 5):
        r1 = ring_i if d % 30 else ring_i - size * 0.02
        a, b = _pt(ring_o, d, c, c), _pt(r1, d, c, c)
        p.append(f'<line x1="{a[0]:.2f}" y1="{a[1]:.2f}" x2="{b[0]:.2f}" y2="{b[1]:.2f}" stroke="{INK}" stroke-width="{size / (220 if d % 30 else 140):.2f}"/>')
    sw = size / 256
    for d in (45, 135, 225, 315):                     # intercardinals, under the cardinals
        p.append(point(c, c, d, R * 0.58, R * 0.13, sw=sw))
    for d in (90, 180, 270):
        p.append(point(c, c, d, R, R * 0.17, sw=sw))
    p.append(nozzle(c, c, R * 0.80, R * 0.17, sw))   # short of the ring, so the bead sits inside it
    p.append(f'<circle cx="{c}" cy="{c}" r="{R * 0.07:.2f}" fill="{LIGHT}" stroke="{INK}" stroke-width="{sw * 1.4:.2f}"/>')
    p.append("</svg>\n")
    return "".join(p)


def icon(tile: bool = True) -> str:
    """32 x 32: four points, no ticks, heavier strokes; the nozzle carries the identity."""
    s, c = 32, 16
    R = 13.2
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s} {s}"' + (' width="30" height="30" aria-hidden="true" class="mark"' if not tile else "") + ">"]
    if tile:
        p.append(f'<rect width="{s}" height="{s}" rx="6" fill="{WATER}"/>')
    # solid points, no split halves: at 16 px the halves only blur
    for d in (90, 180, 270):
        p.append(point(c, c + 2, d, 12.5 if d == 180 else 13.5, 4.6, dark=INK, light=INK, sw=0.6))
    p.append(nozzle(c, c + 2, 10.5, 4.6, 0.6, bead=False))
    p.append(f'<circle cx="{c}" cy="{c + 2 - 10.5 - 2.6:.2f}" r="2.9" fill="{MAGENTA}"/>')
    p.append(f'<circle cx="{c}" cy="{c + 2}" r="1.6" fill="{LIGHT}"/>')
    p.append("</svg>\n")
    return "".join(p)


OUTPUTS = {
    ROOT / "public" / "logo.svg": full,
    ROOT / "public" / "favicon.svg": lambda: icon(True),
    ROOT / "src" / "assets" / "mark.svg": lambda: icon(False),
}


def main() -> int:
    check = "--check" in sys.argv[1:]
    stale = []
    for path, make in OUTPUTS.items():
        text = make()
        if check:
            if not path.exists() or path.read_text() != text:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.write_text(text)
            print(f"wrote {path.relative_to(ROOT)}")
    if stale:
        print("stale: " + ", ".join(stale), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
