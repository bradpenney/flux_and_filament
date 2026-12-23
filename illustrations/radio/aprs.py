"""Figures for radio/aprs.md.

    python3 illustrations/radio/aprs.py

packet.svg: the position report from John Langner WB2OSZ's "Understanding APRS Packets" (section 2.1), split into
its fields as that document explains them: source W1KU-2, device identifier APDW16 (Dire Wolf 1.6), the digipeaters
W1MRA and N3LLO-3 (the * marks the one heard), the data type indicator ! (position, no timestamp, no messaging),
latitude 42 deg 20.00 min N, symbol table /, longitude 071 deg 38.00 min W, symbol - (a house), then the comment.

hops.svg: the path example from the same document (section 1.3.1): WB2OSZ sends WIDE1-1,WIDE2-2; N2GH uses up
WIDE1-1 and puts its call in; W2UB decrements WIDE2-2 to WIDE2-1 and inserts its call; WA2NRE uses the last hop.

network.svg: WB2OSZ's "What is APRS?": digipeaters extend range on one frequency; IGates forward packets to the
APRS Internet Service (APRS-IS); sites such as aprs.fi map it; messages can cross APRS-IS to another IGate and back
onto the air, with an acknowledgement.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import RADIO, arrow, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

INK = "#1a202c"
WIRE = "#4a5568"
MONO = "ui-monospace, 'DejaVu Sans Mono', monospace"
CW = 11.4  # px per character at 19 px monospace


def mono(x, y, s, size=19, fill=INK, weight="bold"):
    return (f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'xml:space="preserve">{s}</text>')


def fields(x, y, parts):
    """parts: (text, colour, label, level). Coloured chips with gaps; each label on its own row (level)."""
    out = []
    for text, col, name, level in parts:
        w = len(text) * CW
        out.append(f'<rect x="{x - 3:.1f}" y="{y - 22}" width="{w + 6:.1f}" height="32" rx="5" fill="{shade(col, 0.6)}" stroke="{col}"/>')
        out.append(mono(x, y, text.replace("&", "&amp;")))
        if name:
            ly = y + 36 + min(level, 2) * 22
            out.append(f'<line x1="{x + w / 2:.1f}" y1="{y + 10}" x2="{x + w / 2:.1f}" y2="{ly - 13}" stroke="{col}" stroke-width="1.5"/>')
            out.append(label(x + w / 2 - (6 if level == 3 else 0), ly, name, "start" if level == 3 else "middle", 12, shade(col, -0.45), "bold"))
        x += w + 18
    return out


def packet() -> str:
    w, h = 900, 420
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "One APRS position report, field by field", "middle", 17, weight="bold"))
    p.append(label(60, 92, "Addresses", "start", 14, MUTED, "bold"))
    p += fields(80, 130, [("W1KU-2", GREEN, "source: call sign, SSID 2", 0), (">", MUTED, "", 0),
                          ("APDW16", MUTED, "device: Dire Wolf 1.6", 1), (",", MUTED, "", 0),
                          ("W1MRA,N3LLO-3*", AMBER, "digipeaters; * = the one heard", 0), (":", MUTED, "", 0)])
    p.append(label(60, 218, "Information", "start", 14, MUTED, "bold"))
    p += fields(80, 266, [("!", RED, "position, no messaging", 3), ("4220.00N", RADIO, "42° 20.00′ N", 0), ("/", MUTED, "symbol table", 1),
                          ("07138.00W", RADIO, "71° 38.00′ W", 0), ("-", GREEN, "symbol: a house", 1),
                          ("PHG2020Northborough MA", MUTED, "comment", 0)])
    p.append(label(450, 398, "Example from WB2OSZ, Understanding APRS Packets. Degrees and minutes run together, as a GPS sends them.", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "An APRS position report split into fields. Addresses: the source W1KU-2, a call "
               "sign with SSID 2; APDW16, the device identifier for Dire Wolf version 1.6; and the digipeaters W1MRA "
               "and N3LLO-3, with an asterisk marking the one being heard. Information: an exclamation mark meaning a "
               "position without messaging; 4220.00N, 42 degrees 20 minutes north; a slash choosing the symbol "
               "table; 07138.00W, 71 degrees 38 minutes west; a hyphen, the house symbol; and a free-text comment.")


def hops() -> str:
    w, h = 900, 420
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "WIDE1-1,WIDE2-2: each digipeater uses up part of the path", "middle", 17, weight="bold"))
    stations = [("WB2OSZ", "sends", "WIDE1-1,WIDE2-2"),
                ("N2GH", "fill-in: uses WIDE1-1", "N2GH*,WIDE2-2"),
                ("W2UB", "wide: WIDE2-2 → WIDE2-1", "N2GH,W2UB*,WIDE2-1"),
                ("WA2NRE", "wide: last hop", "N2GH,W2UB,WA2NRE*")]
    xs = [120, 340, 560, 780]
    for i, ((call, role, path), x) in enumerate(zip(stations, xs)):
        y = 140
        if i:
            p.append(arrow(xs[i - 1] + 40, y, x - 40, y, RADIO, 2.6))
        col = GREEN if i == 0 else (AMBER if i == 1 else RADIO)
        p.append(f'<circle cx="{x}" cy="{y}" r="30" fill="{shade(col, 0.5)}" stroke="{shade(col, -0.2)}" stroke-width="2.5"/>')
        p.append(label(x, y + 5, call, "middle", 13, INK, "bold"))
        p.append(label(x, y + 52, role, "middle", 12, shade(col, -0.45), "bold"))
    # the path, line by line
    p.append(label(60, 236, "The path as each one sends it:", "start", 14, MUTED, "bold"))
    for i, (call, _, path) in enumerate(stations):
        y = 272 + i * 30
        p.append(label(150, y, call, "end", 13, INK, "bold"))
        p.append(mono(170, y, f"WB2OSZ&gt;APDW18,{path}:…", 16, INK, "normal"))
    p.append(label(450, 400, "From WB2OSZ, Understanding APRS Packets. With no hops left, nobody repeats it again.", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "Four stations in a row. WB2OSZ sends a packet with the path WIDE1-1,WIDE2-2. "
               "N2GH, a fill-in digipeater, uses up WIDE1-1 and puts its own call in its place, marked with an "
               "asterisk. W2UB, a wide-area digipeater, inserts its call and counts WIDE2-2 down to WIDE2-1. WA2NRE "
               "uses the last hop, leaving N2GH, W2UB, WA2NRE in the path and nothing left to repeat.")


def network() -> str:
    w, h = 900, 400
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "On the air, then across the internet", "middle", 17, weight="bold"))

    def node(x, y, name, sub, col, wd=150):
        return [f'<rect x="{x - wd / 2}" y="{y - 28}" width="{wd}" height="56" rx="10" fill="{shade(col, 0.55)}" stroke="{shade(col, -0.2)}" stroke-width="2"/>',
                label(x, y - 4, name, "middle", 14, INK, "bold"), label(x, y + 16, sub, "middle", 11, shade(col, -0.5))]
    # RF region left, RF region right, internet middle
    for x0, name in ((30, "one area, on 144.390 MHz"), (620, "another area")):
        p.append(f'<rect x="{x0}" y="70" width="250" height="300" rx="14" fill="{shade(RADIO, 0.8)}" stroke="{shade(RADIO, 0.3)}" stroke-dasharray="6 4"/>')
        p.append(label(x0 + 125, 92, name, "middle", 12, shade(RADIO, -0.4), "bold"))
    p += node(155, 140, "Your station", "position, message", GREEN)
    p += node(155, 240, "Digipeater", "repeats on the same frequency", AMBER, 200)
    p += node(155, 330, "IGate", "radio ↔ internet", RADIO)
    p += node(450, 240, "APRS-IS", "servers worldwide", MUTED, 160)
    p += node(450, 340, "aprs.fi", "maps, no radio needed", MUTED, 160)
    p += node(745, 330, "IGate", "internet ↔ radio", RADIO)
    p += node(745, 140, "Their station", "sends the ack back", GREEN)
    p.append(arrow(155, 168, 155, 210, RADIO, 2.4))
    p.append(arrow(155, 268, 155, 300, RADIO, 2.4))
    p.append(arrow(232, 330, 368, 250, MUTED, 2.4))
    p.append(arrow(450, 268, 450, 310, MUTED, 2.4))
    p.append(arrow(532, 250, 668, 325, MUTED, 2.4))
    p.append(arrow(745, 302, 745, 170, RADIO, 2.4))
    p.append(label(300, 280, "internet", "middle", 11, MUTED))
    return svg(w, h, "\n".join(p), "Two areas on the air and the internet between them. In one area, your station's "
               "packet goes through a digipeater, which repeats it on the same frequency, to an IGate, which passes "
               "it to the APRS Internet Service. Websites such as aprs.fi map that traffic without a radio. A message "
               "can travel on through APRS-IS to an IGate in another area and back onto the air to the station it's "
               "addressed to, which sends an acknowledgement back the same way.")


if __name__ == "__main__":
    render("aprs", {"packet.svg": packet, "hops.svg": hops, "network.svg": network})
