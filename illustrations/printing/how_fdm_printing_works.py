"""Figures for printing/how_fdm_printing_works.md.

    python3 illustrations/printing/how_fdm_printing_works.py

Writes public/images/printing/how_fdm_printing_works/*.svg, drawn in the estate's
3D house style (style3d.py), relit for the maker paper (relight.py), then for this
site's Dusk page (tools/relight.py).

Numbers, all computed here, never drawn by eye (sources/printing.md has the URLs):
- line cross-section: the slicer flow model (Slic3r/PrusaSlicer/Orca/Bambu Studio)
  treats an extruded line as a rectangle with semicircular ends:
  area = (w - h) * h + pi * (h / 2) ** 2, for line width w and layer height h.
  Bambu Studio's defaults for a 0.4 mm nozzle: w = 0.42 mm, h = 0.2 mm.
- filament: 1.75 mm diameter (every Bambu datasheet).
- tensile strength, X-Y and Z: Bambu technical data sheets, PLA Basic V3.0,
  PETG HF V1.0, TPU 95A HF V1.0 (ISO 527).
- overhangs: a line in an outward-leaning wall at angle a from vertical sits
  h * tan(a) further out than the one under it. PLA Basic's sheet gives 55 deg as
  its max overhang angle.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE.parent))
from style3d import (AMBER, GREEN, MUTED, RED, SLATE, SLATE_DARK, TEXT, box3d, common_defs, cyl_gradient,  # noqa: E402
                     panel, shade, svg, text)
from relight import relight as paper  # noqa: E402  (illustrations/relight.py: the maker paper pass)

import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location("dusk", ROOT / "tools" / "relight.py")
_dusk = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_dusk)

OUT = ROOT / "public" / "images" / "printing" / "how_fdm_printing_works"

FILAMENT = 1.75          # mm
W, H = 0.42, 0.20        # line width and layer height, mm (Bambu Studio, 0.4 mm nozzle)
PLA_GREEN = "#38a169"    # the filament colour in every figure: one plastic, followed through


def line_area(w: float, h: float) -> float:
    """The slicer's cross-section of an extruded line, mm^2."""
    return (w - h) * h + math.pi * (h / 2) ** 2


FIL_AREA = math.pi * (FILAMENT / 2) ** 2
LINE_AREA = line_area(W, H)
STRETCH = FIL_AREA / LINE_AREA   # mm of line per mm of filament

STRENGTH = [  # (material, X-Y MPa, Z MPa): Bambu datasheets, ISO 527
    ("PLA Basic", 35, 31),
    ("PETG HF", 34, 23),
    ("TPU 95A HF", 27.3, 22.3),
]


def arrow(x1, y1, x2, y2, colour=AMBER, width=2.4):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{colour}" '
            f'stroke-width="{width}" marker-end="url(#arrow)"/>')


def label(x, y, s, anchor="start", size=15, fill=TEXT, weight="normal"):
    return text(x, y, s, size, fill, anchor, weight)


# --- 1. the machine: one strand of plastic from spool to part --------------------
def machine() -> str:
    w, h = 800, 520
    p = [common_defs(cyl_gradient("heater", "#c05621") + cyl_gradient("nozzle", "#d69e2e", vertical=True)
                     + cyl_gradient("spool", "#4a5568", vertical=True)), panel(10, 10, w - 20, h - 20)]
    # spool, on its holder at the left
    sx, sy = 120, 150
    p.append(f'<circle cx="{sx}" cy="{sy}" r="78" fill="url(#spool)"/>')
    p.append(f'<circle cx="{sx}" cy="{sy}" r="58" fill="{PLA_GREEN}"/>')
    for r in (50, 42, 34):
        p.append(f'<circle cx="{sx}" cy="{sy}" r="{r}" fill="none" stroke="{shade(PLA_GREEN, -0.3)}" stroke-width="1.4"/>')
    p.append(f'<circle cx="{sx}" cy="{sy}" r="22" fill="{SLATE_DARK}" stroke="#4a5568"/>')
    p.append(label(sx, sy + 112, "1  Spool", "middle", 16, weight="bold"))
    p.append(label(sx, sy + 132, "1.75 mm filament", "middle", 14, MUTED))
    # the tube: filament runs to the toolhead
    tx, ty = 440, 96
    p.append(f'<path d="M {sx + 40},{sy - 50} C {sx + 140},{sy - 140} {tx - 80},{ty - 60} {tx},{ty}" fill="none" '
             f'stroke="#cbd5e0" stroke-opacity="0.55" stroke-width="12" stroke-linecap="round"/>')
    p.append(f'<path d="M {sx + 40},{sy - 50} C {sx + 140},{sy - 140} {tx - 80},{ty - 60} {tx},{ty}" fill="none" '
             f'stroke="{PLA_GREEN}" stroke-width="4"/>')
    # extruder: two gears pinching the filament
    fx = tx
    p.append(f'<line x1="{fx}" y1="{ty}" x2="{fx}" y2="300" stroke="{PLA_GREEN}" stroke-width="6"/>')
    for gx, turn in ((fx - 24, "M"), (fx + 24, "M")):
        p.append(f'<circle cx="{gx}" cy="150" r="19" fill="url(#silverball)" stroke="#4a5568"/>')
        for k in range(10):
            a = k * math.pi / 5
            p.append(f'<line x1="{gx + 17 * math.cos(a):.1f}" y1="{150 + 17 * math.sin(a):.1f}" '
                     f'x2="{gx + 23 * math.cos(a):.1f}" y2="{150 + 23 * math.sin(a):.1f}" stroke="#a0aec0" stroke-width="3"/>')
    p.append(arrow(fx + 62, 128, fx + 62, 176))
    p.append(label(fx + 82, 146, "2  Extruder", size=16, weight="bold"))
    p.append(label(fx + 82, 166, "gears push the filament down,", size=14, fill=MUTED))
    p.append(label(fx + 82, 184, "metering exactly how much", size=14, fill=MUTED))
    # hotend: heat break, heater block, nozzle
    p.append(f'<rect x="{fx - 9}" y="196" width="18" height="34" fill="#a0aec0"/>')
    p += box3d(fx - 46, 292, 92, 26, 60, "#c05621")
    p.append(f'<circle cx="{fx}" cy="262" r="40" fill="url(#glow)"/>')
    p.append(f'<polygon points="{fx - 22},292 {fx + 22},292 {fx + 6},322 {fx - 6},322" fill="url(#nozzle)"/>')
    p.append(label(fx + 82, 252, "3  Hotend", size=16, weight="bold"))
    p.append(label(fx + 82, 272, "melts it at 190 to 230 °C (PLA)", size=14, fill=MUTED))
    p.append(label(fx + 82, 290, "and squeezes it through", size=14, fill=MUTED))
    p.append(label(fx + 82, 308, "a 0.4 mm nozzle", size=14, fill=MUTED))
    # build plate and the part on it
    p += box3d(200, 470, 400, 60, 16, "#4a5568")
    for k in range(7):
        y = 452 - k * 14
        p += box3d(330, y, 160 - k * 6, 40, 12, shade(PLA_GREEN, -0.05 * (k % 2)), shadow=k == 0)
    p.append(f'<path d="M {fx},322 Q {fx},354 {fx - 34},360" fill="none" stroke="{PLA_GREEN}" stroke-width="7" stroke-linecap="round"/>')
    p.append(label(560, 372, "4  Build plate", size=16, weight="bold"))
    p.append(label(560, 392, "the part grows on it,", size=14, fill=MUTED))
    p.append(label(560, 410, "one layer at a time", size=14, fill=MUTED))
    return svg(w, h, "\n".join(p), "One strand of filament from spool to part: the spool feeds 1.75 mm filament "
               "to the extruder's gears, which push it into the hotend; the hotend melts it and the 0.4 mm nozzle "
               "lays it down as a line on the part growing on the build plate.")


# --- 2. one millimetre of filament is a long line ------------------------------
def filament_to_line() -> str:
    w, h = 800, 400
    k = 70  # px per mm, for the two cross-sections
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(400, 46, "The same plastic, two shapes, drawn to one scale", "middle", 17, weight="bold"))
    cx, cy = 190, 170
    r = FILAMENT / 2 * k
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="{PLA_GREEN}" stroke="{shade(PLA_GREEN, -0.4)}" stroke-width="1.5"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="url(#gloss)" opacity="0.5"/>')
    p.append(label(cx, cy + r + 30, "Filament, 1.75 mm across", "middle", 15))
    p.append(label(cx, cy + r + 50, f"{FIL_AREA:.2f} mm² of plastic", "middle", 14, MUTED))
    # the line: a rectangle with round ends, w x h
    lw, lh = W * k, H * k
    lx, ly = 560, cy
    p.append(f'<rect x="{lx - lw / 2:.1f}" y="{ly - lh / 2:.1f}" width="{lw:.1f}" height="{lh:.1f}" rx="{lh / 2:.1f}" '
             f'fill="{PLA_GREEN}" stroke="{shade(PLA_GREEN, -0.4)}" stroke-width="1.2"/>')
    p.append(label(lx, cy + r + 30, f"One printed line, {W:.2f} × {H:.1f} mm", "middle", 15))
    p.append(label(lx, cy + r + 50, f"{LINE_AREA:.3f} mm² of plastic", "middle", 14, MUTED))
    p.append(arrow(cx + r + 26, cy, lx - lw / 2 - 26, cy))
    p.append(label((cx + r + lx - lw / 2) / 2, cy - 14, "hotend and nozzle", "middle", 14, MUTED))
    # lengths, at another scale: 1 mm of filament -> STRETCH mm of line
    s = 19  # px per mm
    y = 330
    p.append(f'<rect x="60" y="{y - 9}" width="{1 * s}" height="18" rx="4" fill="{PLA_GREEN}"/>')
    p.append(label(60 + s + 12, y + 5, "1 mm of filament", size=14))
    y2 = y + 34
    p.append(f'<rect x="60" y="{y2 - 4}" width="{STRETCH * s:.1f}" height="8" rx="4" fill="{PLA_GREEN}"/>')
    p.append(label(60 + STRETCH * s + 12, y2 + 5, f"{STRETCH:.0f} mm of line", size=14))
    return svg(w, h, "\n".join(p), f"Drawn to one scale, the 1.75 mm filament holds {FIL_AREA:.2f} square millimetres of "
               f"plastic in its cross-section and a 0.42 by 0.2 mm printed line holds {LINE_AREA:.3f}, so one millimetre "
               f"of filament becomes about {STRETCH:.0f} millimetres of line.")


# --- 3. the layers ------------------------------------------------------------
def layers() -> str:
    w, h = 800, 460
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    base_y, x0 = 400, 150
    n = 9
    for k in range(n):
        y = base_y - k * 22
        col = PLA_GREEN if k % 2 == 0 else shade(PLA_GREEN, 0.18)
        p += box3d(x0, y, 300, 170, 18, col, shadow=k == 0)
    # the top layer, seen from above: walls round the edge, infill lines inside
    top = base_y - (n - 1) * 22 - 18
    dx, dy = 170 * 0.7, -170 * 0.45
    def at(u, v):  # u along the front edge (0..300), v into the depth (0..1)
        return x0 + u + dx * v, top + dy * v
    for inset in (0.0, 0.05):
        a, b, c, d = at(300 * inset, inset), at(300 * (1 - inset), inset), at(300 * (1 - inset), 1 - inset), at(300 * inset, 1 - inset)
        p.append(f'<polygon points="{a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f} {c[0]:.1f},{c[1]:.1f} {d[0]:.1f},{d[1]:.1f}" '
                 f'fill="none" stroke="{shade(PLA_GREEN, -0.45)}" stroke-width="2"/>')
    for t in range(11):
        u = 60 + 180 * t / 10   # each line runs corner to corner of the inside, clear of the walls
        a, b = at(u - 40, 0.12), at(u + 40, 0.88)
        p.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{shade(PLA_GREEN, -0.35)}" stroke-width="1.4"/>')
    # the layer-height bracket on the front edge
    bx = x0 - 22
    y_a, y_b = base_y - 4 * 22, base_y - 5 * 22
    p.append(f'<line x1="{bx}" y1="{y_a}" x2="{bx}" y2="{y_b}" stroke="{AMBER}" stroke-width="2.4"/>')
    for yy in (y_a, y_b):
        p.append(f'<line x1="{bx - 7}" y1="{yy}" x2="{bx + 7}" y2="{yy}" stroke="{AMBER}" stroke-width="2.4"/>')
    p.append(label(bx - 14, (y_a + y_b) / 2 - 4, "one layer:", "end", 14))
    p.append(label(bx - 14, (y_a + y_b) / 2 + 14, f"{H:.1f} mm", "end", 14, weight="bold"))
    p.append(label(630, 110, "Each layer:", size=16, weight="bold"))
    p.append(label(630, 132, "walls round the edge,", size=14, fill=MUTED))
    p.append(label(630, 150, "then infill inside", size=14, fill=MUTED))
    p.append(label(630, 250, "Then the bed drops", size=16, weight="bold"))
    p.append(label(630, 272, f"(or the head rises) {H:.1f} mm", size=14, fill=MUTED))
    p.append(label(630, 290, "and the next one starts", size=14, fill=MUTED))
    p.append(label(630, 380, f"20 mm tall = {round(20 / H)} layers", size=14, weight="bold"))
    return svg(w, h, "\n".join(p), "A part as a stack of layers, drawn much thicker than real: each layer is "
               "outlined by walls and filled inside with diagonal infill lines, then the next layer, 0.2 mm higher, "
               "goes on top. A 20 mm tall part is 100 layers.")


# --- 4. weaker across the layers ------------------------------------------------
def strength() -> str:
    w, h = 800, 430
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(400, 46, "Tensile strength of test bars, printed lying flat and standing up", "middle", 17, weight="bold"))
    left, right = 210, 700
    scale = (right - left) / 40  # px per MPa
    for m in range(0, 41, 10):
        x = left + m * scale
        p.append(f'<line x1="{x:.1f}" y1="84" x2="{x:.1f}" y2="350" stroke="#4a5568" stroke-opacity="0.5" stroke-dasharray="3 5"/>')
        p.append(label(x, 372, f"{m}", "middle", 13, MUTED))
    p.append(label((left + right) / 2, 396, "MPa (megapascals): the pull a square millimetre takes before it breaks", "middle", 13, MUTED))
    y = 104
    for name, xy, z in STRENGTH:
        p.append(label(left - 14, y + 30, name, "end", 15, weight="bold"))
        for k, (v, what, col) in enumerate(((xy, "flat (X-Y)", PLA_GREEN), (z, "standing (Z)", AMBER))):
            yy = y + k * 30
            p.append(f'<rect x="{left}" y="{yy}" width="{v * scale:.1f}" height="22" rx="4" fill="{col}"/>')
            p.append(f'<rect x="{left}" y="{yy}" width="{v * scale:.1f}" height="22" rx="4" fill="url(#gloss)" opacity="0.6"/>')
            p.append(label(left + v * scale + 8, yy + 16, f"{v:g} MPa, {what}" + (f": {z / xy:.0%} of flat" if k else ""),
                           size=13, weight="bold" if k else "normal"))
        y += 84
    return svg(w, h, "\n".join(p), "Bambu Lab's datasheets: tensile strength of bars printed flat and standing up. "
               + "; ".join(f"{n}: {xy:g} MPa flat, {z:g} MPa standing, {z / xy:.0%}" for n, xy, z in STRENGTH) + ".")


# --- 5. overhangs ---------------------------------------------------------------
def overhangs() -> str:
    w, h = 800, 380
    k = 50  # px per mm: lines drawn about 21 x 10 px
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(400, 46, "Each line steps out over the one below it", "middle", 17, weight="bold"))
    angles = [0, 30, 45, 55, 70]
    for i, a in enumerate(angles):
        cx = (95, 235, 375, 520, 665)[i]
        step = H * math.tan(math.radians(a))          # mm further out per layer
        air = min(step / W, 1.0)                     # share of the line with nothing under it
        y0 = 240
        for n in range(5):
            x = cx - 30 + n * step * k
            y = y0 - n * H * k
            col = PLA_GREEN if air < 0.69 else (AMBER if air < 1 else RED)
            p.append(f'<rect x="{x:.1f}" y="{y - H * k:.1f}" width="{W * k:.1f}" height="{H * k:.1f}" rx="{H * k / 2:.1f}" '
                     f'fill="{col}" stroke="{shade(col, -0.4)}" stroke-width="1"/>')
        p.append(f'<line x1="{cx - 40}" y1="{y0}" x2="{cx + 60}" y2="{y0}" stroke="#a0aec0" stroke-width="2"/>')
        p.append(label(cx + 8, y0 + 30, f"{a}°", "middle", 16, weight="bold"))
        p.append(label(cx + 8, y0 + 52, f"{air:.0%} on air" if air < 1 else "all on air", "middle", 14, MUTED))
    x55 = 520
    p.append(f'<rect x="{x55 - 56}" y="116" width="128" height="200" rx="10" fill="none" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="6 5"/>')
    p.append(label(x55 + 8, 106, "PLA Basic's limit", "middle", 14, AMBER, "bold"))
    p.append(label(400, 352, f"Angle from vertical; lines {W:.2f} mm wide, {H:.1f} mm tall (drawn {k} times life size)", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "Walls leaning out at 0, 30, 45, 55 and 70 degrees from vertical, drawn as stacks of "
               "printed lines: each line steps out over the one below, so at 45 degrees about half of each line is over air, "
               "at 55 degrees (PLA Basic's stated limit) about two-thirds, and at 70 degrees all of it.")


FIGURES = {"machine.svg": machine, "filament_to_line.svg": filament_to_line, "layers.svg": layers,
           "strength.svg": strength, "overhangs.svg": overhangs}


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in FIGURES.items():
        (OUT / name).write_text(_dusk.relight(paper(fn())))
        print("wrote", (OUT / name).relative_to(ROOT))
    print(f"line {LINE_AREA:.4f} mm2, filament {FIL_AREA:.4f} mm2, stretch {STRETCH:.2f}")
    for a in (30, 45, 55, 70):
        print(f"{a} deg: {H * math.tan(math.radians(a)) / W:.3f} of a line over air")
    return 0


if __name__ == "__main__":
    sys.exit(main())
