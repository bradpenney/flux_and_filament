"""Figures for cnc/dust_and_finishing.md.

    python3 illustrations/cnc/dust_and_finishing.py

pentagon.svg: CCOHS, Combustible Dust: a fire needs fuel, oxygen and an ignition source; a dust explosion
adds dispersion (dust suspended in air) and confinement.

noise.svg: CCOHS, Noise - Occupational Exposure Limits in Canada, Table 1A: criterion level 85 dBA, 3 dBA
exchange rate (Nova Scotia's): 85 dBA 8 h, 88 4 h, 91 2 h, 94 1 h, 97 30 min, 100 15 min.

grits.svg: Wikipedia, Wood finishing: a typical sanding schedule along the grain, 80, 100, 120, 150, then
180 and sometimes 220 grit; each grit removes the scratches of the one before.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CNC, WOOD, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402


def pentagon() -> str:
    w, h = 900, 470
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Fine dust can burn, and in a cloud it can explode", "middle", 17, weight="bold"))
    cx, cy, r = 450, 270, 140
    names = (("fuel", "the dust itself", WOOD), ("oxygen", "the air", CNC), ("ignition", "a spark, a hot bit", RED),
             ("dispersion", "dust in the air", AMBER), ("confinement", "a bin, a duct, a room", MUTED))
    pts = []
    for i, (n, sub, col) in enumerate(names):
        a = math.radians(-90 + i * 72)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        pts.append((x, y))
    p.append(f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts[:3])}" fill="{shade(RED, 0.75)}" stroke="{shade(RED, -0.2)}" stroke-width="2"/>')
    p.append(f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{MUTED}" stroke-width="2" stroke-dasharray="7 5"/>')
    for i, ((x, y), (n, sub, col)) in enumerate(zip(pts, names)):
        p.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="40" fill="{shade(col, 0.5)}" stroke="{shade(col, -0.3)}" stroke-width="2"/>')
        p.append(label(x, y + 5, n, "middle", 13, shade(col, -0.6), "bold"))
        dx = 60 if (x > cx or i == 0) else -60
        dy = 4
        anchor = "start" if (x > cx or i == 0) else "end"
        p.append(label(x + dx, y + dy + (0 if i == 0 else 0), sub, anchor, 12, MUTED))
    tx = sum(x for x, _ in pts[:3]) / 3
    ty = sum(y for _, y in pts[:3]) / 3
    p.append(label(tx, ty - 2, "fire:", "middle", 13, shade(RED, -0.4), "bold"))
    p.append(label(tx, ty + 15, "these three", "middle", 13, shade(RED, -0.4), "bold"))
    p.append(label(450, 445, "Explosion: all five (CCOHS's \"dust pentagon\"). Flash fires can happen without confinement.", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "The dust pentagon from CCOHS. Fuel (the dust itself), oxygen (the air) and an "
               "ignition source (a spark or a hot bit) make the fire triangle. A dust explosion adds two more: "
               "dispersion, dust suspended in the air, and confinement, as in a bin, a duct or a room. Flash fires can "
               "happen without confinement.")


def noise() -> str:
    w, h = 900, 470
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Every 3 dB louder halves the safe time (85 dBA criterion, as in Nova Scotia)", "middle", 17, weight="bold"))
    rows = ((85, 480, "8 h"), (88, 240, "4 h"), (91, 120, "2 h"), (94, 60, "1 h"), (97, 30, "30 min"), (100, 15, "15 min"))
    x0, x1 = 200, 800
    for i, (db, mins, txt) in enumerate(rows):
        y = 90 + i * 55
        wbar = (x1 - x0) * mins / 480
        col = shade(GREEN, -0.1) if db == 85 else shade(AMBER, -0.05 * i)
        p.append(f'<rect x="{x0}" y="{y}" width="{wbar:.1f}" height="34" rx="4" fill="{col}" stroke="{shade(col, -0.3)}"/>')
        p.append(label(x0 - 14, y + 23, f"{db} dBA", "end", 15, weight="bold"))
        p.append(label(x0 + wbar + 10, y + 23, txt, "start", 14, shade(col, -0.5), "bold"))
    p.append(label(450, 440, "Maximum daily exposure without hearing protection, from CCOHS's table for a 3 dBA exchange rate", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "Bars of the maximum daily noise exposure at a criterion level of 85 dBA with a 3 "
               "dBA exchange rate, as in Nova Scotia: 85 dBA for 8 hours, 88 for 4 hours, 91 for 2 hours, 94 for 1 "
               "hour, 97 for 30 minutes and 100 for 15 minutes. Every 3 decibels louder halves the time.")


def grits() -> str:
    w, h = 900, 360
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "A sanding schedule: each grit removes the last one's scratches", "middle", 17, weight="bold"))
    grits_ = (80, 100, 120, 150, 180, 220)
    x0, step = 90, 128
    for i, g in enumerate(grits_):
        x = x0 + i * step
        depth = 46 * (80 / g) ** 1.2
        p.append(f'<rect x="{x}" y="110" width="100" height="120" rx="6" fill="{shade(WOOD, 0.35)}" stroke="{shade(WOOD, -0.4)}"/>')
        rnd = [(k * 37 + i * 11) % 90 for k in range(7)]
        for k, off in enumerate(rnd):
            yy = 125 + k * 15
            p.append(f'<line x1="{x + 6}" y1="{yy}" x2="{x + 94}" y2="{yy + 2}" stroke="{shade(WOOD, -0.5)}" stroke-width="{max(0.4, depth / 18):.2f}" stroke-opacity="0.7"/>')
        p.append(label(x + 50, 258, f"{g}", "middle", 18, weight="bold"))
        if i < len(grits_) - 1:
            p.append(f'<line x1="{x + 104}" y1="170" x2="{x + step - 4}" y2="170" stroke="{AMBER}" stroke-width="2.4" marker-end="url(#arrow)"/>')
    p.append(label(x0 + 2 * step + 50, 290, "remove defects, then refine", "middle", 13, MUTED))
    p.append(label(450, 330, "Sand along the grain, working through the grits in order: 220 is sometimes the last.", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "Six squares of wood, sanded at 80, 100, 120, 150, 180 and 220 grit, each with "
               "finer scratches than the last. Wikipedia's typical sanding schedule runs 80, 100, 120, 150, then 180 "
               "and sometimes 220, along the grain; each grit removes the scratches the one before left.")


if __name__ == "__main__":
    render("dust_and_finishing", {"pentagon.svg": pentagon, "noise.svg": noise, "grits.svg": grits})
