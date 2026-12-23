"""Figures for printing/enclosed_printers.md.

    python3 illustrations/printing/enclosed_printers.py

airflow.svg: Bambu Lab wiki, P2S Introduction, "Adaptive Airflow System": in cooling mode (PLA and other
low-temperature filaments) the adaptive airflow switching unit draws cool outside air into the chamber and the
hot air leaves through the back-panel vents and purge-wiper gaps; in heating mode it stops drawing outside air
and forms a closed internal circulation through the activated-carbon air filter at the rear right, while the bed
and hotend warm the chamber. No exhaust fan, no chamber heater.

softening.svg: Bambu Lab wiki, Filament Guide, section 3: PLA, PVA and TPU soften below 60 °C, PETG at
60-80 °C; open the door or remove the top glass when the bed is above 45 °C (PLA) or 60 °C (PETG). Chamber
45-60 °C for ABS, ASA and PC from Bambu's datasheets (as in engineering_filaments.md).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PETG, PLA, arrow, label, render  # noqa: E402
from style3d import AMBER, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

FRAME = "#4a5568"
COOL = "#3182ce"
WARM = "#dd6b20"


def chamber(ox, oy, mode):
    """One printer seen from above-front: box, bed, filter at rear right, intake unit at rear left."""
    out = []
    w, h = 320, 200
    out.append(f'<rect x="{ox}" y="{oy}" width="{w}" height="{h}" rx="10" fill="{shade(FRAME, 0.85)}" stroke="{FRAME}" stroke-width="3"/>')
    out.append(f'<rect x="{ox + 95}" y="{oy + 115}" width="150" height="55" rx="4" fill="{shade(WARM, 0.55)}" stroke="{shade(WARM, -0.2)}"/>')
    out.append(label(ox + 170, oy + 147, "bed + hotend", "middle", 12, shade(WARM, -0.5), "bold"))
    out.append(f'<rect x="{ox + 10}" y="{oy + 18}" width="64" height="44" rx="5" fill="{shade(COOL, 0.6)}" stroke="{shade(COOL, -0.2)}"/>')
    out.append(label(ox + 42, oy + 36, "intake", "middle", 11, shade(COOL, -0.5), "bold"))
    out.append(label(ox + 42, oy + 51, "unit", "middle", 11, shade(COOL, -0.5), "bold"))
    out.append(f'<rect x="{ox + w - 74}" y="{oy + 18}" width="64" height="44" rx="5" fill="{shade(MUTED, 0.55)}" stroke="{shade(MUTED, -0.3)}"/>')
    out.append(label(ox + w - 42, oy + 36, "carbon", "middle", 11, shade(MUTED, -0.6), "bold"))
    out.append(label(ox + w - 42, oy + 51, "filter", "middle", 11, shade(MUTED, -0.6), "bold"))
    out.append(label(ox + w / 2, oy - 10, "rear", "middle", 11, MUTED))
    out.append(label(ox + w / 2, oy + h + 18, "front door", "middle", 11, MUTED))
    if mode == "cool":
        out.append(arrow(ox - 50, oy + 40, ox + 8, oy + 40, COOL, 2))
        out.append(label(ox - 46, oy + 22, "outside air", "middle", 12, COOL, "bold"))
        out.append(f'<path d="M {ox + 60} {oy + 66} C {ox + 80} {oy + 110}, {ox + 120} {oy + 108}, {ox + 150} {oy + 110}" fill="none" stroke="{COOL}" stroke-width="3"/>')
        out.append(arrow(ox + 140, oy + 109, ox + 152, oy + 111, COOL, 2))
        out.append(f'<path d="M {ox + 240} {oy + 113} C {ox + 250} {oy + 80}, {ox + 220} {oy + 40}, {ox + 200} {oy + 6}" fill="none" stroke="{WARM}" stroke-width="3"/>')
        out.append(arrow(ox + 202, oy + 10, ox + 200, oy - 22, WARM, 2))
        out.append(label(ox + 212, oy - 12, "out the rear vents", "start", 12, WARM, "bold"))
    else:
        out.append(f'<line x1="{ox - 46}" y1="{oy + 40}" x2="{ox + 2}" y2="{oy + 40}" stroke="{MUTED}" stroke-width="3" stroke-dasharray="5 5"/>')
        out.append(f'<line x1="{ox - 30}" y1="{oy + 28}" x2="{ox - 14}" y2="{oy + 52}" stroke="{RED}" stroke-width="3"/>')
        out.append(f'<line x1="{ox - 14}" y1="{oy + 28}" x2="{ox - 30}" y2="{oy + 52}" stroke="{RED}" stroke-width="3"/>')
        out.append(label(ox - 22, oy + 74, "intake", "middle", 12, MUTED, "bold"))
        out.append(label(ox - 22, oy + 89, "closed", "middle", 12, MUTED, "bold"))
        loop = (f"M {ox + 74} {oy + 50} C {ox + 140} {oy + 70}, {ox + 200} {oy + 70}, {ox + w - 76} {oy + 50} "
                f"M {ox + w - 50} {oy + 64} C {ox + w - 40} {oy + 140}, {ox + 270} {oy + 185}, {ox + 160} {oy + 185} "
                f"C {ox + 60} {oy + 185}, {ox + 30} {oy + 140}, {ox + 40} {oy + 66}")
        out.append(f'<path d="{loop}" fill="none" stroke="{WARM}" stroke-width="3"/>')
        out.append(arrow(ox + w - 100, oy + 56, ox + w - 78, oy + 50, WARM, 2))
        out.append(arrow(ox + 42, oy + 84, ox + 40, oy + 66, WARM, 2))
    return "\n".join(out)


def airflow() -> str:
    w, h = 900, 400
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "The P2S's two air modes: draw cool air in, or keep warm air in", "middle", 17, weight="bold"))
    p.append(label(270, 86, "Cooling mode: PLA, PETG", "middle", 14, shade(COOL, -0.3), "bold"))
    p.append(label(700, 86, "Heating mode: ABS, ASA, PC, nylon", "middle", 14, shade(WARM, -0.3), "bold"))
    p.append(chamber(110, 150, "cool"))
    p.append(chamber(540, 150, "heat"))
    return svg(w, h, "\n".join(p), "Two schematic top views of a P2S. In cooling mode, for PLA and PETG, the intake "
               "unit draws outside air into the chamber, across the bed, and the warm air leaves through the rear "
               "vents. In heating mode, for ABS, ASA, PC and nylon, the intake is closed and the chamber air circulates "
               "through the activated-carbon filter at the rear right and back, while the bed and hotend warm it.")


def softening() -> str:
    w, h = 900, 400
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "The chamber that helps ABS can soften PLA before it reaches the nozzle", "middle", 17, weight="bold"))
    x0, x1, t0, t1 = 120, 820, 20, 90
    X = lambda t: x0 + (x1 - x0) * (t - t0) / (t1 - t0)
    ya = 300
    p.append(f'<line x1="{x0}" y1="{ya}" x2="{x1}" y2="{ya}" stroke="{FRAME}" stroke-width="2"/>')
    for t in range(20, 91, 10):
        p.append(f'<line x1="{X(t):.0f}" y1="{ya}" x2="{X(t):.0f}" y2="{ya + 8}" stroke="{FRAME}" stroke-width="2"/>')
        p.append(label(X(t), ya + 26, f"{t} °C", "middle", 12, MUTED))
    bands = ((45, 60, 100, AMBER, "chamber Bambu gives for ABS, ASA, PC: 45–60 °C"),
             (30, 60, 160, PLA, "PLA, PVA, TPU soften below 60 °C"),
             (60, 80, 220, PETG, "PETG softens at 60–80 °C"))
    p.append(f'<defs><linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{shade(PLA, 0.45)}" stop-opacity="0"/>'
             f'<stop offset="0.75" stop-color="{shade(PLA, 0.45)}"/></linearGradient></defs>')
    for a, b, y, col, txt in bands:
        if col == PLA:
            p.append(f'<rect x="{X(a):.0f}" y="{y}" width="{X(b) - X(a):.0f}" height="38" rx="5" fill="url(#fade)"/>')
            p.append(f'<line x1="{X(b):.0f}" y1="{y}" x2="{X(b):.0f}" y2="{y + 38}" stroke="{shade(col, -0.3)}" stroke-width="2"/>')
        else:
            p.append(f'<rect x="{X(a):.0f}" y="{y}" width="{X(b) - X(a):.0f}" height="38" rx="5" fill="{shade(col, 0.45)}" stroke="{shade(col, -0.3)}"/>')
        p.append(label(X(b) + 10 if b < 70 else X(a) - 10, y + 24, txt, "start" if b < 70 else "end", 13, shade(col, -0.5), "bold"))
    p.append(f'<line x1="{X(45):.0f}" y1="90" x2="{X(45):.0f}" y2="{ya}" stroke="{RED}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    p.append(f'<line x1="{X(60):.0f}" y1="90" x2="{X(60):.0f}" y2="{ya}" stroke="{RED}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    p.append(label(450, 365, "Bambu: for PLA with the bed above 45 °C, or PETG above 60 °C, open the door or lift off the top glass.", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "A temperature scale from 20 to 90 degrees Celsius. The chamber temperature Bambu "
               "gives for ABS, ASA and PC, 45 to 60 degrees, overlaps the range where PLA, PVA and TPU soften, below 60 "
               "degrees; PETG softens at 60 to 80. Bambu's advice: for PLA with the bed above 45 degrees, or PETG above "
               "60, open the door or remove the top glass.")


if __name__ == "__main__":
    render("enclosed_printers", {"airflow.svg": airflow, "softening.svg": softening})
