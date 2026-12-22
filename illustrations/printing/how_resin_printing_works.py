"""Figures for printing/how_resin_printing_works.md.

    python3 illustrations/printing/how_resin_printing_works.py

Every number is from sources/printing.md:
- the machine: Kudo3D's Bean User Manual v1.4 (original Bean: 2K LCD, 47 µm, 10-20 mm/hr) and its Bean page
  (Bean HR: 4K mono LCD, 31 µm, about 10 mm/hr at 30 µm layers, 3-5 s exposure); both a 60 W 405 nm LED and
  Kudo3D's PSP container, "bottom-up". The drawing is a schematic, not to scale.
- pixels: a 1 mm square at the Bean's two pixel sizes against the A1 mini's 0.42 x 0.2 mm line (Slicing).
- the layer cycle: 10 mm/hr at 30 µm = 333 layers an hour = 10.8 s a layer, of which 3-5 s is light.
- after the print: the manual's steps 23-29 (two IPA baths of 2 min, cure 30 min under a UV lamp, or an hour of
  sun turned every 15 min).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PLA, arrow, label, render  # noqa: E402
from style3d import AMBER, MUTED, RED, SLATE_DARK, common_defs, panel, shade, svg  # noqa: E402

RESIN = "#7f5ab6"          # an uncured resin's purple-grey, for the vat
CURED = "#5a3d8a"
LIGHT = "#6b7cff"          # 405 nm reads violet-blue
PIX_OLD, PIX_HR = 0.047, 0.031   # mm
LAYER_S = 3600 / (10 / 0.030)    # seconds a layer at 10 mm/hr, 30 µm layers


# --- 1. the machine, cut through the middle ---------------------------------------------
def machine() -> str:
    w, h = 800, 520
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(400, 44, "A resin printer builds the part upside down, one flash of light at a time", "middle", 17, weight="bold"))
    cx = 300
    # light source and LCD
    p.append(f'<rect x="{cx - 120}" y="430" width="240" height="26" rx="4" fill="#4a5568"/>')
    for k in range(-3, 4):
        x = cx + k * 30
        p.append(f'<line x1="{x}" y1="428" x2="{x + k * 4}" y2="372" stroke="{LIGHT}" stroke-width="3" stroke-opacity="{0.25 if abs(k) > 1 else 0.85}"/>')
    p.append(f'<rect x="{cx - 130}" y="362" width="260" height="10" fill="#1a202c"/>')
    p.append(f'<rect x="{cx - 36}" y="362" width="72" height="10" fill="{LIGHT}"/>')   # the lit pixels: the layer's shape
    # vat: film floor, resin, walls
    p.append(f'<rect x="{cx - 150}" y="250" width="12" height="108" fill="#718096"/><rect x="{cx + 138}" y="250" width="12" height="108" fill="#718096"/>')
    p.append(f'<rect x="{cx - 138}" y="292" width="276" height="62" fill="{RESIN}" fill-opacity="0.55"/>')
    p.append(f'<rect x="{cx - 138}" y="354" width="276" height="4" fill="#e2e8f0"/>')            # the film
    # platform and the part hanging from it
    p.append(f'<rect x="{cx - 8}" y="90" width="16" height="120" fill="#a0aec0"/>')
    p.append(f'<rect x="{cx - 90}" y="210" width="180" height="16" rx="3" fill="#a0aec0"/>')
    p.append(f'<polygon points="{cx - 46},226 {cx + 46},226 {cx + 36},352 {cx - 36},352" fill="{CURED}"/>')
    p.append(f'<rect x="{cx - 36}" y="346" width="72" height="6" fill="{AMBER}"/>')               # the layer being cured
    p.append(f'<line x1="{cx + 70}" y1="140" x2="{cx + 70}" y2="100" stroke="{SLATE_DARK}" stroke-width="2"/>')
    p.append(arrow(cx + 70, 160, cx + 70, 104))
    p.append(label(cx + 80, 150, "lifts one layer", size=13))
    lx = 520
    notes = [(116, 116, "build platform", "climbs one layer each cycle"),
             (232, 228, "the part", "hangs from the platform, upside down"),
             (296, 300, "liquid resin in the vat", "hardens wherever light reaches it"),
             (350, 356, "a clear film", "the vat's floor; each layer peels off it"),
             (404, 367, "LCD screen", "lit pixels let light through: one layer's shape"),
             (458, 443, "405 nm LED, 60 W", "violet light, below visible blue")]
    for y, at, a, b in notes:   # at: the height of the part the note names
        p.append(f'<polyline points="{lx - 8},{y - 5} {lx - 30},{at} {cx + 150 if at > 240 else cx + 95},{at}" fill="none" stroke="{MUTED}" stroke-dasharray="3 3"/>')
        p.append(label(lx, y, a, size=14, weight="bold"))
        p.append(label(lx, y + 18, b, size=12, fill=MUTED))
    p.append(label(400, 500, "Schematic of the Kudo3D Bean, after its manual. Not to scale.", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "A resin printer in cross-section. At the bottom a 405 nanometre LED shines up through an LCD "
               "screen whose lit pixels form one layer's shape. Above it, a vat of liquid resin with a clear film for a floor. "
               "The part hangs upside down from a build platform above, and the newest layer hardens against the film where the "
               "light passes; then the platform lifts by one layer.")


# --- 2. the grain: one square millimetre ------------------------------------------------
def pixels() -> str:
    w, h = 800, 450
    k = 240  # px per mm
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(400, 44, "One square millimetre, seen from above: the finest step each machine can make", "middle", 17, weight="bold"))
    cases = [("A1 mini line", 0.42, PLA, "0.42 mm lines: 2.4 across"),
             ("Bean", PIX_OLD, CURED, f"{PIX_OLD * 1000:.0f} µm pixels: {1 / PIX_OLD:.0f} across"),
             ("Bean HR", PIX_HR, CURED, f"{PIX_HR * 1000:.0f} µm pixels: {1 / PIX_HR:.0f} across")]
    for i, (name, step, col, note) in enumerate(cases):
        ox, oy = 50 + i * 250, 90
        p.append(f'<rect x="{ox}" y="{oy}" width="{k}" height="{k}" fill="#ffffff" stroke="{SLATE_DARK}" stroke-width="1.5"/>')
        if i == 0:
            n = 0
            while n * step < 1:
                x = ox + n * step * k
                p.append(f'<rect x="{x:.1f}" y="{oy}" width="{min(step, 1 - n * step) * k - 2:.1f}" height="{k}" rx="8" fill="{col}" fill-opacity="0.85"/>')
                n += 1
        else:
            n = int(1 / step)
            for a in range(n + 1):
                x = ox + a * step * k
                p.append(f'<line x1="{x:.1f}" y1="{oy}" x2="{x:.1f}" y2="{oy + k}" stroke="{col}" stroke-width="0.7" stroke-opacity="0.6"/>')
                p.append(f'<line x1="{ox}" y1="{oy + a * step * k:.1f}" x2="{ox + k}" y2="{oy + a * step * k:.1f}" stroke="{col}" stroke-width="0.7" stroke-opacity="0.6"/>')
        p.append(label(ox + k / 2, oy + k + 30, name, "middle", 16, weight="bold"))
        p.append(label(ox + k / 2, oy + k + 52, note, "middle", 13, MUTED))
    p.append(label(400, 428, "Each square is 1 × 1 mm, to scale. Pixel sizes from Kudo3D's Bean manual (original) and Bean page (HR).",
                   "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), f"A one-millimetre square three times. The A1 mini's 0.42 mm lines fit about 2.4 across it. "
               f"The original Bean's {PIX_OLD * 1000:.0f} micrometre pixels fit {1 / PIX_OLD:.0f} across, and the Bean HR's "
               f"{PIX_HR * 1000:.0f} micrometre pixels {1 / PIX_HR:.0f} across.")


# --- 3. one layer's cycle -------------------------------------------------------------
def cycle() -> str:
    w, h = 800, 330
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(400, 44, f"One layer on the Bean HR: about {LAYER_S:.1f} seconds, most of it not spent curing", "middle", 17, weight="bold"))
    x0, x1, y = 60, 740, 130
    s_px = (x1 - x0) / LAYER_S
    expo = 4.0  # the middle of 3-5 s
    segs = [("light on", expo, LIGHT, "the LCD shows the layer; it hardens"),
            ("peel and lift", (LAYER_S - expo) / 2, AMBER, "the layer peels off the film"),
            ("lower and settle", (LAYER_S - expo) / 2, "#4a5568", "back down; resin flows in")]
    x = x0
    for i, (name, secs, col, note) in enumerate(segs):
        wpx = secs * s_px
        p.append(f'<rect x="{x:.1f}" y="{y}" width="{wpx:.1f}" height="48" fill="{col}"/>')
        p.append(f'<rect x="{x:.1f}" y="{y}" width="{wpx:.1f}" height="48" fill="url(#gloss)" opacity="0.5"/>')
        p.append(label(x + wpx / 2, y + 30, name, "middle", 14, weight="bold"))
        p.append(label(x + wpx / 2, y + 74, note, "middle", 12, MUTED))
        x += wpx
    for t in range(0, int(LAYER_S) + 1, 2):
        xx = x0 + t * s_px
        p.append(f'<line x1="{xx:.1f}" y1="{y - 8}" x2="{xx:.1f}" y2="{y}" stroke="{MUTED}"/>')
        p.append(label(xx, y - 14, f"{t} s", "middle", 11, MUTED))
    p.append(label(400, 262, f"About 10 mm an hour at 30 µm layers is {10 / 0.030:.0f} layers an hour, so {LAYER_S:.1f} s each. "
                   "Light: 3 to 5 s (drawn at 4).", "middle", 13))
    p.append(label(400, 286, "The lift and return are drawn as equal halves of the rest: the Bean's pages give their total, not the split.",
                   "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), f"One layer's cycle on the Bean HR, about {LAYER_S:.1f} seconds: 3 to 5 seconds of light, then "
               "the platform lifts to peel the layer off the film and comes back down for the next.")


# --- 4. after the print ---------------------------------------------------------------
def after() -> str:
    w, h = 800, 400
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(400, 44, "After the print: the part comes out sticky, and soft until it's cured", "middle", 17, weight="bold"))
    steps = [("1", "drip", "tilt the platform; resin runs back into the vat"),
             ("2", "wash", "isopropyl alcohol: 2 min in the used bath, 2 min in the clean"),
             ("3", "dry", "leave it, or blow it dry"),
             ("4", "remove", "lift it off the platform with the scraper, away from your fingers"),
             ("5", "cure", "30 min under a UV lamp, or an hour of sun, turned every 15 min"),
             ("6", "trim", "cut the supports off")]
    for i, (n, name, note) in enumerate(steps):
        col, row = i % 3, i // 3
        x, y = 60 + col * 240, 90 + row * 140
        fill = RESIN if i < 4 else PLA if i == 4 else "#4a5568"
        p.append(f'<rect x="{x}" y="{y}" width="200" height="96" rx="12" fill="{shade(fill, -0.05)}"/>')
        p.append(f'<rect x="{x}" y="{y}" width="200" height="96" rx="12" fill="url(#gloss)" opacity="0.45"/>')
        p.append(label(x + 16, y + 30, f"{n}. {name}", size=16, weight="bold"))
        words, line, lines = note.split(), "", []
        for wd in words:
            if len(line) + len(wd) > 26:
                lines.append(line); line = wd
            else:
                line = (line + " " + wd).strip()
        lines.append(line)
        for j, ln in enumerate(lines):
            p.append(label(x + 16, y + 54 + j * 17, ln, size=12))
        if col < 2:
            p.append(arrow(x + 202, y + 48, x + 236, y + 48))
    p.append(label(400, 372, "Gloves on until the part is cured: until then, it and everything that touched it carries liquid resin. Steps after Kudo3D's Bean manual.",
                   "middle", 12, RED))
    return svg(w, h, "\n".join(p), "Six steps after a resin print, from the Bean's manual: drip the resin back into the vat; "
               "wash in isopropyl alcohol, two minutes in a used bath and two in a clean one; dry; remove the part from the "
               "platform with the scraper; cure it for 30 minutes under a UV lamp or an hour in the sun, turning it every 15 "
               "minutes; cut off the supports. Gloves on until the part is cured.")


if __name__ == "__main__":
    render("how_resin_printing_works", {"machine.svg": machine, "pixels.svg": pixels, "cycle.svg": cycle, "after.svg": after})
    print(f"layer {LAYER_S:.2f} s; 1 mm = {1 / PIX_OLD:.1f} / {1 / PIX_HR:.1f} pixels")
