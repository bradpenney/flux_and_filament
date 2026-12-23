"""Figures for printing/troubleshooting.md.

    python3 illustrations/printing/troubleshooting.py

symptoms.svg: four failures as they look, each with the first cause Bambu's print-quality pages list
(Stringing and Oozing; Under-Extrusion; Interlayer Cracking; Spaghetti).

path.svg: the filament's path from spool to plate, with the faults Bambu's Under-Extrusion and Nozzle
Clogging pages place along it.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PLA, arrow, label, render  # noqa: E402
from style3d import MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

ABS = "#d69e2e"
PLATE = "#5a6470"


def symptoms() -> str:
    w, h = 900, 400
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Four failures, and the first thing to check", "middle", 17, weight="bold"))
    cols = (120, 340, 560, 780)
    base = 270
    for cx in cols:
        p.append(f'<rect x="{cx - 95}" y="{base}" width="190" height="8" fill="{PLATE}"/>')
    # 1 strings between two towers
    cx = cols[0]
    for x in (cx - 70, cx + 40):
        p.append(f'<rect x="{x}" y="{base - 120}" width="30" height="120" fill="{PLA}" stroke="{shade(PLA, -0.4)}"/>')
    for y in (175, 200, 222, 240):
        p.append(f'<path d="M {cx - 40},{y} q 40,{12 + y % 7} 80,{y % 5}" fill="none" stroke="{PLA}" stroke-width="1.3"/>')
    # 2 under-extrusion: a wall with sparse, gappy lines
    cx = cols[1]
    for i, y in enumerate(range(base - 8, base - 130, -10)):
        gaps = [(cx - 80, cx - 30), (cx - 22, cx + 34), (cx + 44, cx + 80)] if i % 2 else [(cx - 80, cx + 6), (cx + 16, cx + 80)]
        for a, b in gaps:
            p.append(f'<rect x="{a}" y="{y}" width="{b - a}" height="6" rx="3" fill="{PLA}" stroke="{shade(PLA, -0.4)}" stroke-width="0.8"/>')
    # 3 interlayer crack in an ABS box
    cx = cols[2]
    p.append(f'<rect x="{cx - 70}" y="{base - 120}" width="140" height="120" fill="{ABS}" stroke="{shade(ABS, -0.4)}"/>')
    for y in range(base - 112, base, 8):
        p.append(f'<line x1="{cx - 70}" y1="{y}" x2="{cx + 70}" y2="{y}" stroke="{shade(ABS, -0.25)}"/>')
    p.append(f'<path d="M {cx - 70},{base - 72} L {cx - 20},{base - 70} L {cx + 10},{base - 73} L {cx + 70},{base - 71} L {cx + 70},{base - 68} L {cx - 70},{base - 66} Z" fill="#2d3748"/>')
    # 4 spaghetti: a toppled part and a nest of filament
    cx = cols[3]
    p.append(f'<rect x="{cx - 80}" y="{base - 30}" width="80" height="30" fill="{PLA}" stroke="{shade(PLA, -0.4)}" transform="rotate(-8 {cx - 40} {base})"/>')
    nest = "M {0},{1} ".format(cx + 10, base - 20) + " ".join(
        f"q {(-1) ** i * (18 + i * 3)},{-14 - (i % 3) * 6} {(-1) ** (i + 1) * 9 + 6},{-10 + (i % 4) * 3}" for i in range(12))
    p.append(f'<path d="{nest}" fill="none" stroke="{PLA}" stroke-width="2"/>')
    names = ("Stringing", "Under-extrusion", "Cracks between layers", "Spaghetti")
    first = (("dry the filament;", "then retraction and temperature"),
             ("is the path clear?", "then speed, flow, pressure advance"),
             ("ABS, ASA, PC: slower walls,", "less fan, a warmer bed"),
             ("when did it start?", "first layer, or partway up"))
    for cx, n, (a, b) in zip(cols, names, first):
        p.append(label(cx, base + 34, n, "middle", 15, weight="bold"))
        p.append(label(cx, base + 56, a, "middle", 13, shade(RED, -0.45), "bold"))
        p.append(label(cx, base + 74, b, "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "Four failed prints and the first thing to check for each. Stringing, fine strands "
               "between two towers: dry the filament, then look at retraction and temperature. Under-extrusion, a wall of "
               "sparse, gappy lines: check the filament path is clear, then speed, flow and pressure advance. Cracks between "
               "layers in an ABS box: for ABS, ASA and PC, slower walls, less fan, a warmer bed. Spaghetti, a toppled part "
               "and a nest of filament: work out whether it started at the first layer or partway up.")


def path() -> str:
    w, h = 900, 460
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Along the filament's path: where each fault lives", "middle", 17, weight="bold"))
    y = 200
    stations = [(110, "spool"), (300, "PTFE tube"), (480, "extruder gears"), (640, "hotend and nozzle"), (800, "plate")]
    # spool
    p.append(f'<circle cx="110" cy="{y}" r="52" fill="{shade(PLA, 0.2)}" stroke="{shade(PLA, -0.4)}" stroke-width="2"/>')
    p.append(f'<circle cx="110" cy="{y}" r="16" fill="#e2e8f0" stroke="{MUTED}"/>')
    # tube
    p.append(f'<path d="M 162,{y} C 230,{y - 40} 360,{y - 40} 440,{y}" fill="none" stroke="#cbd5e0" stroke-width="12"/>')
    p.append(f'<path d="M 162,{y} C 230,{y - 40} 360,{y - 40} 440,{y}" fill="none" stroke="{PLA}" stroke-width="4"/>')
    # gears
    for gy in (y - 20, y + 20):
        p.append(f'<circle cx="480" cy="{gy}" r="17" fill="#a0aec0" stroke="#4a5568" stroke-width="2" stroke-dasharray="4 3"/>')
    p.append(f'<line x1="440" y1="{y}" x2="600" y2="{y}" stroke="{PLA}" stroke-width="4"/>')
    # hotend
    p.append(f'<rect x="600" y="{y - 30}" width="80" height="60" rx="4" fill="#8a96a3" stroke="#4a5568"/>')
    p.append(f'<path d="M 680,{y - 12} L 712,{y} L 680,{y + 12} Z" fill="#718096"/>')
    # plate
    p.append(f'<rect x="760" y="{y - 60}" width="12" height="120" fill="{PLATE}"/>')
    p.append(f'<line x1="712" y1="{y}" x2="760" y2="{y}" stroke="{PLA}" stroke-width="3" stroke-dasharray="4 3"/>')
    for x, n in stations:
        p.append(label(x, y + 84, n, "middle", 14, weight="bold"))
    faults = [
        (110, ("tangled or", "won't turn freely")),
        (300, ("kinked, worn, or", "debris inside")),
        (480, ("worn or jammed gears;", "very soft TPU or warm PLA", "flattened and stuck")),
        (640, ("too cold or too fast", "to melt; fibre or", "debris in the nozzle")),
        (800, ("dirty, or the wrong", "plate in the slicer")),
    ]
    for x, lines in faults:
        for i, s in enumerate(lines):
            p.append(label(x, y + 110 + 18 * i, s, "middle", 13, shade(RED, -0.4) if i == 0 else MUTED, "bold" if i == 0 else "normal"))
    p.append(arrow(200, 96, 700, 96, MUTED))
    p.append(label(450, 86, "the filament travels from spool to plate", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "The filament's path from spool to plate, with the faults Bambu's troubleshooting pages "
               "place along it. Spool: tangled or not turning freely. PTFE tube: kinked, worn, or debris inside. Extruder "
               "gears: worn or jammed, or very soft TPU or warm PLA flattened and stuck. Hotend and nozzle: too cold or too fast "
               "to melt, or fibre or debris in the nozzle. Plate: dirty, or the wrong plate chosen in the slicer.")


if __name__ == "__main__":
    render("troubleshooting", {"symptoms.svg": symptoms, "path.svg": path})
