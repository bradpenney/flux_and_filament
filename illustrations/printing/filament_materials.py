"""Figures for printing/filament_materials.md.

    python3 illustrations/printing/filament_materials.py

Every number is from sources/printing.md:
- temperatures: Bambu technical data sheets (PLA Basic V3.0, PETG HF V1.0, TPU 95A HF V1.0) for the
  nozzle range, glass transition, heat deflection (ISO 75, 1.8 MPa) and Vicat softening (ISO 306);
  Bambu Studio's A1 mini profiles (commit 9d78c04) for the nozzle and textured-plate settings it uses.
- the parked car: ASU's 2018 study (Tempe, Arizona): dashboards averaged 157 F = 69.4 C after an hour.
- bending: Young's modulus of flat-printed bars (X-Y) from the datasheets, in the cantilever formula
  d = F L^3 / (3 E I), I = b h^3 / 12, for an 80 x 10 x 2 mm strip with 0.5 N (about 50 g) at its tip.
  Valid only for small bends: TPU's would be far outside it, so it is drawn folded, not computed.
- moisture: saturated water absorption at 25 C, 55 % RH, from the datasheets, times a 1 kg spool;
  drying settings from the same sheets.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PETG, PLA, TPU, arrow, label, render  # noqa: E402
from style3d import AMBER, MUTED, RED, SLATE_DARK, common_defs, panel, shade, svg  # noqa: E402

MATERIALS = [  # name, colour, datasheet nozzle range, profile nozzle, profile textured plate, Tg, HDT 1.8, Vicat
    ("PLA Basic", PLA, (190, 230), 220, 65, 60, 54, 57),
    ("PETG HF", PETG, (230, 260), 240, 70, 66, 62, 70),
    ("TPU 95A HF", TPU, (220, 240), 230, 30, None, None, None),
]
DASHBOARD = (157 - 32) * 5 / 9   # 69.4 C

MODULUS = {"PLA Basic": 2580, "PETG HF": 1810, "TPU 95A HF": 9.8}   # MPa, X-Y
WATER = {"PLA Basic": 0.43, "PETG HF": 0.40, "TPU 95A HF": 1.08}    # % by mass, saturated
DRYING = {"PLA Basic": "50 °C, 8 h", "PETG HF": "65 °C, 8 h", "TPU 95A HF": "70 °C, 8 h"}
STRIP_L, STRIP_B, STRIP_H, LOAD = 80.0, 10.0, 2.0, 0.5  # mm, mm, mm, N


def deflection(e_mpa: float) -> float:
    i = STRIP_B * STRIP_H ** 3 / 12
    return LOAD * STRIP_L ** 3 / (3 * e_mpa * i)


# --- 1. three temperatures per plastic -------------------------------------------
def temperatures() -> str:
    w, h = 800, 470
    left, right = 150, 660
    t_max = 270
    def x(t):
        return left + (right - left) * t / t_max
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(400, 44, "Where each plastic prints, and where a finished part gives up", "middle", 17, weight="bold"))
    for t in range(0, t_max + 1, 30):
        p.append(f'<line x1="{x(t):.1f}" y1="70" x2="{x(t):.1f}" y2="372" stroke="#4a5568" stroke-opacity="0.45" stroke-dasharray="3 5"/>')
        p.append(label(x(t), 392, f"{t}", "middle", 13, MUTED))
    p.append(label((left + right) / 2, 414, "degrees Celsius", "middle", 13, MUTED))
    # the parked car
    p.append(f'<line x1="{x(DASHBOARD):.1f}" y1="70" x2="{x(DASHBOARD):.1f}" y2="372" stroke="{RED}" stroke-width="2"/>')
    p.append(label(x(DASHBOARD) + 6, 84, f"car dashboard, {DASHBOARD:.0f} °C", size=13, fill=RED, weight="bold"))
    p.append(label(x(DASHBOARD) + 6, 100, "(Arizona, 1 h in sun)", size=12, fill=MUTED))
    y = 140
    for name, col, (lo, hi), noz, bed, tg, hdt, vicat in MATERIALS:
        p.append(label(left - 12, y + 6, name, "end", 15, weight="bold"))
        # nozzle range and the profile's setting
        p.append(f'<rect x="{x(lo):.1f}" y="{y - 10}" width="{x(hi) - x(lo):.1f}" height="20" rx="6" fill="{col}"/>')
        p.append(f'<rect x="{x(lo):.1f}" y="{y - 10}" width="{x(hi) - x(lo):.1f}" height="20" rx="6" fill="url(#gloss)" opacity="0.6"/>')
        p.append(f'<line x1="{x(noz):.1f}" y1="{y - 16}" x2="{x(noz):.1f}" y2="{y + 16}" stroke="{SLATE_DARK}" stroke-width="3"/>')
        p.append(label(x(hi) + 8, y + 5, f"nozzle {noz} °C", size=13))
        # the plate
        p.append(f'<circle cx="{x(bed):.1f}" cy="{y}" r="7" fill="{shade(col, 0.45)}" stroke="{col}" stroke-width="2"/>')
        p.append(label(x(bed), y + 30, f"plate {bed}", "middle", 12, MUTED))
        # where a part softens
        if hdt:
            p.append(f'<rect x="{x(hdt):.1f}" y="{y - 22}" width="{x(vicat) - x(hdt) + 3:.1f}" height="8" fill="{AMBER}"/>')
            p.append(label(x(hdt) - 6, y - 14, f"softens {hdt} to {vicat}", "end", 12, AMBER, "bold"))
        else:
            p.append(label(x(DASHBOARD) - 6, y - 14, "flexible already", "end", 12, MUTED))
        y += 84
    p.append(label(left, 446, "Bars: the datasheet's nozzle range; tick: Bambu Studio's A1 mini setting; dot: its textured-plate temperature",
                   size=12, fill=MUTED))
    return svg(w, h, "\n".join(p), "Temperatures for three plastics. PLA Basic prints at 190 to 230 °C (Bambu Studio uses 220) "
               "on a 65 °C plate and softens at 54 to 57 °C. PETG HF prints at 230 to 260 °C (240) on a 70 °C plate and softens at "
               f"62 to 70 °C. TPU 95A HF prints at 220 to 240 °C (230) on a 30 °C plate and is flexible already. A car dashboard "
               f"in an Arizona study averaged {DASHBOARD:.0f} °C after an hour in the sun: past where PLA softens, near PETG's range.")


# --- 2. how far the same strip bends -----------------------------------------------
def bending() -> str:
    w, h = 800, 400
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(400, 44, "The same printed strip, 80 × 10 × 2 mm, with about 50 g hung on its end", "middle", 17, weight="bold"))
    scale = 2.0  # px per mm along the strip
    for i, (name, col, *_rest) in enumerate(MATERIALS):
        cx = 90 + i * 250
        y0 = 120
        p.append(f'<rect x="{cx - 18}" y="{y0 - 30}" width="18" height="70" fill="#4a5568"/>')  # the clamp
        if MODULUS[name] > 100:
            d = deflection(MODULUS[name])
            pts = []
            for k in range(21):
                s = STRIP_L * k / 20
                v = d * (s / STRIP_L) ** 2 * (3 - s / STRIP_L) / 2   # cantilever with an end load
                pts.append((cx + s * scale, y0 + v * scale * 6))   # bend drawn 6x so it shows
            p.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
            tx, ty = pts[-1]
            p.append(f'<line x1="{tx:.1f}" y1="{ty + 4:.1f}" x2="{tx:.1f}" y2="{ty + 34:.1f}" stroke="{MUTED}" stroke-width="1.5"/>')
            p.append(f'<rect x="{tx - 10:.1f}" y="{ty + 34:.1f}" width="20" height="20" rx="3" fill="#718096"/>')
            p.append(label(cx + 80, 250, name, "middle", 16, weight="bold"))
            p.append(label(cx + 80, 274, f"tip drops {d:.1f} mm", "middle", 15))
            p.append(label(cx + 80, 296, f"stiffness {MODULUS[name]:,} MPa", "middle", 13, MUTED))
        else:
            pts = [(cx, y0), (cx + 40, y0 + 8), (cx + 58, y0 + 30), (cx + 62, y0 + 58), (cx + 60, y0 + 80)]
            d = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
            p.append(f'<polyline points="{d}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
            p.append(f'<rect x="{pts[-1][0] - 10:.1f}" y="{pts[-1][1]:.1f}" width="20" height="20" rx="3" fill="#718096"/>')
            p.append(label(cx + 80, 250, name, "middle", 16, weight="bold"))
            p.append(label(cx + 80, 274, "folds over", "middle", 15))
            p.append(label(cx + 80, 296, f"stiffness {MODULUS[name]} MPa", "middle", 13, MUTED))
    p.append(label(400, 350, "Bends drawn six times larger than life. Stiffness: Young's modulus of flat-printed bars, from Bambu's datasheets.",
                   "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), f"An 80 by 10 by 2 mm printed strip clamped at one end with about 50 grams on its tip: "
               f"PLA's tip drops {deflection(2580):.1f} mm, PETG's {deflection(1810):.1f} mm, and TPU, about 260 times less "
               "stiff than PLA, simply folds over.")


# --- 3. water in a spool --------------------------------------------------------------
def moisture() -> str:
    w, h = 800, 380
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(400, 44, "Water a 1 kg spool can soak up from damp air, and how to dry it out", "middle", 17, weight="bold"))
    for i, (name, col, *_r) in enumerate(MATERIALS):
        cx, cy = 140 + i * 260, 160
        p.append(f'<circle cx="{cx}" cy="{cy}" r="62" fill="#4a5568"/>')
        p.append(f'<circle cx="{cx}" cy="{cy}" r="48" fill="{col}"/>')
        p.append(f'<circle cx="{cx}" cy="{cy}" r="17" fill="{SLATE_DARK}"/>')
        grams = 10 * WATER[name]
        # one drop per gram, in a row beside the spool
        for k in range(math.ceil(grams)):
            dx, dy = cx + 78 + (k % 4) * 15, cy - 40 + (k // 4) * 22
            frac = min(1.0, grams - k)
            p.append(f'<path d="M {dx},{dy - 9} C {dx + 7},{dy} {dx + 6},{dy + 8} {dx},{dy + 8} C {dx - 6},{dy + 8} {dx - 7},{dy} {dx},{dy - 9} Z" '
                     f'fill="#63b3ed" fill-opacity="{0.35 + 0.65 * frac:.2f}"/>')
        p.append(label(cx + 20, 262, name, "middle", 16, weight="bold"))
        p.append(label(cx + 20, 286, f"{grams:.1f} g of water ({WATER[name]:.2f} %)", "middle", 14))
        p.append(label(cx + 20, 308, f"dry at {DRYING[name]}", "middle", 13, MUTED))
    p.append(label(400, 346, "Saturated at 25 °C and 55 % humidity, from Bambu's datasheets. Each drop is about a gram. Store below 20 % humidity.",
                   "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "Water a 1 kg spool absorbs when saturated at 25 °C and 55 percent humidity: PLA Basic 4.3 grams, "
               "PETG HF 4.0 grams, TPU 95A HF 10.8 grams. Bambu dries them at 50, 65 and 70 °C for 8 hours.")


# --- 4. choosing ----------------------------------------------------------------------
def choose() -> str:
    w, h = 800, 400
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    def box(x, y, bw, text1, text2, col="#2d3748"):
        out = [f'<rect x="{x - bw / 2}" y="{y - 30}" width="{bw}" height="60" rx="12" fill="{col}"/>',
               f'<rect x="{x - bw / 2}" y="{y - 30}" width="{bw}" height="60" rx="12" fill="url(#gloss)" opacity="0.5"/>']
        out.append(label(x, y - 4, text1, "middle", 15, weight="bold"))
        if text2:
            out.append(label(x, y + 16, text2, "middle", 13))
        return out
    p += box(200, 80, 300, "Does the part need to flex?", "a strap, a bumper, a phone case")
    p += box(200, 220, 300, "Will it get hotter than about 50 °C?", "a car, a motor, a sunny window")
    p += box(640, 80, 220, "TPU", "flexible, tough", shade(TPU, -0.1))
    p += box(640, 220, 220, "PETG", "softens near 62 °C", shade(PETG, -0.1))
    p += box(200, 350, 220, "PLA", "stiffest, easiest", shade(PLA, -0.1))
    p.append(arrow(350, 80, 526, 80)); p.append(label(438, 70, "yes", "middle", 14, AMBER, "bold"))
    p.append(arrow(200, 112, 200, 186)); p.append(label(214, 154, "no", "start", 14, AMBER, "bold"))
    p.append(arrow(350, 220, 526, 220)); p.append(label(438, 210, "yes", "middle", 14, AMBER, "bold"))
    p.append(arrow(200, 252, 200, 316)); p.append(label(214, 290, "no", "start", 14, AMBER, "bold"))
    return svg(w, h, "\n".join(p), "Choosing a plastic in two questions: if the part must flex, print TPU; otherwise, if it will get "
               "hotter than about 50 °C, print PETG; otherwise print PLA.")


if __name__ == "__main__":
    render("filament_materials", {"temperatures.svg": temperatures, "bending.svg": bending,
                                  "moisture.svg": moisture, "choose.svg": choose})
    for n, e in MODULUS.items():
        if e > 100:
            print(f"{n}: tip drops {deflection(e):.2f} mm ({deflection(e) / STRIP_L:.1%} of the length)")
    print(f"dashboard {DASHBOARD:.1f} C; PLA/TPU stiffness ratio {2580 / 9.8:.0f}")
