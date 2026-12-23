"""Figures for cnc/feeds_and_speeds.md.

    python3 illustrations/cnc/feeds_and_speeds.py

Chip load = feed rate / (RPM x flutes): Amana Tool's chart footers, Freud's CNC feed and speed sheet, and
ToolsToday's "Understanding CNC Feeds and Speeds" all give it in that form.

The band is Amana Tool's "2 Flute Solid Carbide Spiral Plunge For Solid Wood" chart (v5): 1/8-inch bits,
softwood or hardwood, 0.003 to 0.005 inch per tooth (at its 18,000 RPM reference; chip load itself does not
depend on RPM). 16,000 RPM is the DeWalt DWP611's lowest dial setting (manual N188250, speed selection chart).
"""
from __future__ import annotations

import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CNC, STEEL, WOOD, arrow, label, render  # noqa: E402
from style3d import AMBER, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

INCH = Fraction(254, 10)          # mm per inch, exact
RPM = 16000
BAND_IN = (Fraction(3, 1000), Fraction(5, 1000))
BAND_MM = tuple(b * INCH for b in BAND_IN)
SLOW = 1000                       # mm/min: a cautious feed that rubs


def chip_mm(feed_mm_min, rpm=RPM, flutes=2) -> Fraction:
    return Fraction(feed_mm_min) / (rpm * flutes)


def feed_for(chip_mm_, rpm=RPM, flutes=2) -> Fraction:
    return chip_mm_ * rpm * flutes


# --- 1. what one flute takes -----------------------------------------------------------
def bite() -> str:
    w, h = 860, 400
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(430, 44, "Seen from above: each flute takes a sliver as thick as the bit advanced since the last flute", "middle", 16, weight="bold"))
    cy, r = 210, 90
    step = 44  # the advance per flute, hugely exaggerated
    x_prev, x_now = 330, 330 + 44
    left, right = 50, 560
    p.append(f'<rect x="{left}" y="{cy - r - 40}" width="{right - left}" height="{2 * r + 80}" fill="{shade(WOOD, 0.45)}" stroke="{shade(WOOD, -0.25)}"/>')
    # the slot already cut, ending in the arc the previous flute left
    p.append(f'<path d="M {left},{cy - r} L {x_prev},{cy - r} A {r},{r} 0 0 1 {x_prev},{cy + r} L {left},{cy + r} Z" fill="#fdf8ee"/>')
    # the sliver between the last flute's arc and this one's
    p.append(f'<path d="M {x_prev},{cy - r} A {r},{r} 0 0 1 {x_prev},{cy + r} L {x_now},{cy + r} A {r},{r} 0 0 0 {x_now},{cy - r} Z" '
             f'fill="{AMBER}" fill-opacity="0.8"/>')
    p.append(f'<circle cx="{x_prev}" cy="{cy}" r="{r}" fill="none" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    p.append(f'<circle cx="{x_now}" cy="{cy}" r="{r}" fill="none" stroke="{CNC}" stroke-width="3"/>')
    p.append(f'<circle cx="{x_now}" cy="{cy}" r="{r * 0.3:.1f}" fill="{STEEL}" stroke="{shade(STEEL, -0.4)}"/>')
    p.append(label(150, cy + 5, "slot already cut", "middle", 13, MUTED))
    p.append(arrow(150, cy + r + 66, 300, cy + r + 66))
    p.append(label(320, cy + r + 71, "feed direction", "start", 13, MUTED))
    p.append(f'<line x1="{x_prev + r}" y1="{cy - r - 22}" x2="{x_now + r}" y2="{cy - r - 22}" stroke="{RED}" stroke-width="2.5"/>')
    p.append(f'<line x1="{x_prev + r}" y1="{cy - r - 30}" x2="{x_prev + r}" y2="{cy - 30}" stroke="{RED}" stroke-dasharray="3 3"/>')
    p.append(f'<line x1="{x_now + r}" y1="{cy - r - 30}" x2="{x_now + r}" y2="{cy - 30}" stroke="{RED}" stroke-dasharray="3 3"/>')
    tx = 590
    p.append(label(tx, cy - 70, "Chip load:", size=16, weight="bold"))
    p.append(label(tx, cy - 48, "how far the bit moved between", size=13, fill=MUTED))
    p.append(label(tx, cy - 30, "one flute's pass and the next", size=13, fill=MUTED))
    p.append(label(tx, cy + 10, "= feed rate ÷ (RPM × flutes)", size=15, weight="bold"))
    p.append(label(tx, cy + 44, f"{RPM:,} RPM, 2 flutes,", size=13, fill=MUTED))
    p.append(label(tx, cy + 62, f"{feed_for(BAND_MM[0]):,.0f} mm a minute:", size=13, fill=MUTED))
    p.append(label(tx, cy + 80, f"{float(BAND_MM[0]):.3f} mm a flute ({float(BAND_IN[0]):.3f} inch)", size=13, fill=MUTED))
    p.append(label(tx, cy + 120, "Not to scale: the real sliver is", size=13, fill=MUTED, weight="bold"))
    p.append(label(tx, cy + 138, "under a tenth of a millimetre.", size=13, fill=MUTED, weight="bold"))
    return svg(w, h, "\n".join(p), "A bit seen from above, moving into the stock. The dashed circle is where the previous flute "
               "cut; the thin crescent between it and the bit's edge now is what this flute removes. Its thickness, the chip load, "
               f"is how far the bit advanced between flutes: feed rate divided by RPM times flutes. At {RPM:,} RPM with two "
               f"flutes and {feed_for(BAND_MM[0]):,.0f} mm a minute, that is {float(BAND_MM[0]):.3f} mm.")


# --- 2. the window --------------------------------------------------------------------------
def window() -> str:
    w, h = 860, 460
    x0, y0, pw, ph = 110, 390, 640, 300
    fmax, cmax = 4500, Fraction(16, 100)
    X = lambda f: x0 + pw * f / fmax
    Y = lambda c: y0 - ph * float(c / cmax)
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(430, 44, f"Chip load at {RPM:,} RPM, the DWP611's slowest setting, against feed rate", "middle", 17, weight="bold"))
    p.append(f'<rect x="{x0}" y="{Y(BAND_MM[1]):.1f}" width="{pw}" height="{Y(BAND_MM[0]) - Y(BAND_MM[1]):.1f}" fill="{shade(CNC, 0.7)}"/>')
    for i, line in enumerate(("Shaded: Amana's range for a", "1/8-inch two-flute spiral in wood,", "0.076 to 0.127 mm a flute")):
        p.append(label(x0 + 12, 100 + 17 * i, line, "start", 13, CNC, "bold"))
    for f in range(0, fmax + 1, 500):
        p.append(f'<line x1="{X(f):.1f}" y1="{y0}" x2="{X(f):.1f}" y2="{y0 + 6}" stroke="{MUTED}"/>')
        if f % 1000 == 0:
            p.append(label(X(f), y0 + 24, f"{f:,}", "middle", 13, MUTED))
    for c in (0, Fraction(4, 100), Fraction(8, 100), Fraction(12, 100), Fraction(16, 100)):
        p.append(f'<line x1="{x0 - 6}" y1="{Y(c):.1f}" x2="{x0}" y2="{Y(c):.1f}" stroke="{MUTED}"/>')
        p.append(label(x0 - 10, Y(c) + 5, f"{float(c):.2f}", "end", 13, MUTED))
    p.append(f'<line x1="{x0}" y1="{y0}" x2="{x0 + pw}" y2="{y0}" stroke="{MUTED}"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 - ph}" stroke="{MUTED}"/>')
    p.append(label(x0 + pw / 2, y0 + 50, "feed rate, mm a minute", "middle", 14))
    p.append(f'<text x="34" y="{y0 - ph / 2}" font-size="14" fill="#e6e6e6" text-anchor="middle" transform="rotate(-90 34 {y0 - ph / 2})">chip load, mm a flute</text>')
    for flutes, dash, name in ((2, "", "two flutes"), (1, ' stroke-dasharray="7 5"', "one flute")):
        f_end = min(fmax, float(feed_for(cmax, flutes=flutes)))
        p.append(f'<line x1="{X(0)}" y1="{Y(0)}" x2="{X(f_end):.1f}" y2="{Y(chip_mm(f_end, flutes=flutes)):.1f}" stroke="{AMBER}" stroke-width="3"{dash}/>')
        p.append(label(X(f_end) + 8, Y(chip_mm(f_end, flutes=flutes)) + 4, name, size=14, fill=AMBER, weight="bold"))
    c_slow = chip_mm(SLOW)
    p.append(f'<circle cx="{X(SLOW):.1f}" cy="{Y(c_slow):.1f}" r="6" fill="{RED}"/>')
    p.append(label(X(SLOW) + 12, Y(c_slow) + 22, f"{SLOW:,} mm/min: {float(c_slow):.3f} mm, too thin a chip to carry the heat away", size=13, fill=RED, weight="bold"))
    lo, hi = feed_for(BAND_MM[0]), feed_for(BAND_MM[1])
    p.append(f'<line x1="{X(lo):.1f}" y1="{Y(BAND_MM[0]):.1f}" x2="{X(hi):.1f}" y2="{Y(BAND_MM[1]):.1f}" stroke="{CNC}" stroke-width="6" stroke-linecap="round"/>')
    p.append(label(X(lo) - 6, Y(BAND_MM[0]) + 26, f"{lo:,.0f} to {hi:,.0f} mm/min", "start", 13, CNC, "bold"))
    return svg(w, h, "\n".join(p), f"Chip load against feed rate at {RPM:,} RPM. With two flutes, chip load reaches Amana's range for a "
               f"1/8-inch spiral in wood, 0.076 to 0.127 mm, between {lo:,.0f} and {hi:,.0f} mm a minute. At {SLOW:,} mm a minute "
               f"it is only {float(c_slow):.3f} mm, too thin a chip; a one-flute bit doubles the chip at the same feed.")


if __name__ == "__main__":
    render("feeds_and_speeds", {"bite.svg": bite, "window.svg": window})
    print("band mm", [float(b) for b in BAND_MM], "feeds", [float(feed_for(b)) for b in BAND_MM],
          "slow chip", float(chip_mm(SLOW)), float(chip_mm(SLOW) / INCH), "1 flute", float(chip_mm(SLOW, flutes=1)))
