"""Figures for cnc/v_carving.md.

    python3 illustrations/cnc/v_carving.py

FreeCAD's Vcarve (src/Mod/CAM/Path/Op/Vcarve.py): the path follows the region's centre line (a Voronoi
diagram); at each point depth = maximum-inscribed-circle radius / tan(cutting edge angle / 2), capped at
the depth where the bit's full diameter is reached (rMax / tan(angle / 2)) and at Final Depth.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CNC, STEEL, WOOD, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

DARK_WOOD = "#3b2a18"


def depth(half_width, angle):
    return half_width / math.tan(math.radians(angle / 2))


def centreline() -> str:
    w, h = 900, 470
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "V-carving: follow the centre, go deeper where the shape is wider", "middle", 17, weight="bold"))
    # top view: a tapered stroke from 2 mm to 10 mm wide over 120 mm
    k = 6.2  # px per mm
    x0, y_mid, L = 120, 150, 110
    w0, w1 = 2.0, 10.0
    top = [(x0 + t * k, y_mid - (w0 + (w1 - w0) * t / L) / 2 * k) for t in range(0, L + 1, 5)]
    bot = [(x, 2 * y_mid - y) for x, y in reversed(top)]
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in top + bot)
    p.append(f'<rect x="80" y="{y_mid - 52}" width="{L * k + 80}" height="104" fill="{WOOD}"/>')
    p.append(f'<polygon points="{pts}" fill="{shade(WOOD, -0.35)}"/>')
    p.append(f'<line x1="{x0}" y1="{y_mid}" x2="{x0 + L * k}" y2="{y_mid}" stroke="{AMBER}" stroke-width="2.4" stroke-dasharray="7 5"/>')
    for t in (15, 55, 100):
        r = (w0 + (w1 - w0) * t / L) / 2
        p.append(f'<circle cx="{x0 + t * k:.1f}" cy="{y_mid}" r="{r * k:.1f}" fill="none" stroke="#ffffff" stroke-width="2"/>')
    p.append(label(x0 + L * k + 54, y_mid - 62, "Top view: the shape to carve", "end", 13, MUTED))
    p.append(label(x0, y_mid + 70, "centre line (the tool's path)", "start", 13, AMBER, "bold"))
    p.append(label(x0 + 360, y_mid + 70, "circles: the widest fit at each point", "start", 13, MUTED))
    # section: depth along the stroke for a 90 degree bit
    sy = 320
    p.append(label(x0 + L * k + 54, sy - 30, "Section down the centre line, 90° V-bit", "end", 13, MUTED))
    p.append(f'<rect x="80" y="{sy}" width="{L * k + 80}" height="90" fill="{WOOD}"/>')
    dk = k * 1.5  # px per mm of depth, exaggerated 1.5x
    prof = [(x0 + t * k, sy + depth((w0 + (w1 - w0) * t / L) / 2, 90) * dk) for t in range(0, L + 1, 5)]
    pts = f"{x0},{sy} " + " ".join(f"{x:.1f},{y:.1f}" for x, y in prof) + f" {x0 + L * k},{sy}"
    p.append(f'<polygon points="{pts}" fill="{shade(WOOD, -0.35)}"/>')
    for t in (15, 55, 100):
        hw = (w0 + (w1 - w0) * t / L) / 2
        x = x0 + t * k
        d = depth(hw, 90)
        p.append(f'<line x1="{x:.1f}" y1="{sy}" x2="{x:.1f}" y2="{sy + d * dk:.1f}" stroke="#ffffff" stroke-width="2"/>')
        p.append(label(x, sy + d * dk + 18, f"{2 * hw:.1f} mm wide → {d:.1f} mm deep", "middle", 12, DARK_WOOD, "bold"))
    p.append(label(450, 448, "Depth = (width ÷ 2) ÷ tan(angle ÷ 2). Depths drawn 1.5× deeper than scale.", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "V-carving a tapered stroke, 2 mm wide at one end and 10 mm at the other. In the top view "
               "the tool's path is the stroke's centre line, and circles show the widest circle that fits at three points. "
               "In the section along the centre line, a 90-degree V-bit goes deeper as the stroke widens: "
               + ", ".join(f"{2 * hw:.1f} mm wide, {depth(hw, 90):.1f} mm deep" for hw in
                           ((w0 + (w1 - w0) * t / L) / 2 for t in (15, 55, 100)))
               + ". Depth is half the width divided by the tangent of half the bit's angle; depths are drawn 1.5 times "
               "deeper than scale.")


def section(cx, sy, half_w, angle, bit_r, k):
    """A V-groove cross-section in a strip of wood: returns svg parts and the depth reached."""
    d_needed = depth(half_w, angle)
    d_max = depth(bit_r, angle)
    d = min(d_needed, d_max)
    half_cut = d * math.tan(math.radians(angle / 2))
    p = [f'<rect x="{cx - 120}" y="{sy}" width="240" height="120" fill="{WOOD}"/>',
         f'<polygon points="{cx - half_cut * k:.1f},{sy} {cx},{sy + d * k:.1f} {cx + half_cut * k:.1f},{sy}" fill="{shade(WOOD, -0.45)}"/>']
    # the region's intended edges
    for sgn in (-1, 1):
        x = cx + sgn * half_w * k
        p.append(f'<line x1="{x:.1f}" y1="{sy - 16}" x2="{x:.1f}" y2="{sy + 6}" stroke="{CNC}" stroke-width="2.4"/>')
    # the bit, tip at the bottom of the groove
    tip_y = sy + d * k
    top_y = tip_y - bit_r * k / math.tan(math.radians(angle / 2))
    p.append(f'<polygon points="{cx},{tip_y:.1f} {cx - bit_r * k:.1f},{top_y:.1f} {cx + bit_r * k:.1f},{top_y:.1f}" fill="{STEEL}" opacity="0.4" stroke="{shade(STEEL, -0.5)}" stroke-width="1.6"/>')
    p.append(f'<rect x="{cx - bit_r * k:.1f}" y="{top_y - 40:.1f}" width="{2 * bit_r * k:.1f}" height="40" fill="{STEEL}" opacity="0.4" stroke="{shade(STEEL, -0.5)}" stroke-width="1.6"/>')
    return p, d, half_cut


def bits() -> str:
    w, h = 900, 440
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "The same groove, three ways", "middle", 17, weight="bold"))
    k = 8
    sy = 220
    cases = (("90° bit, 6 mm stroke", 3.0, 90, 6.35, GREEN),
             ("60° bit, 6 mm stroke", 3.0, 60, 6.35, GREEN),
             ("90° bit, 18 mm area", 9.0, 90, 6.35, RED))
    for i, (name, hw, ang, r, col) in enumerate(cases):
        cx = 160 + i * 290
        parts, d, half_cut = section(cx, sy, hw, ang, r, k)
        p += parts
        p.append(label(cx, 84, name, "middle", 15, weight="bold"))
        if col is GREEN:
            p.append(label(cx, 372, f"{d:.2f} mm deep, reaches both edges", "middle", 13, GREEN, "bold"))
        else:
            p.append(label(cx, 372, f"stops at {d:.2f} mm, {2 * half_cut:.1f} mm wide:", "middle", 13, RED, "bold"))
            p.append(label(cx, 392, f"{hw - half_cut:.2f} mm uncut each side", "middle", 13, RED, "bold"))
    p.append(label(450, 418, "All three bits are 1/2 inch (12.7 mm) across; blue marks are the shape's edges.", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "Three V-carved cross-sections, each with a V-bit half an inch (12.7 mm) across. A 90-degree bit in a 6 mm stroke reaches both edges at "
               "3.00 mm deep. A 60-degree bit in the same stroke goes 5.20 mm deep. A 90-degree bit in an area "
               "18 mm wide reaches its full diameter at 6.35 mm deep and stops there, cutting only 12.7 mm wide and leaving "
               "2.65 mm uncut on each side. A V-bit can't cut wider than its own diameter.")


if __name__ == "__main__":
    render("v_carving", {"centreline.svg": centreline, "bits.svg": bits})
    for hw, a in ((3, 90), (3, 60), (1.35, 90), (4.65, 90)):
        print(hw, a, round(depth(hw, a), 3))
