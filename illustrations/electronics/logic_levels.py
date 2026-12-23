"""Figures for electronics/logic_levels.md.

    python3 illustrations/electronics/logic_levels.py

levels.svg: one ESP32 output at 3.3 V against two 5 V inputs. ESP32 (Espressif datasheet, table 5-3, VDD 3.3 V):
VOH >= 0.8 x VDD = 2.64 V, VOL <= 0.1 x VDD = 0.33 V. ATmega328P at 5 V (Microchip DS40002061B, table 30-1):
VIL <= 0.3 x VCC = 1.5 V, VIH >= 0.6 x VCC = 3.0 V, pin maximum VCC + 0.5 = 5.5 V. 74AHCT125 at 5 V (TI SCLS264):
VIL <= 0.8 V, VIH >= 2.0 V, input maximum 5.5 V.

clamp.svg: an input's two protection diodes (Wikipedia, CMOS: input protection; Microchip DS41285A tips 10-11).
A 5 V output drives a 3.3 V input; above the 3.3 V rail plus a diode drop, the upper diode conducts and the current
flows into the 3.3 V rail, which can lift a lightly loaded rail above 3.3 V (tip 11).

shifter.svg: the one-MOSFET bidirectional shifter of Philips AN97055, with the BSS138 (onsemi: VGS(th) 0.8-1.5 V).
Gate to the low supply, source to the low side, drain to the high side, a pull-up on each side. The three states are
AN97055's: nobody pulls (VGS = 0, off, both sides pulled up); the 3.3 V side pulls low (VGS = 3.3 V, on, high side
pulled low through it); the 5 V side pulls low (the drain-substrate diode pulls the source down until VGS passes the
threshold, then the MOSFET turns on).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ELEC, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

INK = "#1a202c"
WIRE = "#4a5568"
BLUE = "#3182ce"


def W(x1, y1, x2, y2, col=WIRE, w=2.5):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'


def dot(x, y):
    return f'<circle cx="{x}" cy="{y}" r="4.5" fill="{WIRE}"/>'


def resistor(x, y1, y2, name, side="end"):
    """A vertical zig-zag resistor between y1 (top) and y2 (bottom) at x."""
    lead = (y2 - y1) * 0.25
    zs = [(x, y1 + lead)]
    n = 6
    step = (y2 - y1 - 2 * lead) / n
    for i in range(n):
        zs.append((x + (9 if i % 2 == 0 else -9), y1 + lead + step * (i + 0.5)))
    zs.append((x, y2 - lead))
    pts = " ".join(f"{a:.1f},{b:.1f}" for a, b in zs)
    tx = x - 16 if side == "end" else x + 16
    return (W(x, y1, x, y1 + lead) + f'<polyline points="{pts}" fill="none" stroke="{WIRE}" stroke-width="2.5" stroke-linejoin="round"/>'
            + W(x, y2 - lead, x, y2) + label(tx, (y1 + y2) / 2 + 5, name, side, 13, INK, "bold"))


def supply(x, y, name):
    return W(x - 16, y, x + 16, y, w=3) + label(x, y - 10, name, "middle", 13, INK, "bold")


def diode_v(x, y_an, y_ca, col=WIRE):
    """A vertical diode, anode at y_an, cathode at y_ca (either direction)."""
    up = y_ca < y_an
    mid = (y_an + y_ca) / 2
    s = -1 if up else 1
    tri = f'<polygon points="{x - 11},{mid - 9 * s} {x + 11},{mid - 9 * s} {x},{mid + 9 * s}" fill="{col}"/>'
    return W(x, y_an, x, mid - 9 * s, col) + tri + W(x - 11, mid + 9 * s, x + 11, mid + 9 * s, col, 3) + W(x, mid + 9 * s, x, y_ca, col)


def levels() -> str:
    w, h = 900, 520
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Where a 3.3 V HIGH lands on two 5 V inputs", "middle", 17, weight="bold"))
    y0, k = 450, 60  # px per volt
    Y = lambda v: y0 - v * k
    for v in range(0, 6):
        p.append(W(70, Y(v), 700, Y(v), shade(MUTED, 0.6), 1))
        p.append(label(60, Y(v) + 4, f"{v} V", "end", 11, MUTED))
    cols = [
        (140, "ESP32 output", "3.3 V supply", [(0, 0.33, GREEN, "LOW: 0.33 V or less"), (0.33, 2.64, None, ""),
                                                 (2.64, 3.3, GREEN, "HIGH: 2.64 V or more")]),
        (380, "Uno input", "ATmega328P at 5 V", [(0, 1.5, BLUE, "reads LOW"), (1.5, 3.0, RED, "not guaranteed"),
                                                (3.0, 5.5, BLUE, "reads HIGH")]),
        (600, "74AHCT125 input", "a buffer at 5 V", [(0, 0.8, BLUE, "reads LOW"), (0.8, 2.0, RED, "not guaranteed"),
                                                     (2.0, 5.5, BLUE, "reads HIGH")]),
    ]
    for x, name, sub, bands in cols:
        p.append(label(x, 76, name, "middle", 14, INK, "bold"))
        p.append(label(x, 94, sub, "middle", 12, MUTED))
        for a, b, col, text in bands:
            if col is None:
                p.append(f'<rect x="{x - 64}" y="{Y(b):.1f}" width="128" height="{(b - a) * k:.1f}" fill="none" stroke="{MUTED}" stroke-dasharray="4 4"/>')
                continue
            p.append(f'<rect x="{x - 64}" y="{Y(b):.1f}" width="128" height="{(b - a) * k:.1f}" fill="{shade(col, 0.55)}" stroke="{WIRE}"/>')
            if text:
                p.append(label(x, (Y(a) + Y(b)) / 2 + 4, text, "middle", 11, INK, "bold"))
    # the ESP32's guaranteed HIGH, carried across
    for v, txt in ((2.64, "2.64 V guaranteed"), (3.3, "3.3 V lightly loaded")):
        p.append(W(190, Y(v), 670, Y(v), AMBER, 2).replace('stroke-linecap="round"', 'stroke-dasharray="7 5"'))
        p.append(label(680, Y(v) + 4, txt, "start", 12, shade(AMBER, -0.45), "bold"))
    p.append(label(450, 482, "Into the Uno, 2.64 V sits in the band that isn't guaranteed; into the 74AHCT125 it clears 2.0 V by 0.64 V.", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "Three voltage columns from 0 to 5.5 volts. An ESP32 output on a 3.3 volt supply "
               "guarantees a LOW of 0.33 volts or less and a HIGH of 2.64 volts or more. An Arduino Uno input, the "
               "ATmega328P at 5 volts, reads LOW below 1.5 volts and HIGH above 3.0 volts, with the band between not "
               "guaranteed. A 74AHCT125 buffer input at 5 volts reads LOW below 0.8 volts and HIGH above 2.0 volts. "
               "The ESP32's guaranteed 2.64 volt HIGH falls in the Uno's unguaranteed band, and clears the "
               "74AHCT125's threshold by 0.64 volts.")


def clamp() -> str:
    w, h = 900, 400
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Where the extra voltage goes: through the clamp diode into the 3.3 V rail", "middle", 17, weight="bold"))
    # 5 V driver
    p.append(f'<rect x="60" y="150" width="150" height="110" rx="8" fill="{shade(BLUE, 0.6)}" stroke="{WIRE}" stroke-width="2"/>')
    p.append(label(135, 190, "5 V output", "middle", 14, INK, "bold"))
    p.append(label(135, 212, "driving HIGH", "middle", 12, INK))
    p.append(label(135, 232, "about 5 V", "middle", 12, INK))
    # 3.3 V chip outline
    p.append(f'<rect x="380" y="85" width="440" height="270" rx="10" fill="{shade(ELEC, 0.82)}" stroke="{WIRE}" stroke-width="2" stroke-dasharray="6 4"/>')
    p.append(label(396, 110, "3.3 V chip", "start", 14, INK, "bold"))
    pin_x, pin_y = 470, 205
    p.append(W(210, pin_y, pin_x, pin_y))
    p.append(f'<rect x="{pin_x - 8}" y="{pin_y - 8}" width="16" height="16" fill="{shade(AMBER, 0.4)}" stroke="{WIRE}"/>')
    p.append(label(pin_x, pin_y + 30, "input pin", "middle", 12, INK, "bold"))
    node = 560
    p.append(W(pin_x + 8, pin_y, 690, pin_y))
    p.append(label(700, pin_y + 4, "to the logic", "start", 12, MUTED))
    p.append(dot(node, pin_y))
    # upper diode: anode at node, cathode at rail
    rail = 135
    p.append(diode_v(node, pin_y, rail, RED))
    p.append(W(node, rail, 690, rail, RED, 3))
    p.append(label(700, rail + 4, "3.3 V rail", "start", 13, shade(RED, -0.4), "bold"))
    # lower diode: anode at ground, cathode at node
    gnd = 300
    p.append(diode_v(node, gnd, pin_y))
    p.append(W(node - 16, gnd, node + 16, gnd, w=3))
    p.append(label(node, gnd + 22, "ground", "middle", 12, MUTED))
    p.append(label(node + 22, 172, "upper clamp diode", "start", 12, shade(RED, -0.4), "bold"))
    p.append(label(node + 22, 258, "lower clamp diode", "start", 12, MUTED, "bold"))
    # current path arrows
    p.append(f'<path d="M 230 189 L 530 189 L 530 121 L 680 121" fill="none" stroke="{AMBER}" stroke-width="3" marker-end="url(#arrow)"/>')
    p.append(label(300, 179, "current", "middle", 12, shade(AMBER, -0.45), "bold"))
    p.append(label(450, 378, "Above 3.3 V plus one diode drop, the upper diode conducts. The current flows into the 3.3 V rail, and can lift it.", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "A 5 volt output drives the input pin of a 3.3 volt chip. Inside the chip, the pin "
               "has two protection diodes: one up to the 3.3 volt rail and one down from ground. When the pin is "
               "pushed above 3.3 volts plus one diode drop, the upper diode conducts, and current flows from the 5 "
               "volt output through the pin into the 3.3 volt rail, where it can lift the rail's voltage.")


def shifter() -> str:
    w, h = 900, 520
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "One MOSFET, two pull-ups: a two-way shifter for open-drain lines", "middle", 17, weight="bold"))
    line_y = 210
    s_x, d_x = 400, 500          # source and drain contacts
    ch_y = line_y + 30           # channel (horizontal), below the signal line
    g_y = ch_y + 12              # gate plate
    # low side
    p.append(W(90, line_y, s_x, line_y))
    p.append(label(90, line_y - 12, "3.3 V side", "start", 14, INK, "bold"))
    p.append(label(90, line_y + 22, "to the 3.3 V device", "start", 12, MUTED))
    p.append(dot(230, line_y))
    p.append(resistor(230, 100, line_y, "Rp"))
    p.append(supply(230, 100, "3.3 V"))
    # high side
    p.append(W(d_x, line_y, 810, line_y))
    p.append(label(810, line_y - 12, "5 V side", "end", 14, INK, "bold"))
    p.append(label(810, line_y + 22, "to the 5 V device", "end", 12, MUTED))
    p.append(dot(670, line_y))
    p.append(resistor(670, 100, line_y, "Rp", "start"))
    p.append(supply(670, 100, "5 V"))
    # MOSFET, drawn on its side: source left, drain right, gate below
    p.append(W(s_x, line_y, s_x, ch_y))
    p.append(W(d_x, line_y, d_x, ch_y))
    for a, b in ((s_x - 4, s_x + 26), (435, 465), (d_x - 26, d_x + 4)):
        p.append(W(a, ch_y, b, ch_y, INK, 4))
    p.append(W(s_x - 4, g_y, d_x + 4, g_y, INK, 3))
    p.append(W(450, g_y, 450, 330))
    p.append(W(436, 330, 464, 330, w=3))
    p.append(label(450, 350, "gate to 3.3 V", "middle", 13, INK, "bold"))
    # body tie: centre of channel up to the source line, arrow into the channel (N-channel)
    p.append(W(450, ch_y, 450, ch_y - 18) + W(450, ch_y - 18, s_x, ch_y - 18))
    p.append(f'<polygon points="444,{ch_y - 9} 456,{ch_y - 9} 450,{ch_y - 1}" fill="{INK}"/>')
    p.append(label(450, ch_y - 26, "BSS138", "middle", 12, INK, "bold"))
    # body diode, drawn above the line between source and drain: anode at the source, cathode at the drain
    by = 160
    p.append(W(s_x, line_y, s_x, by, shade(WIRE, 0.4), 1.6) + W(d_x, line_y, d_x, by, shade(WIRE, 0.4), 1.6))
    p.append(W(s_x, by, 440, by, shade(WIRE, 0.4), 1.6) + W(460, by, d_x, by, shade(WIRE, 0.4), 1.6))
    p.append(f'<polygon points="440,{by - 9} 440,{by + 9} 457,{by}" fill="{shade(WIRE, 0.4)}"/>' + W(459, by - 9, 459, by + 9, shade(WIRE, 0.4), 2.5))
    p.append(label(450, by - 16, "body diode (inside the MOSFET)", "middle", 11, MUTED))
    p.append(label(s_x - 8, ch_y - 6, "source", "end", 11, MUTED))
    p.append(label(d_x + 8, ch_y - 6, "drain", "start", 11, MUTED))
    # state table
    rows = [("Nobody pulls LOW", "gate and source both at 3.3 V: off", "3.3 V", "5 V"),
            ("3.3 V side pulls LOW", "source at 0 V, gate at 3.3 V: on", "LOW", "LOW, through the MOSFET"),
            ("5 V side pulls LOW", "body diode pulls the source down, then on", "LOW", "LOW")]
    ty = 385
    heads = [(40, "Who pulls the line LOW"), (240, "The MOSFET"), (580, "3.3 V side"), (700, "5 V side")]
    for x, t in heads:
        p.append(label(x, ty, t, "start", 12, MUTED, "bold"))
    for i, row in enumerate(rows):
        y = ty + 26 + i * 26
        for (x, _), t in zip(heads, row):
            p.append(label(x, y, t, "start", 12, INK, "bold" if x == 40 else "normal"))
    return svg(w, h, "\n".join(p), "A bidirectional level shifter. A 3.3 volt side and a 5 volt side each have a "
               "pull-up resistor to their own supply. Between them is an N-channel MOSFET, a BSS138: source to the "
               "3.3 volt side, drain to the 5 volt side, gate to 3.3 volts, with its body diode from source to "
               "drain. When nobody pulls the line low, the gate and source are both at 3.3 volts, the MOSFET is off, "
               "and each side sits at its own supply. When the 3.3 volt side pulls low, the MOSFET turns on and "
               "pulls the 5 volt side low too. When the 5 volt side pulls low, the body diode pulls the source down "
               "until the MOSFET turns on, and both sides go low.")


if __name__ == "__main__":
    render("logic_levels", {"levels.svg": levels, "clamp.svg": clamp, "shifter.svg": shifter})
