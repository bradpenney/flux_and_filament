"""Figures for radio/digital_modes.md.

    python3 illustrations/radio/digital_modes.py

widths.svg: four modes on one audio axis, to scale. SSB voice 2 to 3 kHz (Modulation article). RTTY 170 Hz
shift needing about 250 Hz of receiver (Wikipedia, Radioteletype), the next one 250 to 500 Hz away (ISED Basic
bank, B-003-015-007). PSK31 under 100 Hz apart, at least twenty in a voice channel (Wikipedia, PSK31). FT8 50 Hz
occupied bandwidth (WSJT-X 2.7.0 User Guide, 18.2.3).

packet.svg: an AX.25 frame's address field names the destination, the source and any digipeaters; a digipeater
repeats a frame that names it (Wikipedia, AX.25). ARQ: acknowledgements and timeouts (Wikipedia, ARQ).
"""
from __future__ import annotations

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import RADIO, arrow, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

X0, X1, F1 = 130, 850, 3000  # the axis: 0 to 3000 Hz across X0..X1


def fx(hz):
    return X0 + (X1 - X0) * hz / F1


def band(lo, hi, y, h, colour, opacity=1.0):
    return (f'<rect x="{fx(lo):.1f}" y="{y}" width="{fx(hi) - fx(lo):.1f}" height="{h}" rx="2" fill="{colour}" '
            f'fill-opacity="{opacity}" stroke="{shade(colour, -0.35)}" stroke-width="1"/>')


def widths() -> str:
    w, h = 900, 520
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "The width of one voice signal, four ways", "middle", 17, weight="bold"))
    rows = [(92, "SSB voice"), (188, "RTTY"), (284, "PSK31"), (380, "FT8")]
    for y, name in rows:
        p.append(label(X0 - 14, y + 26, name, "end", 14, weight="bold"))
        p.append(f'<line x1="{X0}" y1="{y + 44}" x2="{X1}" y2="{y + 44}" stroke="{MUTED}" stroke-width="1"/>')
    # SSB voice: one signal, 300 to 2700 Hz
    y = 92
    p.append(f'<path d="M {fx(300):.1f},{y + 44} L {fx(450):.1f},{y + 4} L {fx(2550):.1f},{y + 4} L {fx(2700):.1f},{y + 44} Z" '
             f'fill="{AMBER}" fill-opacity="0.55" stroke="{shade(AMBER, -0.4)}"/>')
    p.append(label(fx(1500), y + 30, "one SSB voice signal: 2 to 3 kHz", "middle", 13, shade(AMBER, -0.65), "bold"))
    # RTTY: two signals 400 Hz apart, each two tones 170 Hz apart in about 250 Hz
    y = 188
    for c in (900, 1300):
        p.append(band(c - 125, c + 125, y + 8, 36, RADIO, 0.25))
        for t in (c - 85, c + 85):
            p.append(f'<line x1="{fx(t):.1f}" y1="{y + 4}" x2="{fx(t):.1f}" y2="{y + 44}" stroke="{shade(RADIO, -0.3)}" stroke-width="3"/>')
    p.append(label(fx(1500), y + 22, "two tones 170 Hz apart, about 250 Hz of receiver;", "start", 13))
    p.append(label(fx(1500), y + 39, "the next RTTY signal 250 to 500 Hz away", "start", 13))
    # PSK31: twenty signals under 100 Hz apart
    y = 284
    for i in range(20):
        c = 500 + 95 * i
        p.append(band(c - 16, c + 16, y + 10, 34, GREEN, 0.8))
    p.append(label(fx(1400), y + 2, "under 100 Hz apart: at least twenty in one voice channel", "middle", 13))
    # FT8: 50 Hz each, dozens at once, with the gaps a real band has
    y = 380
    rnd = random.Random(7)
    f, n = 220, 0
    while f < 2900:
        if rnd.random() < 0.78:
            p.append(band(f, f + 50, y + 8, 36, RED, 0.75))
            n += 1
        f += 50 + rnd.choice((4, 6, 10, 25))
    p.append(label(fx(1500), y + 2, f"50 Hz each: {n} at once here", "middle", 13))
    # axis
    ya = 448
    for hz in range(0, F1 + 1, 500):
        p.append(f'<line x1="{fx(hz):.1f}" y1="{ya}" x2="{fx(hz):.1f}" y2="{ya + 6}" stroke="{MUTED}"/>')
        p.append(label(fx(hz), ya + 22, f"{hz:,}", "middle", 12, MUTED))
    p.append(label(450, ya + 44, "audio from the sound card, Hz: on upper sideband, added to the dial frequency", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "Four modes drawn to scale on one audio axis from 0 to 3,000 hertz. One SSB voice "
               "signal fills 2 to 3 kilohertz. In the same space, an RTTY signal is two tones 170 hertz apart needing about "
               "250 hertz of receiver, with the next RTTY signal 250 to 500 hertz away. PSK31 signals sit under 100 hertz "
               f"apart, at least twenty in one voice channel. FT8 signals are 50 hertz wide each, and {n} fit here at once.")


def station(x, y, name):
    return "\n".join([
        f'<rect x="{x - 34}" y="{y}" width="68" height="34" rx="5" fill="#4a5568" stroke="{shade("#4a5568", -0.4)}"/>',
        f'<line x1="{x + 20}" y1="{y}" x2="{x + 20}" y2="{y - 46}" stroke="#4a5568" stroke-width="3"/>',
        label(x, y + 58, name, "middle", 14, weight="bold"),
    ])


def packet() -> str:
    w, h = 900, 470
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "A packet relayed by a digipeater, and the acknowledgement back", "middle", 17, weight="bold"))
    # the frame
    fields = [("to B", 70), ("from A", 80), ("via D", 70), ("data", 150), ("check", 70)]
    x, y = 450 - sum(fw for _, fw in fields) / 2, 66
    for name, fw in fields:
        fill = shade(AMBER, 0.55) if name in ("to B", "from A", "via D") else "#e2e8f0"
        p.append(f'<rect x="{x}" y="{y}" width="{fw}" height="30" fill="{fill}" stroke="{MUTED}"/>')
        p.append(label(x + fw / 2, y + 20, name, "middle", 13, weight="bold"))
        x += fw
    p.append(label(450, 116, "every frame carries the call signs: who it's for, who sent it, which digipeater to use", "middle", 13, MUTED))
    # hill, digipeater, stations
    base = 380
    p.append(f'<path d="M 250,{base} Q 450,150 650,{base} Z" fill="#a3b18a" stroke="{shade("#a3b18a", -0.35)}"/>')
    p.append(station(450, 228, ""))
    p.append(label(434, 196, "D: digipeater", "end", 14, "#2d3748", "bold"))
    p.append(station(130, base - 34, "A"))
    p.append(station(770, base - 34, "B"))
    p.append(label(450, base - 30, "the hill blocks A from B", "middle", 13, shade("#a3b18a", -0.6)))
    # the packet out, and the ACK back
    p.append(arrow(170, 318, 404, 222))
    p.append(arrow(496, 222, 730, 318))
    p.append(label(250, 252, "1. A sends it", "end", 13, shade(AMBER, -0.45), "bold"))
    p.append(label(650, 252, "2. D repeats it", "start", 13, shade(AMBER, -0.45), "bold"))
    p.append(f'<line x1="718" y1="342" x2="500" y2="252" stroke="{GREEN}" stroke-width="2.4" stroke-dasharray="7 5" marker-end="url(#arrow)"/>')
    p.append(f'<line x1="400" y1="252" x2="182" y2="342" stroke="{GREEN}" stroke-width="2.4" stroke-dasharray="7 5" marker-end="url(#arrow)"/>')
    p.append(label(450, 408, "3. B's acknowledgement (ACK) comes back the same way, through D", "middle", 13, shade(GREEN, -0.45), "bold"))
    p.append(label(450, 436, "No ACK before the timeout: A sends the same packet again. That's automatic repeat request (ARQ).", "middle", 14, RED, "bold"))
    return svg(w, h, "\n".join(p), "A packet radio frame has fields for the destination B, the source A, the digipeater D "
               "to go through, the data, and a check. Station A can't reach B over a hill, so it sends the frame to the "
               "digipeater D on the hilltop, which repeats it to B. B's acknowledgement comes back through D. If A hears no "
               "acknowledgement before its timeout, it sends the same packet again: automatic repeat request, ARQ.")


if __name__ == "__main__":
    render("digital_modes", {"widths.svg": widths, "packet.svg": packet})
