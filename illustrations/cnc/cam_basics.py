"""Figures for cnc/cam_basics.md.

    python3 illustrations/cnc/cam_basics.py

Offsets: FreeCAD's CAM Profile offsets the path by the tool radius when Use Compensation is on, to the side
set by Cut Side (FreeCAD wiki, CAM_Profile). A round bit cannot cut an inside corner sharper than its own
radius. The bit here is a 1/4-inch (6.35 mm) end mill and the part a 50 mm square, both computed.

Climb and conventional: Wikipedia, "Milling (machining)", Conventional milling versus climb milling: in
conventional milling the chip starts at zero thickness and grows; in climb milling each tooth enters at the
maximum and the chip thins to zero. With the spindle turning clockwise seen from above (M3), the tool climbs
when the stock is on its right as it travels: clockwise around an outside profile.
"""
from __future__ import annotations

import math
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CNC, STEEL, WOOD, arrow, label, render  # noqa: E402
from style3d import AMBER, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

BIT = Fraction(635, 100)   # mm, a 1/4-inch end mill
PART = Fraction(50)        # mm, the square part


def outside_path() -> Fraction:
    return PART + BIT        # the bit's centre runs one radius outside each side


def uncompensated_part() -> Fraction:
    return PART - BIT        # the path on the line itself cuts one radius into each side


# --- 1. where the bit's centre goes ------------------------------------------------------
def offset() -> str:
    w, h = 860, 430
    k = 4.4  # px per mm
    r = float(BIT) / 2 * k
    s = float(PART) * k
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(430, 44, "CAM steers the bit's centre, one radius away from the line you drew", "middle", 17, weight="bold"))
    # left: an outside profile around a square part
    x, y = 90, 120
    p.append(f'<rect x="{x}" y="{y}" width="{s:.1f}" height="{s:.1f}" fill="{shade(WOOD, 0.45)}" stroke="{shade(WOOD, -0.3)}" stroke-width="2"/>')
    p.append(f'<rect x="{x - r:.1f}" y="{y - r:.1f}" width="{s + 2 * r:.1f}" height="{s + 2 * r:.1f}" rx="{r:.1f}" fill="none" '
             f'stroke="{CNC}" stroke-width="2.5" stroke-dasharray="8 5"/>')
    p.append(f'<circle cx="{x + s:.1f}" cy="{y + s / 2 + r:.1f}" r="{r:.1f}" fill="{STEEL}" stroke="{shade(STEEL, -0.4)}"/>')
    p.append(label(x + s / 2, y + s / 2 - 6, "part", "middle", 15, weight="bold"))
    p.append(label(x + s / 2, y + s / 2 + 14, f"{PART} mm square", "middle", 13, MUTED))
    p.append(label(x + s / 2, y + s + r + 30, f"Outside profile: the bit's centre runs a {float(outside_path()):.2f} mm square", "middle", 13, CNC, "bold"))
    p.append(label(x + s / 2, y + s + r + 48, "and rounds the outside corners, which the part keeps sharp", "middle", 13, MUTED))
    # right: a pocket's inside corner
    x2, y2 = 520, 120
    p.append(f'<rect x="{x2 - 40}" y="{y2 - 40}" width="{s + 80:.1f}" height="{s + 80:.1f}" fill="{shade(WOOD, 0.45)}" stroke="{shade(WOOD, -0.3)}"/>')
    p.append(f'<rect x="{x2}" y="{y2}" width="{s:.1f}" height="{s:.1f}" rx="{r:.1f}" fill="#fdf8ee" stroke="{shade(WOOD, -0.3)}" stroke-width="2"/>')
    p.append(f'<rect x="{x2}" y="{y2}" width="{s:.1f}" height="{s:.1f}" fill="none" stroke="{RED}" stroke-width="1.5" stroke-dasharray="4 4"/>')
    p.append(f'<rect x="{x2 + r:.1f}" y="{y2 + r:.1f}" width="{s - 2 * r:.1f}" height="{s - 2 * r:.1f}" fill="none" stroke="{CNC}" stroke-width="2.5" stroke-dasharray="8 5"/>')
    p.append(f'<circle cx="{x2 + s - r:.1f}" cy="{y2 + r:.1f}" r="{r:.1f}" fill="{STEEL}" stroke="{shade(STEEL, -0.4)}"/>')
    p.append(arrow(x2 + s - 20, y2 - 60, x2 + s - 2, y2 + 1, RED, 2))
    p.append(label(x2 + s - 24, y2 - 62, "the corner as drawn", "end", 13, RED, "bold"))
    p.append(label(x2 + s / 2, y2 + s / 2, "pocket", "middle", 15, weight="bold"))
    p.append(label(x2 + s / 2, y2 + s + 70, f"Inside corners come out rounded to the bit's radius, {float(BIT) / 2:.3f} mm:", "middle", 13, CNC, "bold"))
    p.append(label(x2 + s / 2, y2 + s + 88, "a round bit can't reach into a square corner", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), f"Left: a {PART} mm square part with an outside profile. The dashed path is where a 1/4-inch bit's "
               f"centre travels, one radius outside the part, a {float(outside_path()):.2f} mm square with rounded corners. Right: a square "
               f"pocket. The bit's centre stays one radius inside the walls, so each inside corner is left rounded to the bit's radius, "
               f"{float(BIT) / 2:.3f} mm, short of the drawn square corner.")


# --- 2. climb and conventional --------------------------------------------------------------
def _wedge(cx, cy, r, a0, a1, t0, t1, n=24):
    """A band along the circle from angle a0 to a1 (degrees, SVG y down), thickness t0 to t1, outside the circle."""
    outer, inner = [], []
    for i in range(n + 1):
        f = i / n
        a = math.radians(a0 + (a1 - a0) * f)
        t = t0 + (t1 - t0) * f
        inner.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        outer.append((cx + (r + t) * math.cos(a), cy + (r + t) * math.sin(a)))
    pts = inner + outer[::-1]
    return "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"


def _milling(x0, title, sub, travel, entry_thick) -> list:
    """One top-view panel: the stock below, the bit on its edge, travelling right (+1) or left (-1)."""
    cx, cy, r = x0 + 190, 190, 52
    p = [f'<rect x="{x0 + 20}" y="{cy + r - 14}" width="340" height="110" fill="{shade(WOOD, 0.45)}" stroke="{shade(WOOD, -0.25)}"/>']
    # material already removed behind the bit
    behind = (x0 + 20, cx) if travel > 0 else (cx, x0 + 360)
    p.append(f'<rect x="{behind[0]}" y="{cy + r - 14}" width="{behind[1] - behind[0]}" height="14" fill="#fdf8ee"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{STEEL}" stroke="{shade(STEEL, -0.4)}" stroke-width="2"/>')
    # clockwise rotation, seen from above
    p.append(f'<path d="M {cx - 26},{cy - 26} A 37,37 0 1 1 {cx - 34},{cy + 12}" fill="none" stroke="{CNC}" stroke-width="3" '
             f'marker-end="url(#arrow)"/>')
    p.append(label(cx, cy + 5, "M3", "middle", 13, weight="bold"))
    # the engaged arc: bottom (90 deg) toward the leading side
    lead = 90 - 50 * travel
    if entry_thick:   # tooth comes from the leading side (thick) down to the bottom (zero)
        p.append(f'<path d="{_wedge(cx, cy, r, lead, 90, 12, 0)}" fill="{AMBER}"/>')
    else:             # tooth leaves the bottom (zero) and swings up toward the leading side (thick)
        p.append(f'<path d="{_wedge(cx, cy, r, 90, lead, 0, 12)}" fill="{AMBER}"/>')
    p.append(label(x0 + 300, cy + r + 70, "stock", "middle", 13, MUTED))
    p.append(arrow(cx - 60 * travel, 82, cx + 60 * travel, 82))
    p.append(label(cx, 70, "bit travels", "middle", 13, MUTED))
    p.append(label(x0 + 190, 340, title, "middle", 16, weight="bold"))
    for i, line in enumerate(sub):
        p.append(label(x0 + 190, 362 + 18 * i, line, "middle", 13, MUTED))
    return p


def climb() -> str:
    w, h = 860, 430
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(430, 40, "Seen from above, spindle clockwise: which end of the chip each flute meets first", "middle", 16, weight="bold"))
    p += _milling(30, "Climb", ["stock on the bit's right as it travels", "each flute bites at full thickness",
                                 "outside profile: clockwise"], +1, True)
    p += _milling(450, "Conventional", ["stock on the bit's left as it travels", "each flute starts at zero, rubs, then bites",
                                         "outside profile: counterclockwise"], -1, False)
    return svg(w, h, "\n".join(p), "Two top views of a bit cutting along the edge of the stock, spindle clockwise. Climb: the bit "
               "travels with the stock on its right, and each flute enters the material at full chip thickness, thinning to zero; "
               "around an outside profile that is clockwise. Conventional: the bit travels the other way, with the stock on its "
               "left, and each flute starts at zero thickness, rubbing before it bites; around an outside profile that is "
               "counterclockwise.")


if __name__ == "__main__":
    render("cam_basics", {"offset.svg": offset, "climb.svg": climb})
    print("outside path", float(outside_path()), "uncompensated part", float(uncompensated_part()))
