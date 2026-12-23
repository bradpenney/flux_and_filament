"""Figures for radio/software_defined_radio.md.

    python3 illustrations/radio/software_defined_radio.py

chain.svg: a hardware superheterodyne (Transmitters and Receivers) beside an RTL-SDR: tuner, 8-bit ADC
delivering I/Q samples, USB, and software doing the filtering, demodulation and display (rtl-sdr.com, About
RTL-SDR: "modulators, demodulators and tuners ... implemented in software instead").

waterfall.svg: a 2.4 MHz slice of the 2 m band centred on 145.4 MHz, with frequencies from the RAC band plan
used in Repeaters and Simplex: APRS on 144.390, repeater outputs in 145.100-145.500, the 146.520 calling
frequency. The traffic drawn is illustrative.
"""
from __future__ import annotations

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import RADIO, arrow, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, common_defs, panel, shade, svg  # noqa: E402

HW = "#4a5568"
SW = "#805ad5"


def box(x, y, w, h, text, colour, sub=""):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{shade(colour, 0.55)}" stroke="{shade(colour, -0.3)}" stroke-width="1.6"/>',
           label(x + w / 2, y + (h / 2 + 5 if not sub else h / 2 - 3), text, "middle", 13, shade(colour, -0.6), "bold")]
    if sub:
        out.append(label(x + w / 2, y + h / 2 + 14, sub, "middle", 11, shade(colour, -0.5)))
    return "\n".join(out)


def chain() -> str:
    w, h = 900, 440
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "The same job, in parts and in software", "middle", 17, weight="bold"))
    # superhet row
    y = 100
    p.append(label(40, y - 12, "Superheterodyne receiver: every stage is hardware", "start", 14, weight="bold"))
    stages = [("RF amp", ""), ("mixer + LO", ""), ("IF filter", ""), ("detector", ""), ("audio", "")]
    x = 60
    for i, (n, s) in enumerate(stages):
        p.append(box(x, y, 120, 50, n, HW, s))
        if i < len(stages) - 1:
            p.append(arrow(x + 122, y + 25, x + 160, y + 25, MUTED))
        x += 165
    # SDR row
    y = 250
    p.append(label(40, y - 12, "RTL-SDR: tune and sample a slice, then hand it to software", "start", 14, weight="bold"))
    p.append(box(60, y, 120, 50, "tuner", HW, "picks the slice"))
    p.append(arrow(182, y + 25, 220, y + 25, MUTED))
    p.append(box(225, y, 120, 50, "8-bit ADC", HW, "I/Q samples"))
    p.append(arrow(347, y + 25, 385, y + 25, MUTED))
    p.append(box(390, y, 80, 50, "USB", HW))
    p.append(arrow(472, y + 25, 510, y + 25, MUTED))
    p.append(f'<rect x="515" y="{y - 20}" width="345" height="90" rx="8" fill="none" stroke="{SW}" stroke-width="1.8" stroke-dasharray="6 4"/>')
    for i, n in enumerate(("filter", "demodulate", "display")):
        p.append(box(530 + i * 110, y, 98, 50, n, SW))
    p.append(label(687, y + 88, "a program on the computer", "middle", 12, shade(SW, -0.4), "bold"))
    p.append(label(450, 400, "The dongle's hardware stops at the samples. Changing mode, bandwidth or filter is a change in software.",
                   "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "Two receivers compared. A superheterodyne receiver is a chain of hardware stages: RF "
               "amplifier, mixer and local oscillator, IF filter, detector, audio. An RTL-SDR has only a tuner that picks a "
               "slice of spectrum, an 8-bit analog-to-digital converter producing I/Q samples, and USB; filtering, "
               "demodulation and the display are done by a program on the computer.")


def waterfall() -> str:
    w, h = 900, 520
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "A 2.4 MHz slice of the 2 m band on a waterfall", "middle", 17, weight="bold"))
    lo, hi = 144.2, 146.6
    X0, X1, top, bot = 80, 820, 150, 430

    def fx(mhz):
        return X0 + (X1 - X0) * (mhz - lo) / (hi - lo)

    # spectrum trace on top
    rnd = random.Random(3)
    pts = []
    for i in range(0, 371):
        f = lo + (hi - lo) * i / 370
        v = 118 - rnd.random() * 6
        for c, wd, ht in ((144.39, 0.006, 40), (145.27, 0.008, 52)):
            if abs(f - c) < wd:
                v -= ht
        pts.append(f"{fx(f):.1f},{v:.1f}")
    p.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{RADIO}" stroke-width="1.4"/>')
    p.append(label(X0 - 8, 84, "spectrum", "end", 12, MUTED))
    p.append(label(X0 - 8, 98, "(now)", "end", 12, MUTED))
    # waterfall body
    p.append(f'<rect x="{X0}" y="{top}" width="{X1 - X0}" height="{bot - top}" fill="#1a202c"/>')
    for _ in range(900):
        x, y = X0 + rnd.random() * (X1 - X0), top + rnd.random() * (bot - top)
        p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="2" height="2" fill="#2c5282" fill-opacity="0.6"/>')
    # APRS: short bursts
    for y in (150, 230, 300, 376, 410):
        p.append(f'<rect x="{fx(144.39) - 3:.1f}" y="{y}" width="6" height="9" fill="{AMBER}"/>')
    # repeater: a long over, then gaps
    for y0, y1 in ((150, 222), (250, 330), (372, 430)):
        p.append(f'<rect x="{fx(145.27) - 4:.1f}" y="{y0}" width="8" height="{y1 - y0}" fill="{GREEN}"/>')
    # simplex calling: one short exchange
    p.append(f'<rect x="{fx(146.52) - 3:.1f}" y="340" width="6" height="40" fill="#fc8181"/>')
    # labels
    p.append(label(fx(144.39), 136, "APRS 144.390", "middle", 12, shade(AMBER, -0.45), "bold"))
    p.append(label(fx(145.27), 136, "a repeater output", "middle", 12, shade(GREEN, -0.45), "bold"))
    p.append(label(fx(146.52), 136, "146.520 calling", "middle", 12, shade("#fc8181", -0.45), "bold"))
    p.append(arrow(X1 + 30, top + 10, X1 + 30, bot - 10, MUTED))
    p.append(label(X1 + 44, top + 140, "older", "start", 12, MUTED))
    p.append(label(X1 + 44, top + 20, "now", "start", 12, MUTED))
    for f in (144.2, 144.8, 145.4, 146.0, 146.6):
        p.append(f'<line x1="{fx(f):.1f}" y1="{bot}" x2="{fx(f):.1f}" y2="{bot + 6}" stroke="{MUTED}"/>')
        p.append(label(fx(f), bot + 22, f"{f:.1f}", "middle", 12, MUTED))
    p.append(label(450, bot + 46, "MHz: tuned to 145.4, sampled at 2.4 MS/s, so 1.2 MHz either side is on screen", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "A waterfall of a 2.4 megahertz slice of the 2 metre band, tuned to 145.4 megahertz "
               "and sampled at 2.4 million samples per second, so it shows 144.2 to 146.6. Above it, a spectrum trace "
               "shows signal strength now. Below, each row is a moment, scrolling down as it ages, with brightness for "
               "strength. Short bursts at 144.390 are APRS packets; a long bar near 145.27 is a repeater output carrying "
               "conversations; a short mark at 146.520 is a call on the simplex calling frequency.")


if __name__ == "__main__":
    render("software_defined_radio", {"chain.svg": chain, "waterfall.svg": waterfall})
