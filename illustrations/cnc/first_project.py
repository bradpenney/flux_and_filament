"""Figures for cnc/first_project.md.

    python3 illustrations/cnc/first_project.py

plan.svg: the job seen from above. A 300 x 140 mm board, 18 mm thick, work zero at its front-left corner;
a 200 x 80 mm sign centred on it; the outside profile's path one 1/4-inch bit radius (3.175 mm) out from
the sign (CAM Basics); four tabs; clamps at each end, clear of the bit's outer edge (Workholding).

section.svg: a cut through the profile, side view. Step Down 4 mm to a Final Depth of -18.5 mm gives
passes at -4, -8, -12, -16 and -18.5 (the CAM Basics practice question); the last 0.5 mm goes into the
spoilboard. The lettering's V-carve sits at the top, cut first, at most 4 mm deep (an 8 mm stroke with a
90-degree bit, V-Carving).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CNC, WOOD, arrow, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

CLAMP = "#4a5568"
SPOIL = "#b9a78f"


def plan() -> str:
    w, h = 900, 520
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "The job from above: what's cut, where it runs, and what holds the board", "middle", 17, weight="bold"))
    s = 2.0                       # px per mm
    ox, oy = 60, 400              # board's front-left corner (work zero), y grows upward in mm

    def X(mm):
        return ox + mm * s

    def Y(mm):
        return oy - mm * s

    # board
    p.append(f'<rect x="{X(0)}" y="{Y(140)}" width="{300 * s}" height="{140 * s}" fill="{shade(WOOD, 0.25)}" stroke="{shade(WOOD, -0.4)}" stroke-width="1.6"/>')
    # clamps at the ends
    for x0 in (0, 280):
        p.append(f'<rect x="{X(x0)}" y="{Y(95)}" width="{20 * s}" height="{50 * s}" rx="4" fill="{CLAMP}" stroke="{shade(CLAMP, -0.4)}"/>')
    p.append(label(X(10), Y(95) - 8 + 50 * s + 22, "clamp", "middle", 12, shade(CLAMP, -0.3), "bold"))
    p.append(label(X(290), Y(95) - 8 + 50 * s + 22, "clamp", "middle", 12, shade(CLAMP, -0.3), "bold"))
    # sign outline
    p.append(f'<rect x="{X(50)}" y="{Y(110)}" width="{200 * s}" height="{80 * s}" fill="{shade(WOOD, 0.45)}" stroke="{shade(WOOD, -0.6)}" stroke-width="2"/>')
    # profile path, one radius out
    r = 3.175
    p.append(f'<rect x="{X(50 - r)}" y="{Y(110 + r)}" width="{(200 + 2 * r) * s}" height="{(80 + 2 * r) * s}" rx="{r * s}" fill="none" stroke="{CNC}" stroke-width="2" stroke-dasharray="7 5"/>')
    # tabs
    for tx, ty, horiz in ((110, 30, True), (190, 30, True), (110, 110, True), (190, 110, True)):
        if horiz:
            p.append(f'<rect x="{X(tx - 5)}" y="{Y(ty) - 6}" width="{10 * s}" height="12" fill="{AMBER}" stroke="{shade(AMBER, -0.4)}"/>')
    # lettering stand-in
    p.append(label(X(150), Y(62), "NAME", "middle", 54, shade(WOOD, -0.7), "bold"))
    p.append(label(X(150), Y(40), "V-carved lettering, cut first", "middle", 13, shade(WOOD, -0.7)))
    # origin
    p.append(f'<circle cx="{X(0)}" cy="{Y(0)}" r="7" fill="{RED}" stroke="white" stroke-width="2"/>')
    p.append(label(X(0) + 12, Y(0) + 24, "work zero: X0 Y0 at this corner, Z0 on top", "start", 12, shade(RED, -0.3), "bold"))
    # callouts on the right
    cx = X(300) + 18
    p.append(label(cx, Y(122), "sign 200 x 80 mm", "start", 12, shade(WOOD, -0.7), "bold"))
    p.append(label(cx, Y(122) + 16, "board 300 x 140 x 18", "start", 12, MUTED))
    p.append(f'<line x1="{cx}" y1="{Y(86)}" x2="{cx + 24}" y2="{Y(86)}" stroke="{CNC}" stroke-width="2" stroke-dasharray="7 5"/>')
    p.append(label(cx, Y(86) + 18, "profile path,", "start", 12, shade(CNC, -0.3), "bold"))
    p.append(label(cx, Y(86) + 32, "3.175 mm out", "start", 12, shade(CNC, -0.3)))
    p.append(f'<rect x="{cx}" y="{Y(52) - 6}" width="24" height="12" fill="{AMBER}" stroke="{shade(AMBER, -0.4)}"/>')
    p.append(label(cx, Y(52) + 24, "tabs hold the sign", "start", 12, shade(AMBER, -0.5), "bold"))
    p.append(label(cx, Y(52) + 38, "after the last pass", "start", 12, shade(AMBER, -0.5)))
    # clearance dimension at right end
    y = Y(8)
    p.append(f'<line x1="{X(250 + 2 * r)}" y1="{y}" x2="{X(280)}" y2="{y}" stroke="{GREEN}" stroke-width="2"/>')
    for xx in (X(250 + 2 * r), X(280)):
        p.append(f'<line x1="{xx}" y1="{y - 6}" x2="{xx}" y2="{y + 6}" stroke="{GREEN}" stroke-width="2"/>')
    p.append(label((X(250 + 2 * r) + X(280)) / 2, y - 10, "23.6 mm clear", "middle", 12, shade(GREEN, -0.45), "bold"))
    return svg(w, h, "\n".join(p), "The job seen from above. A 300 by 140 millimetre board, 18 millimetres thick, with "
               "work zero at its front-left corner and Z zero on its top. A 200 by 80 millimetre sign is centred on it "
               "with its lettering in the middle, V-carved first. A dashed path runs 3.175 millimetres outside the sign: "
               "the centre of the quarter-inch bit for the outside profile. Four tabs on the long sides hold the sign "
               "after the last pass. Clamps hold each end of the board, 23.6 millimetres clear of the bit's outer edge.")


def section() -> str:
    w, h = 900, 470
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "The profile in section: five passes, the last one into the spoilboard", "middle", 17, weight="bold"))
    s = 14                        # px per mm of depth
    top = 110
    bx0, bx1 = 120, 760

    def Z(mm):                    # mm below the top of the stock (positive down)
        return top + mm * s

    # spoilboard and board
    p.append(f'<rect x="{bx0 - 40}" y="{Z(18)}" width="{bx1 - bx0 + 80}" height="{4 * s}" fill="{SPOIL}" stroke="{shade(SPOIL, -0.4)}"/>')
    p.append(label(bx1 + 30, Z(20) + 5, "spoilboard", "end", 12, shade(SPOIL, -0.6), "bold"))
    # sign (left) and waste (right) with the cut slot between
    slot0, slot1 = 430, 430 + 6.35 * s
    p.append(f'<rect x="{bx0}" y="{Z(0)}" width="{slot0 - bx0}" height="{18 * s}" fill="{shade(WOOD, 0.3)}" stroke="{shade(WOOD, -0.4)}"/>')
    p.append(f'<rect x="{slot1}" y="{Z(0)}" width="{bx1 - slot1}" height="{18 * s}" fill="{shade(WOOD, 0.15)}" stroke="{shade(WOOD, -0.4)}"/>')
    p.append(f'<rect x="{slot0}" y="{Z(18)}" width="{slot1 - slot0}" height="{0.5 * s}" fill="{shade(SPOIL, -0.25)}"/>')
    # pass lines inside the slot
    depths = (4, 8, 12, 16, 18.5)
    prev = 0
    for i, d in enumerate(depths):
        y0, y1 = Z(prev), Z(d)
        p.append(f'<rect x="{slot0}" y="{y0}" width="{slot1 - slot0}" height="{y1 - y0}" fill="{shade(CNC, 0.55 - i * 0.08)}" stroke="{shade(CNC, -0.2)}" stroke-width="1"/>')
        p.append(label(slot1 + 10, y1 - 4, f"pass {i + 1}: Z {-d:g}", "start", 12, shade(CNC, -0.4), "bold"))
        prev = d
    p.append(label((slot0 + slot1) / 2, Z(0) - 10, "6.35", "middle", 12, MUTED))
    # V-carve on the sign's top
    vx = 260
    p.append(f'<polygon points="{vx - 4 * s},{Z(0)} {vx + 4 * s},{Z(0)} {vx},{Z(4)}" fill="#fdf8ee" stroke="{shade(WOOD, -0.6)}" stroke-width="1.6"/>')
    p.append(label(vx, Z(4) + 22, "V-carved stroke, 8 mm wide,", "middle", 12, shade(WOOD, -0.7), "bold"))
    p.append(label(vx, Z(4) + 38, "4 mm deep: cut first", "middle", 12, shade(WOOD, -0.7)))
    # labels for stock / waste
    p.append(label(bx0 + 10, Z(12), "sign", "start", 14, shade(WOOD, -0.7), "bold"))
    p.append(label(bx1 - 10, Z(12), "waste", "end", 14, shade(WOOD, -0.6), "bold"))
    # Z0 and thickness
    p.append(f'<line x1="{bx0 - 50}" y1="{Z(0)}" x2="{bx0 - 8}" y2="{Z(0)}" stroke="{RED}" stroke-width="2"/>')
    p.append(label(bx0 - 54, Z(0) + 5, "Z0", "end", 13, shade(RED, -0.3), "bold"))
    p.append(arrow(bx0 - 30, Z(0) + 6, bx0 - 30, Z(18) - 6, MUTED, 1.6))
    p.append(label(bx0 - 38, Z(9) + 5, "18", "end", 13, MUTED, "bold"))
    p.append(label(450, h - 32, "Step Down 4 mm to a Final Depth of -18.5 mm: four full passes and a last one of 2.5 mm, 0.5 mm into the spoilboard",
                   "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "A side section through the profile cut. The 18 millimetre board sits on the "
               "spoilboard with Z zero on its top. The slot the quarter-inch bit cuts, 6.35 millimetres wide, between the "
               "sign and the waste, is cut in five passes: Z minus 4, minus 8, minus 12, minus 16, and minus 18.5, the last "
               "0.5 millimetres into the spoilboard. On the sign's top, a V-carved stroke 8 millimetres wide and 4 "
               "millimetres deep was cut first.")


if __name__ == "__main__":
    render("first_project", {"plan.svg": plan, "section.svg": section})
