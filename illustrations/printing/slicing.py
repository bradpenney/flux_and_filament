"""Figures for printing/slicing.md.

    python3 illustrations/printing/slicing.py

Settings are Bambu Studio's "0.20mm Standard @BBL A1M" process profile (commit 9d78c04; sources/printing.md):
layer 0.2 mm; outer wall 0.42 mm, inner wall and sparse infill 0.45 mm wide; 2 wall loops; 5 top and
3 bottom solid layers; 15 % grid sparse infill; supports off, threshold 30 degrees of slope.

The cube's plastic is an estimate from those settings, computed here, not read from a slicer: each
wall loop's centreline length times the slicer's line cross-section ((w - h) h + pi (h/2)^2), solid
layers as the inside square times the layer height, sparse infill as 15 % of the remaining volume.
It ignores line overlap and the exact infill path, so the article calls it "about".
Grid infill at density d with line width w lays lines 2 w / d apart (two directions, each at w / d share).
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PLA, arrow, label, render  # noqa: E402
from style3d import AMBER, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

H = 0.2
W_OUT, W_IN, W_FILL = 0.42, 0.45, 0.45
WALLS, TOP, BOTTOM, DENSITY = 2, 5, 3, 0.15
CUBE = 20.0


def area(w: float, h: float = H) -> float:
    return (w - h) * h + math.pi * (h / 2) ** 2


def cube_budget() -> dict:
    n = round(CUBE / H)
    inset_out, inset_in = W_OUT / 2, W_OUT + W_IN / 2
    walls = n * (4 * (CUBE - 2 * inset_out) * area(W_OUT) + 4 * (CUBE - 2 * inset_in) * area(W_IN))
    side = CUBE - 2 * (W_OUT + W_IN)
    shells = side * side * H * (TOP + BOTTOM)
    sparse = side * side * (n - TOP - BOTTOM) * H * DENSITY
    return {"walls": walls, "top and bottom": shells, "infill": sparse, "air": CUBE ** 3 - walls - shells - sparse}


BUDGET = cube_budget()
PLASTIC = sum(v for k, v in BUDGET.items() if k != "air")


# --- 1. cutting a model into layers ----------------------------------------------------
def layers() -> str:
    """A cone sliced: each layer is the outline where a horizontal plane cuts it."""
    w, h = 800, 420
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(400, 44, "The slicer cuts the model at every layer height and keeps the outlines", "middle", 17, weight="bold"))
    cx, base, top, r0 = 200, 350, 110, 120
    p.append(f'<polygon points="{cx - r0},{base} {cx},{top} {cx + r0},{base}" fill="{shade(PLA, 0.55)}" stroke="{shade(PLA, -0.2)}" stroke-width="1.5"/>')
    p.append(f'<ellipse cx="{cx}" cy="{base}" rx="{r0}" ry="{r0 * 0.22:.1f}" fill="{shade(PLA, 0.35)}" stroke="{shade(PLA, -0.2)}"/>')
    picks = [(0.15, "low"), (0.5, "middle"), (0.82, "high")]
    for k, (f, _) in enumerate(picks):
        y = base - f * (base - top)
        r = r0 * (1 - f)
        p.append(f'<ellipse cx="{cx}" cy="{y:.1f}" rx="{r:.1f}" ry="{r * 0.22:.1f}" fill="none" stroke="{AMBER}" stroke-width="2.4"/>')
        ox, oy = 470 + k * 115, 230
        p.append(f'<circle cx="{ox}" cy="{oy}" r="{r * 0.42:.1f}" fill="none" stroke="{AMBER}" stroke-width="2.4"/>')
        p.append(f'<line x1="{cx + r + 8:.1f}" y1="{y:.1f}" x2="{ox - r * 0.42 - 8:.1f}" y2="{oy:.1f}" stroke="{MUTED}" stroke-dasharray="3 4"/>')
        p.append(label(ox, 320, f"layer {round(f * 100)}", "middle", 14))
    p.append(label(cx, base + 46, "the model: a cone, 20 mm tall", "middle", 14, MUTED))
    p.append(label(585, 352, "each outline, seen from above", "middle", 14, MUTED))
    return svg(w, h, "\n".join(p), "A cone cut by horizontal planes: at each layer height the slicer keeps the outline "
               "where the plane cuts the model, so the circles shrink from the bottom layers to the top.")


# --- 2. a cube in cross-section, to scale ---------------------------------------------
def cutaway() -> str:
    w, h = 800, 470
    k = 15.0  # px per mm: the 20 mm cube is 300 px
    x0, y0 = 70, 410
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(400, 44, "A 20 mm cube cut through the middle, at Bambu Studio's default settings, to scale", "middle", 17, weight="bold"))
    n = round(CUBE / H)
    wall = W_OUT + W_IN
    for layer in range(n):
        y = y0 - (layer + 1) * H * k
        solid = layer < BOTTOM or layer >= n - TOP
        if solid:
            p.append(f'<rect x="{x0:.1f}" y="{y:.2f}" width="{CUBE * k:.1f}" height="{H * k:.2f}" fill="{PLA}"/>')
            continue
        p.append(f'<rect x="{x0:.1f}" y="{y:.2f}" width="{wall * k:.2f}" height="{H * k:.2f}" fill="{PLA}"/>')
        p.append(f'<rect x="{x0 + (CUBE - wall) * k:.2f}" y="{y:.2f}" width="{wall * k:.2f}" height="{H * k:.2f}" fill="{PLA}"/>')
    # sparse grid lines cross the cut plane as short dashes every 2 w / d / sqrt(2) along it (lines at 45 degrees)
    spacing = 2 * W_FILL / DENSITY / math.sqrt(2)
    xs = []
    x = wall + spacing / 2
    while x < CUBE - wall:
        xs.append(x)
        x += spacing
    for xm in xs:
        for layer in range(BOTTOM, n - TOP):
            y = y0 - (layer + 1) * H * k
            p.append(f'<rect x="{x0 + (xm - W_FILL / 2) * k:.2f}" y="{y:.2f}" width="{W_FILL * math.sqrt(2) * k:.2f}" height="{H * k:.2f}" fill="{shade(PLA, 0.25)}"/>')
    p.append(f'<rect x="{x0}" y="{y0 - CUBE * k}" width="{CUBE * k}" height="{CUBE * k}" fill="none" stroke="#a0aec0" stroke-dasharray="4 4"/>')
    lx = x0 + CUBE * k + 40
    def note(y, title, sub):
        return [label(lx, y, title, size=15, weight="bold"), label(lx, y + 20, sub, size=13, fill=MUTED)]
    p.append(arrow(lx - 6, y0 - CUBE * k + 4, x0 + CUBE * k - 4, y0 - CUBE * k + 4))
    p += note(y0 - CUBE * k + 10, f"Top: {TOP} solid layers", f"{TOP * H:.1f} mm, so the surface closes over the infill")
    p.append(arrow(lx - 6, y0 - 170, x0 + CUBE * k - wall * k / 2, y0 - 170))
    p += note(y0 - 164, f"Walls: {WALLS} loops, {wall:.2f} mm", "an outer and an inner line, every layer")
    p.append(arrow(lx - 6, y0 - 95, x0 + (xs[-1] + 0.3) * k, y0 - 95))
    p += note(y0 - 89, f"Infill: {DENSITY:.0%} grid", f"lines {2 * W_FILL / DENSITY:.0f} mm apart, crossing at right angles")
    p.append(arrow(lx - 6, y0 - 6, x0 + CUBE * k - 4, y0 - 6))
    p += note(y0 - 2, f"Bottom: {BOTTOM} solid layers", f"{BOTTOM * H:.1f} mm on the plate")
    return svg(w, h, "\n".join(p), f"A 20 mm cube cut through its middle, drawn to scale at Bambu Studio's default settings: "
               f"{TOP} solid layers on top and {BOTTOM} on the bottom, walls {wall:.2f} mm thick made of {WALLS} loops, and "
               f"a 15 percent grid of infill lines about {2 * W_FILL / DENSITY:.0f} mm apart in between; most of the inside is air.")


# --- 3. where the plastic goes ----------------------------------------------------------
def budget() -> str:
    w, h = 800, 320
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(400, 44, "Where a 20 mm cube's volume goes, at the default settings (estimate)", "middle", 17, weight="bold"))
    x, y, bw = 60, 90, 680
    cols = {"walls": PLA, "top and bottom": shade(PLA, -0.25), "infill": shade(PLA, 0.3), "air": "#cbd5e0"}
    total = CUBE ** 3
    for i, key in enumerate(("walls", "top and bottom", "infill", "air")):
        f = BUDGET[key] / total
        p.append(f'<rect x="{x:.1f}" y="{y}" width="{bw * f:.1f}" height="54" fill="{cols[key]}"/>')
        p.append(f'<rect x="{x:.1f}" y="{y}" width="{bw * f:.1f}" height="54" fill="url(#gloss)" opacity="0.5"/>')
        dy = 40 * (i % 2) if key != "air" else 0   # narrow neighbours take turns, so names don't collide
        if dy:
            p.append(f'<line x1="{x + bw * f / 2:.1f}" y1="{y + 58}" x2="{x + bw * f / 2:.1f}" y2="{y + 66 + dy}" stroke="{MUTED}"/>')
        p.append(label(x + bw * f / 2, y + 84 + dy, f"{key} {f:.0%}", "middle", 14, weight="bold"))
        x += bw * f
    grams = PLASTIC / 1000 * 1.24
    p.append(label(400, 280, f"Plastic: {PLASTIC / 1000:.1f} cm³, about {grams:.1f} g of PLA. The two wall loops alone are "
                   f"{BUDGET['walls'] / PLASTIC:.0%} of it.", "middle", 14))
    return svg(w, h, "\n".join(p), "The volume of a 20 mm cube at the default settings: walls " + ", ".join(
        f"{k} {v / total:.0%}" for k, v in BUDGET.items()) + f". About {grams:.1f} grams of PLA in all.")


# --- 4. the support threshold: slope from horizontal -----------------------------------
def threshold() -> str:
    w, h = 800, 400
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(400, 44, "Two ways to measure one overhang", "middle", 17, weight="bold"))
    ox, oy, L = 300, 320, 230
    a_slope = 30
    ex, ey = ox + L * math.cos(math.radians(a_slope)), oy - L * math.sin(math.radians(a_slope))
    p.append(f'<line x1="{ox - 40}" y1="{oy}" x2="{ox + L + 40}" y2="{oy}" stroke="#a0aec0" stroke-width="2" stroke-dasharray="5 4"/>')
    p.append(f'<line x1="{ox}" y1="{oy + 10}" x2="{ox}" y2="{oy - L - 20}" stroke="#a0aec0" stroke-width="2" stroke-dasharray="5 4"/>')
    p.append(f'<line x1="{ox}" y1="{oy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{PLA}" stroke-width="10" stroke-linecap="round"/>')
    # the slope angle, from horizontal
    r = 90
    p.append(f'<path d="M {ox + r},{oy} A {r},{r} 0 0 0 {ox + r * math.cos(math.radians(30)):.1f},{oy - r * math.sin(math.radians(30)):.1f}" fill="none" stroke="{AMBER}" stroke-width="2.5"/>')
    p.append(label(ox + r + 12, oy - 18, "30° of slope", size=14, fill=AMBER, weight="bold"))
    r2 = 130
    p.append(f'<path d="M {ox},{oy - r2} A {r2},{r2} 0 0 1 {ox + r2 * math.cos(math.radians(30)):.1f},{oy - r2 * math.sin(math.radians(30)):.1f}" fill="none" stroke="{RED}" stroke-width="2.5"/>')
    p.append(label(ox + 40, oy - r2 - 14, "60° from vertical", size=14, fill=RED, weight="bold"))
    p.append(label(60, 110, "Bambu Studio's threshold:", size=15, weight="bold"))
    p.append(label(60, 130, "support below 30° of slope", size=13, fill=MUTED))
    p.append(label(60, 170, "The same surface, measured", size=15, weight="bold"))
    p.append(label(60, 190, "from vertical, as in article 1:", size=13, fill=MUTED))
    p.append(label(60, 210, "60°, past PLA's 55° limit", size=13, fill=MUTED))
    p.append(label(ox + L / 2 + 30, oy + 40, "the underside of an overhang", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "An overhanging surface at 30 degrees of slope above horizontal, which is the same surface "
               "measured as 60 degrees from vertical. Bambu Studio adds support below 30 degrees of slope; PLA Basic's datasheet "
               "gives 55 degrees from vertical as its limit.")


if __name__ == "__main__":
    render("slicing", {"layers.svg": layers, "cutaway.svg": cutaway, "budget.svg": budget, "threshold.svg": threshold})
    for k, v in BUDGET.items():
        print(f"{k}: {v:.0f} mm3 ({v / CUBE ** 3:.1%})")
    print(f"plastic {PLASTIC:.0f} mm3 = {PLASTIC / 1000 * 1.24:.2f} g PLA; walls {BUDGET['walls'] / PLASTIC:.1%} of plastic")
