"""Figures for printing/ams_multicolour.md.

    python3 illustrations/printing/ams_multicolour.py

change.svg: the filament change, step by step, after Bambu's wiki ("Reduce Waste during Filament Change") and the
P2S introduction: the toolhead's cutter severs the filament, the AMS pulls the old filament back and feeds the
new, the extruder flushes the old filament left below the cut out through the nozzle beside the plate, the nozzle
wipes, and it primes on the prime tower before returning to the part.

waste.svg: Bambu's worked example from the same page, a four-colour cube of 11 g. At 0.2 mm layers: 153 changes,
83 g flushed. At 0.28 mm: 111 changes, 61 g. Nine copies at 0.2 mm: the same 153 changes and 83 g, shared.

layers.svg: why orientation decides the count. Changes on a layer are one fewer than the colours on it, because
the last colour of a layer starts the next. Horizontal stripes stood up: one colour per layer, a change only at each
stripe (Bambu's example: 3 changes, 10 g). Laid on its side: every layer has all four colours, three changes each
(Bambu: 22 times the waste, 11 times the time).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PETG, PLA, arrow, label, render  # noqa: E402
from style3d import AMBER, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

INK = "#1a202c"
WIRE = "#4a5568"
OLD = RED
NEW = PETG
COLOURS = (RED, "#f7fafc", PETG, AMBER)


def nozzle(x, y, fill_top, fill_tip, cut=False):
    """A filament path into a nozzle: top colour above, tip colour in the melt zone."""
    out = [f'<rect x="{x - 7}" y="{y}" width="14" height="70" fill="{fill_top}" stroke="{WIRE}" stroke-width="1"/>' if fill_top else
           f'<rect x="{x - 7}" y="{y}" width="14" height="70" fill="none" stroke="{MUTED}" stroke-width="1" stroke-dasharray="3 3"/>']
    out.append(f'<path d="M {x - 18} {y + 70} h 36 v 26 l -14 18 h -8 l -14 -18 z" fill="{shade("#a0aec0", 0.3)}" stroke="{WIRE}" stroke-width="1.5"/>')
    out.append(f'<path d="M {x - 7} {y + 72} h 14 v 26 l -5 12 h -4 l -5 -12 z" fill="{fill_tip}"/>')
    if cut:
        out.append(f'<line x1="{x - 22}" y1="{y + 56}" x2="{x + 22}" y2="{y + 50}" stroke="{INK}" stroke-width="3"/>')
    return "\n".join(out)


def change() -> str:
    w, h = 900, 380
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "One filament change, red to blue", "middle", 17, weight="bold"))
    steps = [
        ("1. Cut", "the toolhead's blade", "severs the red", (OLD, OLD, True)),
        ("2. Retract", "the AMS pulls the red", "back to its slot", (None, OLD, False)),
        ("3. Feed", "the AMS pushes the", "blue to the extruder", (NEW, OLD, False)),
        ("4. Flush", "red left below the cut", "is pushed out, beside the plate", (NEW, NEW, False)),
        ("5. Wipe", "the nozzle cleans", "on the wiper", (NEW, NEW, False)),
        ("6. Prime", "a layer on the", "prime tower, then the part", (NEW, NEW, False)),
    ]
    for i, (name, l1, l2, (top, tip, cut)) in enumerate(steps):
        x = 90 + i * 144
        p.append(label(x, 88, name, "middle", 14, INK, "bold"))
        p.append(nozzle(x, 108, top, tip, cut))
        if i == 0:
            p.append(label(x + 26, 172, "cut", "start", 11, MUTED))
        if i == 3:  # the purge: a blob grading red to blue
            p.append('<defs><linearGradient id="purge" x1="0" y1="0" x2="0" y2="1">'
                     f'<stop offset="0" stop-color="{NEW}"/><stop offset="1" stop-color="{OLD}"/></linearGradient></defs>')
            p.append(f'<path d="M {x - 4} 228 q -14 20 -6 44 q 10 18 24 0 q 6 -22 -10 -44 z" fill="url(#purge)" stroke="{WIRE}" stroke-width="1"/>')
        if i == 4:
            p.append(f'<rect x="{x - 30}" y="232" width="60" height="10" rx="3" fill="{shade(MUTED, 0.5)}" stroke="{WIRE}"/>')
            p.append(arrow(x - 26, 252, x + 26, 252, WIRE, 1.6))
        if i == 5:
            for k in range(5):
                p.append(f'<rect x="{x - 22}" y="{270 - k * 9}" width="44" height="8" fill="{shade(NEW, 0.2) if k == 4 else shade(MUTED, 0.6)}" stroke="{WIRE}" stroke-width="0.8"/>')
        p.append(label(x, 314, l1, "middle", 12, MUTED))
        p.append(label(x, 330, l2 if len(l2) < 24 else l2.split(",")[0] + ",", "middle", 12, MUTED))
        if len(l2) >= 24:
            p.append(label(x, 346, l2.split(", ")[1], "middle", 12, MUTED))
        if i < 5:
            p.append(arrow(x + 40, 160, x + 100, 160, AMBER, 2))
    return svg(w, h, "\n".join(p), "Six steps of a filament change from red to blue, each drawn as filament entering "
               "a nozzle. 1, cut: a blade severs the red filament above the nozzle. 2, retract: the AMS pulls the red "
               "back to its slot, leaving red only below the cut. 3, feed: the AMS pushes blue down to the extruder. 4, "
               "flush: the red left below the cut is pushed out beside the plate, a blob grading from red to blue. 5, "
               "wipe: the nozzle moves across a wiper. 6, prime: it prints a layer on the prime tower, then returns to "
               "the part.")


def waste() -> str:
    w, h = 900, 330
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Bambu's four-colour cube: what the print keeps, and what it flushes", "middle", 17, weight="bold"))
    x0, scale = 250, 3.0  # px per gram
    rows = [
        ("1 cube, 0.2 mm", "153 changes", 11, 83),
        ("1 cube, 0.28 mm", "111 changes", None, 61),
        ("9 cubes, 0.2 mm", "153 changes", 99, 83),
    ]
    for i, (name, n, keep, flush) in enumerate(rows):
        y = 100 + i * 78
        p.append(label(x0 - 14, y + 4, name, "end", 14, INK, "bold"))
        p.append(label(x0 - 14, y + 22, n, "end", 12, MUTED))
        x = x0
        if keep:
            p.append(f'<rect x="{x}" y="{y - 12}" width="{keep * scale:.0f}" height="34" fill="{PLA}"/>')
            p.append(label(x + keep * scale / 2, y + 10, f"{keep} g of cubes", "middle", 12, "#ffffff", "bold") if keep * scale > 40 else
                     label(x + keep * scale / 2, y - 18, f"{keep} g of cube", "middle", 12, shade(PLA, -0.4), "bold"))
            x += keep * scale
        p.append(f'<rect x="{x:.0f}" y="{y - 12}" width="{flush * scale:.0f}" height="34" fill="{shade(MUTED, 0.55)}" stroke="{MUTED}"/>')
        p.append(label(x + flush * scale / 2, y + 10, f"{flush} g flushed", "middle", 12, INK, "bold"))
        if keep is None:
            p.append(label(x + flush * scale + 10, y + 10, "(cube not shown: same part)", "start", 12, MUTED))
    return svg(w, h, "\n".join(p), "Three bars from Bambu's example of a four-colour cube weighing 11 grams. One cube "
               "at 0.2 millimetre layers: 153 filament changes and 83 grams flushed, against 11 grams of cube. One cube "
               "at 0.28 millimetre layers: 111 changes and 61 grams flushed. Nine cubes at 0.2 millimetres: still 153 "
               "changes and 83 grams flushed, now against 99 grams of cubes.")


def block(x, y, w, h, rows, cols_fn, layer_h=10):
    out = []
    n = h // layer_h
    for k in range(n):
        yy = y + h - (k + 1) * layer_h
        cols = cols_fn(k, n)
        cw = w / len(cols)
        for j, c in enumerate(cols):
            out.append(f'<rect x="{x + j * cw:.1f}" y="{yy}" width="{cw:.1f}" height="{layer_h}" fill="{c}" stroke="{WIRE}" stroke-width="0.6"/>')
    return "\n".join(out)


def layers() -> str:
    w, h = 900, 400
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "The same striped part, stood up and laid down", "middle", 17, weight="bold"))
    # standing: 4 stripes of 4 layers
    p.append(block(150, 90, 70, 160, None, lambda k, n: [COLOURS[k * 4 // n]], 10))
    p.append(label(185, 280, "Stood up", "middle", 14, INK, "bold"))
    p.append(label(185, 300, "one colour on each layer", "middle", 12, MUTED))
    p.append(label(185, 318, "a change only where a stripe starts:", "middle", 12, MUTED))
    p.append(label(185, 336, "3 changes in the whole print", "middle", 12, shade(PLA, -0.4), "bold"))
    for k in range(1, 4):
        yy = 90 + 160 - k * 40
        p.append(f'<circle cx="236" cy="{yy}" r="4" fill="{AMBER}"/>')
    # laid down: every layer has all 4 colours
    p.append(block(480, 170, 300, 80, None, lambda k, n: list(COLOURS), 10))
    p.append(label(630, 280, "Laid on its side", "middle", 14, INK, "bold"))
    p.append(label(630, 300, "all four colours on every layer", "middle", 12, MUTED))
    p.append(label(630, 318, "3 changes on every layer", "middle", 12, MUTED))
    p.append(label(630, 336, "Bambu's example: 22 times the waste, 11 times the time", "middle", 12, RED, "bold"))
    for k in range(8):
        for j in range(1, 4):
            p.append(f'<circle cx="{480 + j * 75}" cy="{170 + 80 - k * 10 - 5}" r="2.4" fill="{AMBER}"/>')
    p.append(f'<circle cx="440" cy="372" r="4" fill="{AMBER}"/>')
    p.append(label(450, 376, "a filament change", "start", 12, MUTED))
    return svg(w, h, "\n".join(p), "Two drawings of one part with four colour bands. Stood up, the bands are "
               "horizontal, so each layer is a single colour and the printer changes filament only where a band starts: "
               "three changes in the whole print. Laid on its side, every layer crosses all four bands, so each layer "
               "needs three changes; in Bambu's example that meant 22 times the waste and 11 times the print time.")


if __name__ == "__main__":
    render("ams_multicolour", {"change.svg": change, "waste.svg": waste, "layers.svg": layers})
