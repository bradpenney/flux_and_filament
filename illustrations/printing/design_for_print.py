"""Figures for printing/design_for_print.md.

    python3 illustrations/printing/design_for_print.py

edges.svg: the same block with its bottom-facing edges rounded or chamfered. A fillet's underside starts
nearly flat, a steep overhang, so Prusa's guide recommends a chamfer when finish matters; a 45-degree chamfer
on edges touching the plate also clears the first layer's flare, the elephant's foot (Hubs).

fits.svg: a hole prints undersized (Hubs: the nozzle presses each line outward into the hole; Bambu's
example measured an M6 test hole at 5.66 mm, 0.24 mm under a typical 5.9 mm M6 screw). Bambu Studio's XY Hole Compensation grows each hole's diameter
by twice the value entered. Right: a pin in a hole with 0.3 mm of clearance, Prusa's starting point for
parts that move.

resin.svg: a hollowed resin part for the Bean (Kudo3D printing guide): walls at least 1.5 mm, vent holes at
least 2 mm across near the base so the hollow can't hold a vacuum against the film.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PLA, arrow, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

PLATE = "#4a5568"
RESIN = "#d69e2e"


def edges() -> str:
    w, h = 900, 460
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Under a shelf: chamfer the corner, don't round it", "middle", 17, weight="bold"))
    # left: a shelf seen in section, overhanging edge rounded vs chamfered (printed upward from the plate)
    for k, (title, kind) in enumerate((("fillet: starts almost flat", "fillet"), ("45° chamfer: never past 45°", "chamfer"))):
        ox = 70 + k * 420
        base = 360
        p.append(f'<rect x="{ox - 20}" y="{base}" width="360" height="14" fill="{PLATE}"/>')
        # column rising, then a shelf sticking out to the right at the top
        col = f"M{ox + 40},{base} L{ox + 40},{base - 260} L{ox + 300},{base - 260} L{ox + 300},{base - 200} "
        if kind == "fillet":
            # quarter circle from (300, -200) back to the column at (100, -140)... drawn as an arc from shelf underside to column
            col += f"L{ox + 200},{base - 200} A100,100 0 0 0 {ox + 100},{base - 100} L{ox + 100},{base} Z"
        else:
            col += f"L{ox + 200},{base - 200} L{ox + 100},{base - 100} L{ox + 100},{base} Z"
        p.append(f'<path d="{col}" fill="{shade(PLA, 0.35)}" stroke="{shade(PLA, -0.4)}" stroke-width="2"/>')
        p.append(label(ox + 170, 92, title, "middle", 14, weight="bold"))
        if kind == "fillet":
            p.append(f'<circle cx="{ox + 196}" cy="{base - 198}" r="9" fill="none" stroke="{RED}" stroke-width="2.5"/>')
            p.append(label(ox + 214, base - 170, "nearly horizontal:", "start", 12, shade(RED, -0.2), "bold"))
            p.append(label(ox + 214, base - 155, "prints onto air", "start", 12, shade(RED, -0.2)))
        else:
            p.append(label(ox + 162, base - 140, "45°", "start", 13, shade(GREEN, -0.4), "bold"))
            p.append(label(ox + 214, base - 170, "each layer half", "start", 12, shade(GREEN, -0.4), "bold"))
            p.append(label(ox + 214, base - 155, "on the one below", "start", 12, shade(GREEN, -0.4)))
        # bottom edge chamfer for elephant's foot (only on the right one)
        if kind == "chamfer":
            p.append(f'<path d="M{ox + 40},{base} L{ox + 40},{base - 6}" stroke="{shade(PLA, -0.4)}" stroke-width="2"/>')
    p.append(label(450, 410, "A chamfer on edges that touch the plate also hides the first layer's flare, the elephant's foot.", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "Two sections of a shelf printed upward from the plate. On the left the shelf's "
               "underside meets the column with a rounded fillet: near the shelf, the fillet's surface is almost "
               "horizontal and prints onto air. On the right the same corner is a 45 degree chamfer: every layer sits "
               "half on the one below, and it prints without support.")


def fits() -> str:
    w, h = 900, 470
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Holes print small; parts that move need a gap", "middle", 17, weight="bold"))
    # left: hole designed vs printed
    cx, cy, s = 230, 240, 22       # px per mm
    p.append(f'<rect x="{cx - 150}" y="{cy - 150}" width="300" height="300" rx="10" fill="{shade(PLA, 0.35)}" stroke="{shade(PLA, -0.4)}" stroke-width="2"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{2.95 * s}" fill="none" stroke="{MUTED}" stroke-width="2" stroke-dasharray="6 4"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{2.83 * s}" fill="#fdf8ee" stroke="{shade(PLA, -0.5)}" stroke-width="2"/>')
    p.append(label(cx, cy - 4, "M6 screw 5.9", "middle", 13, MUTED, "bold"))
    p.append(label(cx, cy + 14, "hole 5.66", "middle", 13, shade(RED, -0.2), "bold"))
    p.append(label(cx, cy + 175, "Bambu's M6 test hole: 0.24 mm small.", "middle", 13, weight="bold"))
    p.append(label(cx, cy + 193, "XY Hole Compensation adds twice", "middle", 12, MUTED))
    p.append(label(cx, cy + 209, "its value to every hole's diameter.", "middle", 12, MUTED))
    # right: pin in hole with clearance (exaggerated)
    cx2 = 640
    p.append(f'<rect x="{cx2 - 150}" y="{cy - 150}" width="300" height="300" rx="10" fill="{shade(PLA, 0.35)}" stroke="{shade(PLA, -0.4)}" stroke-width="2"/>')
    p.append(f'<circle cx="{cx2}" cy="{cy}" r="96" fill="#fdf8ee" stroke="{shade(PLA, -0.5)}" stroke-width="2"/>')
    p.append(f'<circle cx="{cx2}" cy="{cy}" r="80" fill="{shade("#3182ce", 0.35)}" stroke="{shade("#3182ce", -0.4)}" stroke-width="2"/>')
    p.append(label(cx2, cy + 5, "pin", "middle", 14, shade("#3182ce", -0.5), "bold"))
    p.append(arrow(cx2 + 80, cy, cx2 + 94, cy, AMBER, 2))
    p.append(label(cx2 + 100, cy - 16, "gap", "start", 12, shade(AMBER, -0.5), "bold"))
    p.append(label(cx2, cy + 175, "A part that moves: start at 0.3 mm", "middle", 13, weight="bold"))
    p.append(label(cx2, cy + 193, "of clearance, then test and adjust.", "middle", 12, MUTED))
    p.append(label(cx2, cy + 209, "(gap drawn exaggerated)", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "Left: Bambu Lab's measured example, an M6 test hole printed at 5.66 millimetres "
               "against a screw about 5.9 across, 0.24 small, because the nozzle presses each line outward into the hole. Bambu Studio's XY Hole Compensation "
               "adds twice its value to every hole's diameter. Right: a pin inside a hole with a gap around it, drawn "
               "exaggerated; for parts that move, Prusa suggests starting at 0.3 millimetres of clearance and testing.")


def resin() -> str:
    w, h = 900, 470
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "A hollowed resin part: thin enough to save resin, vented so it can't suck", "middle", 17, weight="bold"))
    # build platform at top, part hanging below (resin prints upside down), film at bottom
    p.append(f'<rect x="200" y="80" width="500" height="22" fill="{PLATE}"/>')
    p.append(label(710, 96, "build platform", "start", 12, MUTED, "bold"))
    p.append(f'<rect x="150" y="402" width="600" height="8" fill="{shade("#90cdf4", 0.2)}" stroke="{shade("#90cdf4", -0.4)}"/>')
    p.append(label(760, 410, "film", "start", 12, MUTED, "bold"))
    # the part: a box hanging upside down from supports, base (original bottom) at top
    x0, x1, y0, y1, t = 300, 600, 140, 380, 22
    for xs in range(320, 600, 40):
        p.append(f'<line x1="{xs}" y1="102" x2="{xs}" y2="{y0}" stroke="{shade(RESIN, -0.3)}" stroke-width="2"/>')
    p.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{shade(RESIN, 0.2)}" stroke="{shade(RESIN, -0.4)}" stroke-width="2"/>')
    p.append(f'<rect x="{x0 + t}" y="{y0 + t}" width="{x1 - x0 - 2 * t}" height="{y1 - y0 - 2 * t}" fill="#fdf8ee" stroke="{shade(RESIN, -0.4)}" stroke-width="1.5"/>')
    # vent hole through the top wall (the part's base, near the platform)
    p.append(f'<rect x="{x0 + 60}" y="{y0}" width="16" height="{t}" fill="#fdf8ee"/>')
    p.append(f'<rect x="{x1 - 76}" y="{y0}" width="16" height="{t}" fill="#fdf8ee"/>')
    p.append(label(x0 + 68, y0 - 10, "vent", "middle", 12, shade(GREEN, -0.4), "bold"))
    p.append(label(x1 - 68, y0 - 10, "vent", "middle", 12, shade(GREEN, -0.4), "bold"))
    p.append(label(450, 250, "hollow", "middle", 15, MUTED, "bold"))
    p.append(label(450, 270, "less resin, less area to peel", "middle", 12, MUTED))
    # wall callout
    p.append(arrow(x1 + 60, 300, x1 + 4, 300, AMBER))
    p.append(label(x1 + 66, 296, "wall at least 1.5 mm", "start", 13, shade(AMBER, -0.5), "bold"))
    p.append(label(x1 + 66, 312, "(Kudo3D)", "start", 12, MUTED))
    p.append(arrow(x0 - 60, y0 + 10, x0 + 56, y0 + 10, GREEN))
    p.append(label(x0 - 66, y0 + 6, "vent holes at least 2 mm,", "end", 13, shade(GREEN, -0.45), "bold"))
    p.append(label(x0 - 66, y0 + 22, "near the base, out of sight", "end", 12, shade(GREEN, -0.45)))
    p.append(label(450, 445, "Printed upside down: the vents are in the part's base, which hangs nearest the platform.", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "A hollowed resin part hanging upside down from the build platform on supports, "
               "above the vat's film. Its walls are at least 1.5 millimetres thick, Kudo3D's minimum, around an empty "
               "inside that saves resin and peeling force. Two vent holes at least 2 millimetres across go through the "
               "part's base, which hangs nearest the platform, so the hollow can't hold a vacuum.")


if __name__ == "__main__":
    render("design_for_print", {"edges.svg": edges, "fits.svg": fits, "resin.svg": resin})
