"""Figures for printing/first_print.md.

    python3 illustrations/printing/first_print.py

Sources (sources/printing.md):
- start-up steps: the A1 mini's start G-code in Bambu Studio (commit 9d78c04), in Bambu's own comment words.
- squish: the slicer's own line model, cross-section A = (w - h) h + pi (h/2)^2, for the 0.42 x 0.2 mm line.
  With the same plastic per millimetre, a nozzle set higher or lower changes the bead's height h, and the
  width follows: w = (A - pi h^2 / 4) / h + h. Neighbouring lines are laid at the slicer's spacing,
  s = w - h (1 - pi/4), for the intended 0.42 x 0.2 line. What a too-high, right and too-low first
  layer look like is described in the article from the line model only.
- the mesh: the A1 mini's start G-code levels with G29 over first_layer_print_min / first_layer_print_size,
  the area the first layer covers.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PLA, arrow, label, render  # noqa: E402
from style3d import AMBER, MUTED, RED, SLATE_DARK, common_defs, panel, shade, svg  # noqa: E402

W0, H0 = 0.42, 0.2
AREA = (W0 - H0) * H0 + math.pi * (H0 / 2) ** 2
SPACING = W0 - H0 * (1 - math.pi / 4)


def width(h: float) -> float:
    return (AREA - math.pi * h * h / 4) / h + h


A1_STEPS = [  # (kind, text) in start-up order
    ("heat", "heat the bed and nozzle"),
    ("check", "shake each axis: vibration check"),
    ("check", "detect the build plate"),
    ("clean", "wipe the nozzle"),
    ("level", "level the bed under the first layer"),
    ("check", "turn on vibration suppression"),
    ("prime", "draw a load line"),
    ("check", "watch for runout, clogs, tangles"),
    ("check", "extrusion test, if ticked"),
]
KIND = {"heat": RED, "level": AMBER, "prime": PLA, "check": "#4a5568", "clean": "#4a5568"}


# --- 1. what the A1 mini does before the first layer ------------------------------------
GROUP = {"heat": "heat", "check": "self-check", "clean": "self-check", "level": "measure", "prime": "prime"}


def startup() -> str:
    w, h = 800, 560
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(400, 44, "What the A1 mini does between pressing Print and the first layer", "middle", 17, weight="bold"))
    cx, y = 330, 80
    for n, (kind, text) in enumerate(A1_STEPS, 1):
        colr = KIND[kind]
        strong = kind in ("heat", "level", "prime")
        p.append(f'<rect x="{cx - 200}" y="{y}" width="400" height="38" rx="9" fill="{colr if strong else "#2d3748"}"/>')
        p.append(f'<rect x="{cx - 200}" y="{y}" width="400" height="38" rx="9" fill="url(#gloss)" opacity="0.45"/>')
        p.append(label(cx - 184, y + 24, f"{n}", size=14, weight="bold"))
        p.append(label(cx, y + 24, text, "middle", 14, weight="bold" if strong else "normal"))
        if strong:
            p.append(label(cx + 214, y + 24, GROUP[kind], size=14, fill=colr, weight="bold"))
        if n < len(A1_STEPS):
            p.append(f'<line x1="{cx}" y1="{y + 38}" x2="{cx}" y2="{y + 46}" stroke="{MUTED}"/>')
        y += 46
    p.append(label(400, 528, "From the A1 mini's start G-code in Bambu Studio. Coloured: heat, measure the bed, prime the nozzle.",
                   "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "The A1 mini's start-up steps, from its start G-code: heat the bed and nozzle, a vibration "
               "check, detect the build plate, wipe the nozzle, level the bed under the first layer, turn on vibration "
               "suppression, draw a load line, turn on runout, clog and tangle detection, and an extrusion test if ticked.")


# --- 2. the squish: one line, three nozzle heights ---------------------------------------
def squish() -> str:
    w, h = 800, 460
    k = 125.0  # px per mm
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(400, 44, "Same plastic, three nozzle heights: four first-layer lines, cut across, to scale", "middle", 17, weight="bold"))
    cases = [("0.1 mm too high", 0.30, "round lines, gaps between them", RED),
             ("just right", 0.20, "flattened, touching, no ridges", PLA),
             ("0.08 mm too low", 0.12, "squashed flat into ridges", RED)]
    for i, (title, hh, note, col) in enumerate(cases):
        ox, base = 40 + i * 250, 300
        p.append(f'<rect x="{ox}" y="{base}" width="220" height="16" fill="#4a5568"/>')   # the sheet
        ww = width(hh)
        for n in range(4):
            cx = ox + 30 + (W0 / 2 + n * SPACING) * k
            r = hh / 2 * k
            x1 = cx - ww / 2 * k
            p.append(f'<rect x="{x1:.1f}" y="{base - hh * k:.1f}" width="{ww * k:.1f}" height="{hh * k:.1f}" rx="{r:.1f}" '
                     f'fill="{shade(PLA, 0.1)}" stroke="{shade(PLA, -0.3)}" stroke-width="1"/>')
        # the nozzle tip, at its height above the sheet
        nx = ox + 30 + (W0 / 2 + 3 * SPACING) * k
        ny = base - hh * k
        p.append(f'<polygon points="{nx - 34:.1f},{ny - 70:.1f} {nx + 34:.1f},{ny - 70:.1f} {nx + 12:.1f},{ny:.1f} {nx - 12:.1f},{ny:.1f}" fill="#b7791f"/>')
        p.append(label(ox + 110, 130, title, "middle", 16, col if col == RED else SLATE_DARK, "bold"))
        p.append(label(ox + 110, 350, f"line {ww:.2f} mm wide, {hh:.2f} mm tall", "middle", 13))
        p.append(label(ox + 110, 372, note, "middle", 13, MUTED))
    p.append(label(400, 420, f"Each line holds the same {AREA:.4f} mm² of plastic and is laid {SPACING:.2f} mm from the last, as the slicer planned "
                   "for a 0.42 × 0.2 mm line.", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), f"Four first-layer lines in cross-section at three nozzle heights, holding the same plastic. "
               f"0.1 mm too high, each is {width(0.30):.2f} mm wide and 0.30 tall, round with gaps between; just right, "
               f"{width(0.20):.2f} by 0.20, touching; 0.08 mm too low, {width(0.12):.2f} by 0.12, squeezed into each other.")


# --- 3. levelling: following a bed that isn't flat ---------------------------------------
def mesh() -> str:
    w, h = 800, 380
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(400, 44, "Bed levelling measures the plate, then the nozzle follows it", "middle", 17, weight="bold"))
    x0, x1, base = 70, 730, 250
    def bed(x):  # an exaggerated warp, for illustration
        t = (x - x0) / (x1 - x0)
        return base - 26 * math.sin(math.pi * t) + 10 * math.sin(3 * math.pi * t)
    pts = [(x, bed(x)) for x in range(x0, x1 + 1, 6)]
    p.append(f'<polygon points="{x0},{base + 40} ' + " ".join(f"{a},{b:.1f}" for a, b in pts) + f' {x1},{base + 40}" fill="#4a5568"/>')
    part_a, part_b = 250, 560
    p.append(f'<rect x="{part_a}" y="80" width="{part_b - part_a}" height="{base + 60 - 80}" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-dasharray="5 4"/>')
    p.append(label((part_a + part_b) / 2, 100, "where the first layer will go: only this part is measured", "middle", 13, AMBER, "bold"))
    probes = [part_a + 20 + i * (part_b - part_a - 40) / 3 for i in range(4)]
    for x in probes:
        p.append(f'<line x1="{x:.1f}" y1="130" x2="{x:.1f}" y2="{bed(x) - 4:.1f}" stroke="{AMBER}" stroke-width="1.5" stroke-dasharray="3 3"/>')
        p.append(f'<circle cx="{x:.1f}" cy="{bed(x):.1f}" r="5" fill="{AMBER}"/>')
    path = [(x, bed(x) - 12) for x in range(part_a, part_b + 1, 6)]
    p.append(f'<polyline points="{" ".join(f"{a},{b:.1f}" for a, b in path)}" fill="none" stroke="{PLA}" stroke-width="6" stroke-linecap="round"/>')
    flat = sum(b for _, b in path) / len(path)
    p.append(f'<line x1="{part_a}" y1="{flat:.1f}" x2="{part_b}" y2="{flat:.1f}" stroke="{RED}" stroke-width="2" stroke-dasharray="6 5"/>')
    p.append(label(part_b + 12, flat - 6, "a flat path: digs into", size=13, fill=RED))
    p.append(label(part_b + 12, flat + 12, "the high middle, floats", size=13, fill=RED))
    p.append(label(part_b + 12, flat + 30, "over the low edges", size=13, fill=RED))
    p.append(label(400, 330, "Dots: measured points. Green: the first layer, laid the same height above the plate everywhere. Warp exaggerated.",
                   "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "A build plate with an exaggerated warp. The printer measures its height at a grid of points under "
               "the area the first layer will cover, then lays the first layer following that surface, so the gap stays the same; "
               "a perfectly flat path would dig into the high spots and float over the low ones.")


if __name__ == "__main__":
    render("first_print", {"startup.svg": startup, "squish.svg": squish, "mesh.svg": mesh})
    for hh in (0.30, 0.20, 0.12):
        print(f"h {hh}: w {width(hh):.3f} vs spacing {SPACING:.3f} -> {'gap' if width(hh) < SPACING else 'overlap'} {abs(width(hh) - SPACING):.3f}")
