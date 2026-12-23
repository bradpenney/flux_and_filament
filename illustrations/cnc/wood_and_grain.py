"""Figures for cnc/wood_and_grain.md.

    python3 illustrations/cnc/wood_and_grain.py

Sources:
- Grain directions: Wikipedia "Wood grain" (with the grain clean; against it chipping or tear-out; end grain at
  right angles to it).
- Janka hardness: The Wood Database species pages (balsa 67, eastern white pine 380, basswood 410, Douglas fir 620,
  black cherry 950, black walnut 1,010, red oak 1,220, hard maple 1,450 lbf). Hardwood = angiosperm, softwood =
  gymnosperm: Wikipedia "Hardwood", "Softwood".
- Plywood plies alternate grain, odd number so the faces match: Wikipedia "Plywood". MDF has no knots or rings:
  Wikipedia "Medium-density fibreboard".
- Chip loads: Freud "Router Bit Feed and Speed for CNC" (2017), solid carbide, 1/4-inch bits, cut depth = diameter.
"""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CNC, WOOD, arrow, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

INK = "#1a202c"


def grain_lines(x, y, w, h, n, slope=0.0, wobble=3.0, colour=None, seed=1):
    """Long, slightly wavy lines across a rectangle: the fibres seen on a board's face."""
    rnd = random.Random(seed)
    colour = colour or shade(WOOD, -0.35)
    out = []
    for i in range(n):
        y0 = y + (i + 0.5) * h / n
        ph = rnd.random() * 6
        pts = []
        for k in range(0, 41):
            xx = x + w * k / 40
            yy = y0 + slope * (xx - x) + wobble * math.sin(ph + k / 4)
            pts.append(f"{xx:.1f},{yy:.1f}")
        out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{colour}" stroke-width="1.3" opacity="0.8"/>')
    return out


# --- 1. which way the grain runs past the bit --------------------------------------------
def grain() -> str:
    w, h = 900, 470
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "The grain the bit meets changes as it travels around a part", "middle", 17, weight="bold"))

    # left: top view of a board, a rectangular part cut out of it
    bx, by, bw, bh = 40, 80, 400, 300
    p.append(f'<clipPath id="board"><rect x="{bx}" y="{by}" width="{bw}" height="{bh}"/></clipPath>')
    p.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{shade(WOOD, 0.45)}" stroke="{shade(WOOD, -0.3)}"/>')
    p.append(f'<g clip-path="url(#board)">' + "".join(grain_lines(bx, by, bw, bh, 22)) + "</g>")
    px, py, pw, ph = 120, 160, 240, 140
    p.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="none" stroke="{CNC}" stroke-width="10" stroke-opacity="0.35"/>')
    p.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="none" stroke="{CNC}" stroke-width="2" stroke-dasharray="7 5"/>')
    p.append(label(bx + bw / 2, by + bh + 32, "Top view: the dashed path cuts a part out", "middle", 14, MUTED))
    p.append(label(bx + bw / 2, by + bh + 52, "of a board whose grain runs left to right", "middle", 14, MUTED))
    # side labels
    p.append(label(px + pw / 2, py - 14, "along the grain", "middle", 14, GREEN, "bold"))
    p.append(label(px + pw / 2, py + ph + 26, "along the grain", "middle", 14, GREEN, "bold"))
    p.append(label(px - 14, py + ph / 2 - 6, "end", "end", 14, RED, "bold"))
    p.append(label(px - 14, py + ph / 2 + 12, "grain", "end", 14, RED, "bold"))
    p.append(label(px + pw + 14, py + ph / 2 - 6, "end", "start", 14, RED, "bold"))
    p.append(label(px + pw + 14, py + ph / 2 + 12, "grain", "start", 14, RED, "bold"))

    # right: side view of fibres sloping up to a long edge, the bit travelling both ways
    sx, sy, sw, sh = 490, 80, 370, 190
    p.append(f'<clipPath id="slope"><rect x="{sx}" y="{sy}" width="{sw}" height="{sh}"/></clipPath>')
    p.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="{shade(WOOD, 0.45)}" stroke="{shade(WOOD, -0.3)}"/>')
    lines = []
    for i in range(-8, 16):  # fibres running up to the right, meeting the top edge at a slant
        x0 = sx + i * 34
        lines.append(f'<line x1="{x0}" y1="{sy + sh}" x2="{x0 + sh * 1.6:.0f}" y2="{sy}" stroke="{shade(WOOD, -0.35)}" stroke-width="1.4"/>')
    p.append('<g clip-path="url(#slope)">' + "".join(lines) + "</g>")
    p.append(f'<line x1="{sx}" y1="{sy}" x2="{sx + sw}" y2="{sy}" stroke="{INK}" stroke-width="2.5"/>')
    p.append(label(sx + sw / 2, sy + sh + 26, "Edge view: fibres slope up to the cut edge (the slope of the grain)", "middle", 13, MUTED))
    ay = sy + sh + 62
    p.append(arrow(sx + 30, ay, sx + 170, ay, colour=GREEN))
    p.append(label(sx + 30, ay + 26, "With the grain:", "start", 14, GREEN, "bold"))
    p.append(label(sx + 30, ay + 44, "the edge follows the lean", "start", 13, MUTED))
    p.append(label(sx + 30, ay + 62, "and shears the fibres", "start", 13, MUTED))
    p.append(arrow(sx + sw - 20, ay, sx + sw - 160, ay, colour=RED))
    p.append(label(sx + sw - 20, ay + 26, "Against the grain:", "end", 14, RED, "bold"))
    p.append(label(sx + sw - 20, ay + 44, "the edge gets under", "end", 13, MUTED))
    p.append(label(sx + sw - 20, ay + 62, "the fibres: tear-out", "end", 13, MUTED))
    return svg(w, h, "\n".join(p), "Left: a top view of a board with its grain running left to right, and a dashed toolpath "
               "cutting a rectangular part out of it. The two long sides run along the grain; the two short sides cut end "
               "grain. Right: an edge view of a board whose fibres slope up to the cut edge. Travelling the way the fibres "
               "lean is cutting with the grain and shears them cleanly; travelling the other way gets under the fibres and "
               "can lift them, which is tear-out.")


# --- 2. Janka hardness ------------------------------------------------------------------------
SPECIES = [  # name, lbf, hardwood?
    ("Balsa", 67, True),
    ("Eastern white pine", 380, False),
    ("Basswood", 410, True),
    ("Douglas fir", 620, False),
    ("Black cherry", 950, True),
    ("Black walnut", 1010, True),
    ("Red oak", 1220, True),
    ("Hard maple", 1450, True),
]


def janka() -> str:
    w, h = 860, 510
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(430, 44, "Janka hardness: the force to press an 11.28 mm steel ball halfway into the wood", "middle", 16, weight="bold"))
    x0, y0, bw_max, row = 230, 80, 520, 40
    top = 1500
    for g in range(0, top + 1, 250):
        gx = x0 + bw_max * g / top
        p.append(f'<line x1="{gx:.1f}" y1="{y0 - 6}" x2="{gx:.1f}" y2="{y0 + row * len(SPECIES)}" stroke="{MUTED}" stroke-width="0.6" stroke-dasharray="3 4"/>')
        p.append(label(gx, y0 + row * len(SPECIES) + 20, f"{g:,}", "middle", 12, MUTED))
    p.append(label(x0 + bw_max / 2, y0 + row * len(SPECIES) + 42, "pounds-force (lbf)", "middle", 13, MUTED))
    for i, (name, lbf, hard) in enumerate(SPECIES):
        y = y0 + i * row
        colour = WOOD if hard else GREEN
        bw = bw_max * lbf / top
        p.append(f'<rect x="{x0}" y="{y + 6}" width="{bw:.1f}" height="{row - 14}" fill="{shade(colour, 0.0)}" stroke="{shade(colour, -0.35)}"/>')
        p.append(label(x0 - 12, y + row / 2 + 4, name, "end", 14, INK, "bold"))
        p.append(label(x0 + bw + 8, y + row / 2 + 4, f"{lbf:,}", "start", 13, INK))
    ly = h - 32
    p.append(f'<rect x="230" y="{ly - 12}" width="16" height="14" fill="{shade(WOOD, 0.0)}" stroke="{shade(WOOD, -0.35)}"/>')
    p.append(label(254, ly, "hardwood (a flowering tree)", "start", 13, INK))
    p.append(f'<rect x="490" y="{ly - 12}" width="16" height="14" fill="{shade(GREEN, 0.0)}" stroke="{shade(GREEN, -0.35)}"/>')
    p.append(label(514, ly, "softwood (a conifer)", "start", 13, INK))
    return svg(w, h, "\n".join(p), "A bar chart of Janka hardness in pounds-force, from The Wood Database: balsa 67, eastern "
               "white pine 380, basswood 410, Douglas fir 620, black cherry 950, black walnut 1,010, red oak 1,220 and hard "
               "maple 1,450. Balsa and basswood are hardwoods yet softer than both softwoods shown; Douglas fir, a softwood, is "
               "harder than either.")


# --- 3. sheet goods in cross-section ------------------------------------------------------------
def sheets() -> str:
    w, h = 900, 400
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Three boards cut across: what the bit meets inside each", "middle", 17, weight="bold"))
    cw, ch, top = 240, 150, 100
    xs = [50, 330, 610]
    # solid wood: the end grain, growth rings as arcs
    x = xs[0]
    p.append(f'<clipPath id="solid"><rect x="{x}" y="{top}" width="{cw}" height="{ch}"/></clipPath>')
    p.append(f'<rect x="{x}" y="{top}" width="{cw}" height="{ch}" fill="{shade(WOOD, 0.4)}"/>')
    rings = "".join(f'<circle cx="{x + cw / 2}" cy="{top + ch + 220}" r="{230 + k * 16}" fill="none" stroke="{shade(WOOD, -0.3)}" stroke-width="{2.2 if k % 2 else 1}"/>' for k in range(16))
    p.append(f'<g clip-path="url(#solid)">{rings}</g>')
    p.append(f'<rect x="{x}" y="{top}" width="{cw}" height="{ch}" fill="none" stroke="{shade(WOOD, -0.4)}" stroke-width="1.5"/>')
    # plywood: seven plies, grain alternating (lines along = long grain, dots = end grain)
    x = xs[1]
    n = 7
    for k in range(n):
        y = top + k * ch / n
        along = k % 2 == 0
        face = k in (0, n - 1)
        fill = shade(WOOD, 0.5 if face else 0.25)
        p.append(f'<rect x="{x}" y="{y:.1f}" width="{cw}" height="{ch / n:.1f}" fill="{fill}" stroke="{shade(WOOD, -0.4)}" stroke-width="1"/>')
        if along:
            p.append(f'<line x1="{x + 4}" y1="{y + ch / n / 2:.1f}" x2="{x + cw - 4}" y2="{y + ch / n / 2:.1f}" stroke="{shade(WOOD, -0.3)}" stroke-width="1"/>')
        else:
            for j in range(18):
                p.append(f'<circle cx="{x + 7 + j * (cw - 14) / 17:.1f}" cy="{y + ch / n / 2:.1f}" r="2" fill="{shade(WOOD, -0.35)}"/>')
    # MDF: uniform fine speckle
    x = xs[2]
    p.append(f'<rect x="{x}" y="{top}" width="{cw}" height="{ch}" fill="#c8a679" stroke="{shade(WOOD, -0.4)}" stroke-width="1.5"/>')
    rnd = random.Random(4)
    dots = "".join(f'<circle cx="{x + 3 + rnd.random() * (cw - 6):.1f}" cy="{top + 3 + rnd.random() * (ch - 6):.1f}" r="0.9" fill="#8a6a42"/>' for _ in range(700))
    p.append(dots)
    names = [("Solid wood", ["Growth rings and grain:", "it cuts differently", "in every direction"]),
             ("Plywood", ["Odd number of veneers,", "each at right angles to the next;", "better veneers on the faces"]),
             ("MDF", ["Wood fibre and resin glue:", "no knots or rings,", "the same all the way through"])]
    for x, (name, notes) in zip(xs, names):
        p.append(label(x + cw / 2, top + ch + 34, name, "middle", 16, INK, "bold"))
        for i, t in enumerate(notes):
            p.append(label(x + cw / 2, top + ch + 58 + i * 19, t, "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "Three boards seen cut across. Solid wood shows growth rings. Plywood shows seven thin "
               "layers, the grain of each at right angles to its neighbours, with the two face layers lighter: higher-grade "
               "veneer. MDF is a uniform speckle of fibre and resin with no rings or knots.")


# --- 4. Freud's starting chip loads, by material -----------------------------------------------------
CHIP = [  # material, low, high (inch per tooth), Freud solid carbide 1/4-inch
    ("MDF / particle board", 0.013, 0.017),
    ("Softwood", 0.010, 0.012),
    ("Hardwood", 0.008, 0.011),
    ("Plywood", 0.006, 0.009),
]


def chipload() -> str:
    w, h = 860, 380
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(430, 44, "One 1/4-inch solid carbide bit, four materials: Freud's starting chip loads", "middle", 16, weight="bold"))
    x0, y0, span, row = 250, 84, 500, 50
    lo_ax, hi_ax = 0.004, 0.018
    sx = lambda v: x0 + span * (v - lo_ax) / (hi_ax - lo_ax)  # noqa: E731
    for g in [0.004, 0.006, 0.008, 0.010, 0.012, 0.014, 0.016, 0.018]:
        p.append(f'<line x1="{sx(g):.1f}" y1="{y0 - 6}" x2="{sx(g):.1f}" y2="{y0 + row * len(CHIP)}" stroke="{MUTED}" stroke-width="0.6" stroke-dasharray="3 4"/>')
        p.append(label(sx(g), y0 + row * len(CHIP) + 20, f"{g:.3f}", "middle", 12, MUTED))
    p.append(label(x0 + span / 2, y0 + row * len(CHIP) + 42, "inch per tooth (chip load)", "middle", 13, MUTED))
    colours = [AMBER, GREEN, WOOD, CNC]
    for i, ((name, lo, hi), c) in enumerate(zip(CHIP, colours)):
        y = y0 + i * row
        p.append(f'<rect x="{sx(lo):.1f}" y="{y + 10}" width="{sx(hi) - sx(lo):.1f}" height="{row - 22}" rx="3" fill="{shade(c, 0.1)}" stroke="{shade(c, -0.35)}"/>')
        p.append(label(x0 - 12, y + row / 2 + 4, name, "end", 14, INK, "bold"))
        p.append(label(sx(hi) + 8, y + row / 2 + 4, f"{lo:.3f} to {hi:.3f}", "start", 13, INK))
    return svg(w, h, "\n".join(p), "Freud's recommended starting chip loads for a quarter-inch solid carbide bit, cutting as "
               "deep as its diameter: MDF and particle board 0.013 to 0.017 inch per tooth, softwood 0.010 to 0.012, "
               "hardwood 0.008 to 0.011, and plywood the lowest, 0.006 to 0.009.")


if __name__ == "__main__":
    render("wood_and_grain", {"grain.svg": grain, "janka.svg": janka, "sheets.svg": sheets, "chipload.svg": chipload})
