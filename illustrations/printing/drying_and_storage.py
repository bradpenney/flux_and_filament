"""Figures for printing/drying_and_storage.md.

    python3 illustrations/printing/drying_and_storage.py

steam.svg: what water does in the nozzle, after Bambu's wiki (Filament Drying Recommendations, Overview):
the moisture vaporizes in the hot nozzle, the melt expands, flow rises and extrusion turns unstable.

settings.svg: Bambu's Drying Parameter Table (same page), for Bambu filaments: convection oven and
enclosed-printer heatbed, with the AMS 2 Pro's 65 degree ceiling and the two spool ratings (70 and 90
degrees) from the same page.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PETG, PLA, TPU, arrow, label, render  # noqa: E402
from style3d import AMBER, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

STEEL = "#8a96a3"
WATER = "#4299e1"


def steam() -> str:
    w, h = 900, 430
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Wet filament in a hot nozzle", "middle", 17, weight="bold"))
    # filament coming down into the heater block
    fx, top = 300, 70
    p.append(f'<rect x="{fx - 9}" y="{top}" width="18" height="120" fill="{PETG}" stroke="{shade(PETG, -0.4)}"/>')
    for y in (92, 118, 146, 170):
        p.append(f'<circle cx="{fx + (3 if y % 4 else -3)}" cy="{y}" r="3" fill="{WATER}" stroke="{shade(WATER, -0.4)}"/>')
    p.append(label(fx - 24, 112, "water held in", "end", 13))
    p.append(label(fx - 24, 129, "the plastic", "end", 13))
    # heater block and nozzle
    p.append(f'<rect x="{fx - 70}" y="190" width="140" height="80" rx="4" fill="{STEEL}" stroke="{shade(STEEL, -0.4)}"/>')
    p.append(f'<rect x="{fx - 12}" y="190" width="24" height="80" fill="{shade(PETG, 0.25)}"/>')
    for (bx, by, r) in ((fx - 4, 210, 5), (fx + 5, 230, 6), (fx - 3, 252, 7)):
        p.append(f'<circle cx="{bx}" cy="{by}" r="{r}" fill="#ffffff" fill-opacity="0.85" stroke="{shade(WATER, -0.3)}"/>')
    p.append(f'<path d="M {fx - 40},270 L {fx - 8},304 L {fx + 8},304 L {fx + 40},270 Z" fill="{shade(STEEL, -0.1)}" stroke="{shade(STEEL, -0.4)}"/>')
    p.append(label(fx + 84, 214, "in the melt zone the water", "start", 13, weight="bold"))
    p.append(label(fx + 84, 231, "turns to steam and expands", "start", 13, weight="bold"))
    p.append(label(fx + 84, 248, "the melt, pushing out extra", "start", 13))
    p.append(label(fx + 84, 265, "plastic in uneven bursts", "start", 13))
    p.append(arrow(fx + 80, 228, fx + 14, 232))
    # what comes out: a printed line with voids and strings
    y0 = 352
    p.append(f'<rect x="120" y="{y0}" width="370" height="18" rx="9" fill="{PETG}" stroke="{shade(PETG, -0.4)}"/>')
    for cx in (170, 255, 330, 410):
        p.append(f'<ellipse cx="{cx}" cy="{y0 + 9}" rx="7" ry="4" fill="#ffffff" fill-opacity="0.8"/>')
    p.append(f'<path d="M 490,{y0 + 6} q 30,-20 60,4 q 25,14 50,-6" fill="none" stroke="{PETG}" stroke-width="2"/>')
    p.append(f'<path d="M 490,{y0 + 12} q 40,10 90,-2" fill="none" stroke="{PETG}" stroke-width="1.5"/>')
    p.append(label(300, y0 + 44, "the line comes out with holes and a rough skin", "middle", 13, MUTED))
    p.append(label(560, y0 + 44, "and strings", "middle", 13, MUTED))
    p.append(label(650, 120, "What you notice:", "start", 14, RED, "bold"))
    for i, s in enumerate(("popping from the nozzle", "bubbles in the extrusion", "more stringing and oozing",
                           "rough surfaces and holes", "weaker layer bonds")):
        p.append(label(650, 146 + 20 * i, "• " + s, "start", 13))
    return svg(w, h, "\n".join(p), "Filament carrying absorbed water feeds down into the heater block. In the melt zone the "
               "water turns to steam and expands the melt, pushing plastic out in uneven bursts. The printed line comes out "
               "with holes, a rough skin and strings. The signs: popping from the nozzle, bubbles in the extrusion, more "
               "stringing and oozing, rough surfaces and holes, and weaker layer bonds.")


ROWS = [  # (name, colour, oven lo, oven hi, oven hours, bed lo, bed hi)
    ("PLA Basic", PLA, 50, 50, "8 h", 60, 70),
    ("PETG", PETG, 60, 65, "8 h", 75, 85),
    ("TPU 95A HF", TPU, 70, 70, "8 h", 80, 90),
    ("ABS, ASA", "#d69e2e", 75, 85, "8 h", 90, 100),
    ("PC", "#718096", 75, 85, "8 h", 90, 100),
    ("PA6-CF, PAHT-CF", "#4a5568", 75, 85, "8–12 h", 90, 100),
]
T0, T1, X0, X1 = 40, 110, 250, 840


def tx(t):
    return X0 + (X1 - X0) * (t - T0) / (T1 - T0)


def settings() -> str:
    w, h = 900, 500
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Bambu's drying settings: oven, and an enclosed printer's bed", "middle", 17, weight="bold"))
    top, step = 96, 52
    bottom = top + step * len(ROWS)
    # the reference lines
    for t, s, c in ((65, "AMS 2 Pro: 65 °C at most", WATER), (70, "low-temperature spool: 70 °C", RED), (90, "high-temperature spool: 90 °C", RED)):
        p.append(f'<line x1="{tx(t):.1f}" y1="{top - 18}" x2="{tx(t):.1f}" y2="{bottom}" stroke="{c}" stroke-width="1.6" stroke-dasharray="6 4"/>')
    p.append(label(tx(65) - 6, top - 24, "AMS 2 Pro: 65 °C at most", "end", 12, shade(WATER, -0.45), "bold"))
    p.append(label(tx(70) + 6, top - 38, "spool rated 70 °C", "start", 12, shade(RED, -0.45), "bold"))
    p.append(label(tx(90) + 6, top - 24, "spool rated 90 °C", "start", 12, shade(RED, -0.45), "bold"))
    for i, (name, c, olo, ohi, hrs, blo, bhi) in enumerate(ROWS):
        y = top + step * i + 20
        p.append(label(X0 - 16, y - 8, name, "end", 14, weight="bold"))
        p.append(label(X0 - 16, y + 8, f"oven {olo if olo == ohi else f'{olo}–{ohi}'} °C, {hrs}", "end", 11, MUTED))
        p.append(label(X0 - 16, y + 22, f"bed {blo}–{bhi} °C, 12 h", "end", 11, MUTED))
        # oven: a dot or a short bar
        if olo == ohi:
            p.append(f'<circle cx="{tx(olo):.1f}" cy="{y - 7}" r="6" fill="{c}" stroke="{shade(c, -0.4)}"/>')
        else:
            p.append(f'<rect x="{tx(olo):.1f}" y="{y - 13}" width="{tx(ohi) - tx(olo):.1f}" height="12" rx="6" fill="{c}" stroke="{shade(c, -0.4)}"/>')
        # bed: hatched bar
        p.append(f'<rect x="{tx(blo):.1f}" y="{y + 3}" width="{tx(bhi) - tx(blo):.1f}" height="12" rx="3" fill="{c}" fill-opacity="0.35" stroke="{shade(c, -0.4)}"/>')
    ya = bottom + 8
    for t in range(40, 111, 10):
        p.append(f'<line x1="{tx(t):.1f}" y1="{ya}" x2="{tx(t):.1f}" y2="{ya + 6}" stroke="{MUTED}"/>')
        p.append(label(tx(t), ya + 22, f"{t} °C", "middle", 12, MUTED))
    p.append(label(450, ya + 48, "solid: in a convection oven.  pale: on an enclosed printer's heatbed, the spool in a box", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "Bambu's drying settings for its own filaments, on a scale from 40 to 110 degrees Celsius. "
               "Convection oven, then an enclosed printer's heatbed for 12 hours: PLA Basic 50 degrees for 8 hours, bed 60 to 70. "
               "PETG 60 to 65 for 8 hours, bed 75 to 85. TPU 95A HF 70 for 8 hours, bed 80 to 90. ABS and ASA 75 to 85 for 8 "
               "hours, bed 90 to 100. PC the same. PA6-CF and PAHT-CF 75 to 85 for 8 to 12 hours, bed 90 to 100. Dashed lines "
               "mark the AMS 2 Pro's 65 degree maximum and the 70 and 90 degree ratings of low- and high-temperature spools.")


if __name__ == "__main__":
    render("drying_and_storage", {"steam.svg": steam, "settings.svg": settings})
