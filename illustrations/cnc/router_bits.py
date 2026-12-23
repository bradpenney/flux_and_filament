"""Figures for cnc/router_bits.md.

    python3 illustrations/cnc/router_bits.py

Spiral directions: Woodsmith, "A Look at Spiral Flute Router Bits" (upcut lifts chips and can fuzz the top
surface; downcut pushes chips and fibres down for a clean top edge; compression has upcut flutes at the tip and
downcut above, and the cut must engage both). Whiteside: downcuts prevent "the tendency to lift small workpieces".

V-bit width: plain geometry. A V-bit of included angle theta cut to depth d leaves a groove 2 d tan(theta / 2) wide.

Stick-out: an end-loaded cantilever deflects F L^3 / (3 E I) (Gere and Goodno, via Wikipedia "Deflection
(engineering)"), and a round shank's I is pi d^4 / 64, so at one side load the tip moves as L^3 / d^4.
"""
from __future__ import annotations

import math
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CNC, STEEL, WOOD, arrow, label, render  # noqa: E402
from style3d import AMBER, MUTED, common_defs, cyl_gradient, panel, shade, svg  # noqa: E402


def vee_width(depth_mm: float, angle_deg: float) -> float:
    return 2 * depth_mm * math.tan(math.radians(angle_deg / 2))


def deflection_ratio(stick: Fraction, dia: Fraction, stick0: Fraction, dia0: Fraction) -> Fraction:
    return (stick / stick0) ** 3 * (dia0 / dia) ** 4


# --- 1. three spirals -------------------------------------------------------------------
def _bit(x, top, flute_top, flute_bot, kind):
    """A spiral bit seen from the side: shank above, fluted body below. kind: up, down or compression."""
    w = 34
    p = [f'<rect x="{x - w / 2}" y="{top}" width="{w}" height="{flute_top - top}" fill="url(#shank)" rx="3"/>',
         f'<rect x="{x - w / 2}" y="{flute_top}" width="{w}" height="{flute_bot - flute_top}" fill="url(#body)" rx="4"/>']
    split = flute_bot - 46 if kind == "compression" else None
    y = flute_top + 6
    while y < flute_bot - 6:
        slope = 1 if (kind == "up" or (split is not None and y > split)) else -1
        p.append(f'<line x1="{x - w / 2 + 2}" y1="{y + slope * 7:.1f}" x2="{x + w / 2 - 2}" y2="{y - slope * 7:.1f}" '
                 f'stroke="{shade(STEEL, -0.55)}" stroke-width="3" stroke-linecap="round"/>')
        y += 15
    return p


def spirals() -> str:
    w, h = 860, 470
    p = [common_defs(cyl_gradient("shank", STEEL, vertical=True) + cyl_gradient("body", shade(STEEL, -0.1), vertical=True)),
         panel(10, 10, w - 20, h - 20)]
    p.append(label(430, 44, "The helix decides which way the chips go, and which face of the cut stays clean", "middle", 17, weight="bold"))
    slab_top, slab_bot = 230, 330
    p.append(f'<rect x="40" y="{slab_top}" width="{w - 80}" height="{slab_bot - slab_top}" fill="{shade(WOOD, 0.45)}" stroke="{shade(WOOD, -0.25)}"/>')
    for gy in range(slab_top + 14, slab_bot, 18):
        p.append(f'<line x1="44" y1="{gy}" x2="{w - 44}" y2="{gy + 3}" stroke="{shade(WOOD, 0.1)}" stroke-width="1.2"/>')
    cols = [(160, "up", "Upcut", "chips lifted up and out", "top edge can fuzz or tear"),
            (430, "down", "Downcut", "chips pushed down into the cut", "top edge clean; holds small parts down"),
            (700, "compression", "Compression", "upcut tip, downcut body", "both faces clean, once the cut is deep enough")]
    for x, kind, name, chips, faces in cols:
        p.append(f'<rect x="{x - 24}" y="{slab_top}" width="48" height="{slab_bot - slab_top}" fill="#fdf8ee" opacity="0.85"/>')
        p += _bit(x, 90, 150, slab_bot - 4, kind)
        if kind == "up":
            p.append(arrow(x + 46, slab_bot - 30, x + 46, slab_top - 50))
        elif kind == "down":
            p.append(arrow(x + 46, slab_top - 20, x + 46, slab_bot - 20))
        else:
            p.append(arrow(x + 46, slab_top - 10, x + 46, slab_top + 40))
            p.append(arrow(x + 46, slab_bot - 4, x + 46, slab_bot - 48))
            p.append(f'<line x1="{x - 30}" y1="{slab_bot - 50}" x2="{x + 30}" y2="{slab_bot - 50}" stroke="{AMBER}" stroke-dasharray="4 3"/>')
        p.append(label(x, 372, name, "middle", 16, weight="bold"))
        p.append(label(x, 396, chips, "middle", 13, MUTED))
        p.append(label(x, 418, faces, "middle", 13, MUTED))
    p.append(label(56, slab_top - 8, "top face", size=13, fill=MUTED))
    p.append(label(56, slab_bot + 20, "bottom face", size=13, fill=MUTED))
    return svg(w, h, "\n".join(p), "Three spiral bits cutting through a board, seen from the side. The upcut lifts chips up "
               "and out of the cut and can fuzz the top edge. The downcut pushes chips down into the cut, leaves a clean top "
               "edge and holds small parts down. The compression bit has upcut flutes at its tip and downcut flutes above, so "
               "chips are squeezed toward the middle and both faces stay clean once the cut reaches past the upcut section.")


# --- 2. a V-bit's width depends on depth --------------------------------------------------
ANGLES = (60, 90)
DEPTHS = (1, 2, 3)


def vbit() -> str:
    w, h = 900, 340
    k = 22  # px per mm
    slab_w, gap = 410, 50
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "A V-bit's line gets wider the deeper it goes: width = 2 × depth × tan(angle ÷ 2)", "middle", 17, weight="bold"))
    for col, ang in enumerate(ANGLES):
        x0 = 30 + col * (slab_w + 20)
        top = 120
        p.append(f'<rect x="{x0}" y="{top}" width="{slab_w}" height="{3 * k + 70}" fill="{shade(WOOD, 0.45)}" stroke="{shade(WOOD, -0.25)}"/>')
        widths = [vee_width(d, ang) * k for d in DEPTHS]
        x = x0 + (slab_w - sum(widths) - gap * (len(widths) - 1)) / 2
        for d, wpx in zip(DEPTHS, widths):
            cx = x + wpx / 2
            p.append(f'<polygon points="{x:.1f},{top} {x + wpx:.1f},{top} {cx:.1f},{top + d * k}" fill="#fdf8ee" stroke="{CNC}" stroke-width="2"/>')
            p.append(label(cx, top + 3 * k + 46, f"{d} mm deep", "middle", 13, MUTED))
            p.append(label(cx, top - 12, f"{vee_width(d, ang):.2f} mm", "middle", 14, weight="bold"))
            x += wpx + gap
        p.append(label(x0 + slab_w / 2, top + 3 * k + 104, f"{ang}° V-bit", "middle", 16, weight="bold"))
    return svg(w, h, "\n".join(p), "Grooves cut by a 60 degree and a 90 degree V-bit at 1, 2 and 3 mm deep, drawn to scale. "
               + "; ".join(f"the {a} degree bit leaves " + ", ".join(f"{vee_width(d, a):.2f} mm at {d} mm" for d in DEPTHS)
                           for a in ANGLES) + ".")


# --- 3. stick-out and diameter ---------------------------------------------------------------
CASES = [  # (label, stick-out mm, shank diameter as a fraction of an inch)
    ("1/4-inch bit, 15 mm out", Fraction(15), Fraction(1, 4)),
    ("1/4-inch bit, 30 mm out", Fraction(30), Fraction(1, 4)),
    ("1/8-inch bit, 15 mm out", Fraction(15), Fraction(1, 8)),
]


def stickout() -> str:
    w, h = 860, 400
    base_l, base_d = CASES[0][1], CASES[0][2]
    ratios = [deflection_ratio(l, d, base_l, base_d) for _, l, d in CASES]
    p = [common_defs(cyl_gradient("shank", STEEL, vertical=True)), panel(10, 10, w - 20, h - 20)]
    p.append(label(430, 44, "How far a bit bends under the same side force: stick-out cubed, diameter to the fourth", "middle", 17, weight="bold"))
    x0, bar_y = 330, 110
    scale = 440 / max(ratios)
    for i, ((name, l, d), r) in enumerate(zip(CASES, ratios)):
        y = bar_y + i * 86
        p.append(label(x0 - 16, y + 24, name, "end", 15, weight="bold"))
        bw = max(6, float(r) * scale)
        p.append(f'<rect x="{x0}" y="{y}" width="{bw:.1f}" height="36" rx="6" fill="{CNC}"/>')
        p.append(f'<rect x="{x0}" y="{y}" width="{bw:.1f}" height="36" rx="6" fill="url(#gloss)" opacity="0.6"/>')
        p.append(label(x0 + bw + 12, y + 24, f"× {r}", size=16, weight="bold"))
    p.append(label(430, 372, "Doubling the stick-out bends the bit 8 times as far; halving the diameter, 16 times.", "middle", 14, MUTED))
    return svg(w, h, "\n".join(p), "Relative deflection under the same side force: a quarter-inch bit 15 mm out of the collet "
               f"bends 1 unit; 30 mm out, {ratios[1]} units; an eighth-inch bit 15 mm out, {ratios[2]} units.")


if __name__ == "__main__":
    render("router_bits", {"spirals.svg": spirals, "vbit.svg": vbit, "stickout.svg": stickout})
    for a in ANGLES:
        print(a, [round(vee_width(d, a), 3) for d in DEPTHS])
    print([deflection_ratio(l, d, CASES[0][1], CASES[0][2]) for _, l, d in CASES])
