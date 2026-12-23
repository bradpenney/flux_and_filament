"""Figures for printing/engineering_filaments.md.

    python3 illustrations/printing/engineering_filaments.py

heat.svg: heat deflection (ISO 75, 1.8 MPa) to Vicat softening (ISO 306), from Bambu's technical data
sheets: PLA Basic 54-57, PETG HF 62-70 (both as in filament_materials), ABS 84-94, ASA 92-106, PC 117-119.
The 69 degree dashboard line is the one Filament Materials draws.

enclosure.svg: Bambu's warping guide (Printed Model Warping): on an open-frame printer the air around the part
is room temperature, layers cool fast and the stress lifts the corners; an enclosure keeps the air warm.
Chamber 45 to 60 degrees: the ABS, ASA and PC data sheets.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PETG, PLA, label, render  # noqa: E402
from style3d import AMBER, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

ABS, ASA, PC = "#d69e2e", "#dd6b20", "#718096"
ROWS = [("PLA Basic", PLA, 54, 57), ("PETG HF", PETG, 62, 70), ("ABS", ABS, 84, 94), ("ASA", ASA, 92, 106), ("PC", PC, 117, 119)]
T0, T1, X0, X1 = 40, 130, 190, 840


def tx(t):
    return X0 + (X1 - X0) * (t - T0) / (T1 - T0)


def heat() -> str:
    w, h = 900, 416
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Where each plastic starts to soften", "middle", 17, weight="bold"))
    top, step = 90, 50
    bottom = top + step * len(ROWS)
    p.append(f'<line x1="{tx(69):.1f}" y1="{top - 16}" x2="{tx(69):.1f}" y2="{bottom}" stroke="{RED}" stroke-width="1.8" stroke-dasharray="6 4"/>')
    p.append(label(tx(69) + 6, top - 4, "a car dashboard in the sun: 69 °C", "start", 12, shade(RED, -0.45), "bold"))
    for i, (name, c, hdt, vicat) in enumerate(ROWS):
        y = top + step * i + 22
        p.append(label(X0 - 14, y + 5, name, "end", 14, weight="bold"))
        p.append(f'<rect x="{tx(hdt):.1f}" y="{y - 9}" width="{max(tx(vicat) - tx(hdt), 6):.1f}" height="18" rx="4" fill="{c}" stroke="{shade(c, -0.4)}"/>')
        p.append(label(tx(vicat) + 10, y + 5, f"{hdt} to {vicat} °C", "start", 13))
    ya = bottom + 6
    for t in range(40, 131, 10):
        p.append(f'<line x1="{tx(t):.1f}" y1="{ya}" x2="{tx(t):.1f}" y2="{ya + 6}" stroke="{MUTED}"/>')
        p.append(label(tx(t), ya + 22, f"{t}", "middle", 12, MUTED))
    p.append(label(450, ya + 46, "°C: each bar runs from heat deflection (1.8 MPa load) to Vicat softening, from Bambu's datasheets", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "Softening ranges from Bambu's datasheets, each from heat deflection temperature under "
               "the 1.8 megapascal load to Vicat softening temperature. PLA Basic 54 to 57 degrees Celsius, PETG HF 62 to 70, "
               "ABS 84 to 94, ASA 92 to 106, PC 117 to 119. A dashed line at 69 degrees marks a car dashboard in the sun: PLA "
               "and PETG sit at or below it, ABS, ASA and PC well above.")


def part(x, base, lifted, colour):
    """A long flat print; lifted corners curl up at both ends."""
    w, t = 240, 26
    if not lifted:
        return f'<rect x="{x}" y="{base - t}" width="{w}" height="{t}" fill="{colour}" stroke="{shade(colour, -0.4)}"/>'
    c = 14
    return (f'<path d="M {x},{base - c} Q {x + 40},{base} {x + 70},{base} L {x + w - 70},{base} Q {x + w - 40},{base} {x + w},{base - c} '
            f'L {x + w},{base - c - t} Q {x + w - 40},{base - t} {x + w - 70},{base - t} L {x + 70},{base - t} '
            f'Q {x + 40},{base - t} {x},{base - c - t} Z" fill="{colour}" stroke="{shade(colour, -0.4)}"/>')


def enclosure() -> str:
    w, h = 900, 430
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "ABS on an open printer, and in an enclosure", "middle", 17, weight="bold"))
    plate = "#5a6470"
    # open frame
    p.append(label(225, 84, "Open frame: room-temperature air", "middle", 15, weight="bold"))
    p.append(f'<rect x="85" y="300" width="280" height="10" fill="{plate}"/>')
    p.append(part(105, 300, True, ABS))
    for y in (200, 230, 260):
        p.append(f'<path d="M 36,{y} q 14,-8 28,0 t 28,0" fill="none" stroke="#4299e1" stroke-width="2.4"/>')
    p.append(label(225, 170, "cool air takes the heat", "middle", 13, MUTED))
    p.append(label(225, 188, "out of each new layer fast", "middle", 13, MUTED))
    p.append(label(225, 340, "the layers shrink as they cool,", "middle", 13, shade(RED, -0.45), "bold"))
    p.append(label(225, 358, "and the stress lifts the corners", "middle", 13, shade(RED, -0.45), "bold"))
    # enclosed
    ex = 470
    p.append(f'<rect x="{ex}" y="70" width="380" height="300" rx="8" fill="{shade(AMBER, 0.75)}" fill-opacity="0.6" stroke="{MUTED}" stroke-width="2"/>')
    p.append(label(ex + 190, 100, "Enclosed: the chamber stays warm", "middle", 15, weight="bold"))
    p.append(f'<rect x="{ex + 50}" y="300" width="280" height="10" fill="{plate}"/>')
    p.append(part(ex + 70, 300, False, ABS))
    p.append(label(ex + 190, 160, "45 to 60 °C around the part", "middle", 14, shade(AMBER, -0.5), "bold"))
    p.append(label(ex + 190, 180, "(the datasheets' chamber temperature)", "middle", 13, MUTED))
    p.append(label(ex + 190, 340, "layers cool slowly together; the part stays flat", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "Two printers with a long flat ABS part. On the open frame, room-temperature air takes "
               "the heat out of each new layer fast; the layers shrink as they cool, and the stress lifts the part's corners "
               "off the plate. In the enclosure the air around the part stays at 45 to 60 degrees Celsius, the chamber "
               "temperature the ABS, ASA and PC datasheets give, so the layers cool slowly together and the part stays flat.")


if __name__ == "__main__":
    render("engineering_filaments", {"heat.svg": heat, "enclosure.svg": enclosure})
