"""Figures for cnc/workholding_and_surfacing.md.

    python3 illustrations/cnc/workholding_and_surfacing.py

Locating vs supporting, positive stops vs friction: Wikipedia, "Fixture (tool)" (Henriksen 1973; Colvin and
Haas 1938). Surfacing: CNCCookbook "Spoilboard Cutter" (light cuts, about 2/3 of the cutter's diameter per
pass). The 1-1/8-inch cutter is a size that fits under the DWP611 manual's 1-3/8-inch maximum.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CNC, STEEL, WOOD, arrow, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

DARK_WOOD = "#3b2a18"
SPOIL = "#e3c49a"
DIA = 28.575  # 1-1/8 inch
STEP = DIA * 2 / 3


def holding() -> str:
    w, h = 900, 470
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Stops locate the board; clamps hold it down", "middle", 17, weight="bold"))
    p.append(f'<rect x="60" y="70" width="780" height="360" fill="{SPOIL}"/>')
    p.append(label(74, 92, "spoilboard", "start", 13, DARK_WOOD, "bold"))
    bx, by, bw, bh = 250, 150, 420, 220
    # stops: an L of two blocks on the left and bottom
    p.append(f'<rect x="{bx - 26}" y="{by}" width="26" height="{bh + 26}" fill="{shade(WOOD, -0.25)}" stroke="{DARK_WOOD}"/>')
    p.append(f'<rect x="{bx}" y="{by + bh}" width="{bw}" height="26" fill="{shade(WOOD, -0.25)}" stroke="{DARK_WOOD}"/>')
    p.append(label(bx - 36, by + bh / 2, "stop", "end", 13, DARK_WOOD, "bold"))
    p.append(label(bx + bw / 2, by + bh + 48, "stop", "middle", 13, DARK_WOOD, "bold"))
    p.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{WOOD}" stroke="{DARK_WOOD}"/>')
    p.append(label(bx + bw / 2, by + 26, "stock", "middle", 13, DARK_WOOD, "bold"))
    # the part's toolpath, inside, clear of the clamps
    p.append(f'<rect x="{bx + 70}" y="{by + 50}" width="{bw - 140}" height="{bh - 90}" rx="8" fill="none" stroke="{AMBER}" stroke-width="2.6" stroke-dasharray="8 5"/>')
    p.append(label(bx + bw / 2, by + bh - 52, "toolpath, kept clear of the clamps", "middle", 13, shade(AMBER, -0.45), "bold"))
    # clamps on the free sides
    for cx, cy in ((bx + bw - 6, by + 40), (bx + bw - 6, by + bh - 50), (bx + 90, by - 6), (bx + bw - 110, by - 6)):
        p.append(f'<rect x="{cx - 22}" y="{cy - 10}" width="44" height="20" rx="4" fill="{CNC}" stroke="{shade(CNC, -0.4)}"/>')
    p.append(label(bx + bw + 30, by + 50, "clamps press down:", "start", 13, CNC, "bold"))
    p.append(label(bx + bw + 30, by + 68, "friction holds it", "start", 13, CNC, "bold"))
    # cutting force arrows toward the stops
    p.append(arrow(bx + 120, by + 120, bx + 40, by + 180, RED))
    p.append(label(80, 320, "the cut pushes;", "start", 13, RED, "bold"))
    p.append(label(80, 338, "a stop can't slip", "start", 13, RED, "bold"))
    return svg(w, h, "\n".join(p), "Plan view of stock held on a spoilboard. Two stop blocks fixed to the spoilboard form an L "
               "against two edges of the board, so the board can't be pushed past them. Clamps on the other two sides press "
               "the board down and hold it by friction. The part's toolpath runs inside the board, clear of every clamp.")


def surfacing() -> str:
    w, h = 900, 500
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Surfacing: overlapping passes cut the spoilboard flat to the machine", "middle", 17, weight="bold"))
    # plan: passes of a 28.6 mm cutter stepping 19 mm
    k = 2.6
    x0, y0 = 80, 80
    p.append(f'<rect x="{x0}" y="{y0}" width="{180 * k}" height="{5 * STEP * k + 14}" fill="{SPOIL}"/>')
    for i in range(5):
        y = y0 + DIA / 2 * k + i * STEP * k - 6
        p.append(f'<rect x="{x0}" y="{y - DIA / 2 * k:.1f}" width="{180 * k}" height="{DIA * k:.1f}" fill="{CNC}" opacity="0.13"/>')
        p.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + 180 * k}" y2="{y:.1f}" stroke="{AMBER}" stroke-width="2" stroke-dasharray="7 5"/>')
    cy = y0 + DIA / 2 * k - 6
    p.append(f'<circle cx="{x0 + 40}" cy="{cy:.1f}" r="{DIA / 2 * k:.1f}" fill="none" stroke="{CNC}" stroke-width="2.4"/>')
    xb = x0 + 180 * k + 18
    p.append(f'<line x1="{xb}" y1="{cy:.1f}" x2="{xb}" y2="{cy + STEP * k:.1f}" stroke="{AMBER}" stroke-width="2.4"/>')
    p.append(label(xb + 8, cy + STEP * k / 2 + 5, f"step {STEP:.0f} mm", "start", 13, shade(AMBER, -0.45), "bold"))
    p.append(label(x0 + 90, cy + 5, f"cutter {DIA:.1f} mm (1-1/8 inch)", "start", 13, CNC, "bold"))
    # section: before and after
    sy = 420
    p.append(label(80, sy - 22, "Section: grooves and a slope before, one plane after", "start", 13, MUTED))
    pts = [(80, sy + 6), (200, sy + 3), (240, sy + 3), (244, sy + 14), (252, sy + 14), (256, sy + 2), (420, sy - 1),
           (460, sy - 1), (464, sy + 12), (470, sy + 12), (474, sy - 2), (800, sy - 6)]
    p.append(f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)} 800,{sy + 50} 80,{sy + 50}" fill="{SPOIL}" stroke="{DARK_WOOD}"/>')
    p.append(f'<line x1="80" y1="{sy + 16}" x2="800" y2="{sy + 16}" stroke="{GREEN}" stroke-width="2.6"/>')
    p.append(label(806, sy + 21, "new surface", "start", 13, shade(GREEN, -0.3), "bold"))
    return svg(w, h, "\n".join(p), f"Surfacing a spoilboard. In plan, a {DIA:.1f} mm (1-1/8 inch) cutter runs back and forth in "
               f"overlapping passes, each {STEP:.0f} mm, two-thirds of its diameter, from the last. In section, the old "
               "surface has cut-through grooves and a slight slope; the new surface is one plane, cut just below the "
               "deepest groove and parallel to the machine's travel.")


if __name__ == "__main__":
    render("workholding_and_surfacing", {"holding.svg": holding, "surfacing.svg": surfacing})
    print(round(STEP, 2))
