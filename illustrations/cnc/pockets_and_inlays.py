"""Figures for cnc/pockets_and_inlays.md.

    python3 illustrations/cnc/pockets_and_inlays.py

patterns.svg: two ways to clear the same pocket, from FreeCAD's Pocket operations (ClearingPattern ZigZag and
Offset; StepOver as a percent of the cutter's diameter; FinishingPasses "clears the stock left over from tool
deflection"). Schematic: a 1/4-inch (6.35 mm) bit at a 40% step over, 2.54 mm between rows.

corners.svg: why a flat-bottomed inlay can't fit. A round bit rounds every inside corner to its radius (CAM
Basics): the pocket's corners come out rounded at 3.175 mm for a 1/4-inch bit, while the plug, cut by a profile
around its outside, keeps sharp corners. The plug's corners hit before it seats.

vinlay.svg: a V-carve inlay in section, with a 60-degree V-bit (half-angle 30 degrees, so each wall moves
0.577 mm sideways per mm of depth). Terms from Vectric's VCarve Inlay toolpath help: the Pocket Depth, the Glue Gap
between the top of the plug and the bottom of the pocket, and the Surface Clearance between the two boards.
The example is 5 mm deep; the gaps are drawn larger than life.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CNC, WOOD, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

INK = "#1a202c"
WIRE = "#4a5568"
INLAY = shade(WOOD, -0.5)   # a darker wood for the plug


def patterns() -> str:
    w, h = 900, 380
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Two ways to clear the same pocket", "middle", 17, weight="bold"))
    for i, (name, note) in enumerate((("ZigZag", "rows back and forth, then one pass round the wall"),
                                      ("Offset", "rings that follow the wall inward"))):
        x0, y0, s = 120 + i * 400, 80, 240
        p.append(f'<rect x="{x0}" y="{y0}" width="{s}" height="{s - 40}" rx="14" fill="{shade(WOOD, 0.55)}" stroke="{shade(WOOD, -0.3)}" stroke-width="2"/>')
        r = 14
        if name == "ZigZag":
            pts, y, k = [], y0 + r + 6, 0
            while y < y0 + s - 40 - r:
                xa, xb = (x0 + r + 6, x0 + s - r - 6) if k % 2 == 0 else (x0 + s - r - 6, x0 + r + 6)
                pts += [(xa, y), (xb, y)]
                y += 22
                k += 1
            p.append(f'<polyline points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in pts)}" fill="none" stroke="{CNC}" stroke-width="2.2"/>')
            p.append(f'<rect x="{x0 + r}" y="{y0 + r}" width="{s - 2 * r}" height="{s - 40 - 2 * r}" rx="4" fill="none" stroke="{AMBER}" stroke-width="2.4" stroke-dasharray="7 4"/>')
            p.append(label(x0 + s + 14, y0 + r + 24, "step over", "start", 12, MUTED, "bold"))
            p.append(f'<line x1="{x0 + s - 4}" y1="{y0 + r + 6}" x2="{x0 + s - 4}" y2="{y0 + r + 28}" stroke="{INK}" stroke-width="1.5"/>')
        else:
            for k in range(5):
                d = r + k * 22
                if d * 2 >= s - 40:
                    break
                p.append(f'<rect x="{x0 + d}" y="{y0 + d}" width="{s - 2 * d}" height="{s - 40 - 2 * d}" rx="{max(2, 12 - k * 3)}" fill="none" stroke="{CNC}" stroke-width="2.2"/>')
        p.append(label(x0 + s / 2, y0 + s - 10, name, "middle", 15, INK, "bold"))
        p.append(label(x0 + s / 2, y0 + s + 10, note, "middle", 12, MUTED))
    p.append(label(450, 350, "Blue: the bit's centre on the clearing passes. Orange dashes: the finishing pass along the wall.",
                   "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "Two plan views of the same rounded-rectangle pocket. On the left, ZigZag: the "
               "bit's centre runs straight rows back and forth across the pocket, each row one step over from the last, "
               "then a dashed finishing pass runs once around the wall. On the right, Offset: the bit's centre runs "
               "rings that follow the wall shape inward, each one step over inside the last.")


def corners() -> str:
    w, h = 900, 360
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "A flat-bottomed inlay: the corners don't match", "middle", 17, weight="bold"))
    # pocket: square with rounded inside corners
    s, r = 180, 36
    x0, y0 = 120, 90
    p.append(f'<rect x="{x0 - 30}" y="{y0 - 30}" width="{s + 60}" height="{s + 60}" fill="{shade(WOOD, 0.15)}" stroke="{shade(WOOD, -0.3)}"/>')
    p.append(f'<rect x="{x0}" y="{y0}" width="{s}" height="{s}" rx="{r}" fill="{shade(WOOD, -0.25)}" stroke="{INK}" stroke-width="1.5"/>')
    p.append(label(x0 + s / 2, y0 + s + 52, "the pocket", "middle", 14, INK, "bold"))
    p.append(label(x0 + s / 2, y0 + s + 70, "inside corners round to the bit's radius", "middle", 12, MUTED))
    p.append(f'<circle cx="{x0 + r}" cy="{y0 + r}" r="{r}" fill="none" stroke="{CNC}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    p.append(label(x0 + r + 4, y0 + r + 4, "bit", "middle", 11, "#ffffff", "bold"))
    # plug: sharp square
    x1 = 560
    p.append(f'<rect x="{x1}" y="{y0}" width="{s}" height="{s}" fill="{INLAY}" stroke="{INK}" stroke-width="1.5"/>')
    p.append(label(x1 + s / 2, y0 + s + 52, "the plug", "middle", 14, INK, "bold"))
    p.append(label(x1 + s / 2, y0 + s + 70, "cut around the outside: corners stay sharp", "middle", 12, MUTED))
    # plug outline overlaid on pocket, showing the four clashes
    p.append(f'<rect x="{x0}" y="{y0}" width="{s}" height="{s}" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="6 4"/>')
    for cx, cy in ((x0, y0), (x0 + s, y0), (x0, y0 + s), (x0 + s, y0 + s)):
        p.append(f'<circle cx="{cx}" cy="{cy}" r="9" fill="none" stroke="{RED}" stroke-width="2.4"/>')
    p.append(label(x0 + s + 46, y0 + 20, "plug's outline", "start", 12, RED, "bold"))
    p.append(label(x0 + s + 46, y0 + 36, "hits at every corner", "start", 12, RED))
    return svg(w, h, "\n".join(p), "Plan views. On the left, a square pocket cut with an end mill: its four inside "
               "corners are rounded to the bit's radius, shown by a dashed circle in one corner. On the right, a square "
               "plug cut around its outside, with sharp corners. A dashed red outline of the plug laid over the pocket "
               "overlaps the wood at all four rounded corners, so the plug can't drop in.")


def vinlay() -> str:
    w, h = 900, 470
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "A V-carve inlay in section, 60° V-bit", "middle", 17, weight="bold"))
    t = math.tan(math.radians(30))
    k = 12  # px per mm
    D, g, sc, wf = 5.0, 0.6, 1.6, 6.0  # depth, glue gap, surface clearance, floor width (gaps exaggerated)

    def pocket_poly(cx, top):
        half_top = wf / 2 + D * t
        return [(cx - half_top * k - 40, top), (cx - half_top * k, top), (cx - wf / 2 * k, top + D * k),
                (cx + wf / 2 * k, top + D * k), (cx + half_top * k, top), (cx + half_top * k + 40, top),
                (cx + half_top * k + 40, top + 8.5 * k), (cx - half_top * k - 40, top + 8.5 * k)]

    def plug_poly(cx, base, up):
        """The plug's ridge: tip width at depth D - g, walls on the same 30 degree slope."""
        hgt = D - g + sc
        half_tip = wf / 2 + g * t
        half_root = half_tip + hgt * t
        sgn = -1 if up else 1
        tip = base + sgn * hgt * k
        return [(cx - half_root * k - 40, base), (cx - half_root * k, base), (cx - half_tip * k, tip),
                (cx + half_tip * k, tip), (cx + half_root * k, base), (cx + half_root * k + 40, base),
                (cx + half_root * k + 40, base - sgn * 3 * k), (cx - half_root * k - 40, base - sgn * 3 * k)]

    poly = lambda pts, fill: f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="{fill}" stroke="{INK}" stroke-width="1.4"/>'
    # 1: the pocket
    cx = 150
    top = 150
    p.append(label(cx, 92, "1. Pocket, in the base", "middle", 14, INK, "bold"))
    p.append(poly(pocket_poly(cx, top), shade(WOOD, 0.15)))
    p.append(f'<line x1="{cx + 92}" y1="{top}" x2="{cx + 92}" y2="{top + D * k}" stroke="{CNC}" stroke-width="2"/>')
    p.append(label(cx + 98, top + D * k / 2 + 4, "Pocket", "start", 12, shade(CNC, -0.3), "bold"))
    p.append(label(cx + 98, top + D * k / 2 + 20, "Depth", "start", 12, shade(CNC, -0.3), "bold"))
    p.append(label(cx, top + 8.5 * k + 22, "flat floor: cleared by an end mill", "middle", 11, MUTED))
    # 2: the plug, as cut (ridge up)
    cx2, base2 = 430, 230
    p.append(label(cx2, 92, "2. Plug, mirrored, in the inlay board", "middle", 14, INK, "bold"))
    p.append(poly(plug_poly(cx2, base2, True), INLAY))
    p.append(label(cx2, base2 + 3 * k + 22, "same V-bit, same wall angle", "middle", 11, MUTED))
    # 3: assembled: plug flipped into the pocket
    cx3, top3 = 680, 230
    p.append(label(cx3, 92, "3. Glued in", "middle", 14, INK, "bold"))
    p.append(poly(pocket_poly(cx3, top3), shade(WOOD, 0.15)))
    p.append(poly(plug_poly(cx3, top3 - sc * k, False), INLAY))
    # glue gap and clearance callouts
    p.append(f'<line x1="{cx3 + 30}" y1="{top3 + (D - g) * k}" x2="{cx3 + 30}" y2="{top3 + D * k}" stroke="{AMBER}" stroke-width="3"/>')
    p.append(label(cx3 + 36, top3 + D * k + 18, "Glue Gap", "start", 12, shade(AMBER, -0.4), "bold"))
    p.append(f'<line x1="{cx3 + 112}" y1="{top3 - sc * k}" x2="{cx3 + 112}" y2="{top3}" stroke="{AMBER}" stroke-width="3"/>')
    p.append(label(cx3 + 140, top3 - 14, "Surface", "start", 12, shade(AMBER, -0.4), "bold"))
    p.append(label(cx3 + 140, top3 + 2, "Clearance", "start", 12, shade(AMBER, -0.4), "bold"))
    p.append(f'<line x1="{cx3 - 120}" y1="{top3 - 5}" x2="{cx3 + 120}" y2="{top3 - 5}" stroke="{RED}" stroke-width="2" stroke-dasharray="8 5"/>')
    p.append(label(cx3, top3 + 8.5 * k + 22, "red dashes: cut the inlay board off here,", "middle", 11, RED))
    p.append(label(cx3, top3 + 8.5 * k + 38, "then plane or sand flush", "middle", 11, RED))
    p.append(label(450, 440, "The walls meet before the plug bottoms out: that's what makes it tight. Gaps drawn larger than life.",
                   "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "Three cross-sections of a V-carve inlay cut with a 60 degree V-bit. 1: the pocket "
               "in the base board, a groove with walls sloping at the bit's angle down to a flat floor at the Pocket "
               "Depth. 2: the plug, a ridge with the same wall angle standing up from the inlay board, its shape the "
               "mirror image of the pocket. 3: the inlay board flipped and the ridge pressed into the pocket: the "
               "sloping walls meet, leaving a Glue Gap between the ridge's top and the pocket floor and a Surface "
               "Clearance between the two boards. A dashed line slightly above the base board's surface marks where the "
               "inlay board is cut off before planing or sanding flush.")


if __name__ == "__main__":
    render("pockets_and_inlays", {"patterns.svg": patterns, "corners.svg": corners, "vinlay.svg": vinlay})
