"""Figures for electronics/power_budgets.md.

    python3 illustrations/electronics/power_budgets.py

budget.svg: an example project on an Uno powered from USB. Four red LEDs at 14 mA each (220 ohm on a 5 V pin, from
diodes_and_leds.md), one relay module's coil at 71.4 mA (Songle SRD-05VDC-SL-C datasheet, via relays.md), and the
board itself at an EXAMPLE meter reading of 50 mA (not a published figure). Two bars: what flows through the
ATmega328P (only the LEDs: 56 mA against its 200 mA VCC/GND absolute maximum, datasheet DS40002061B) and what the
5 V rail supplies (177.4 mA against the 500 mA of a configured USB 2.0 port and the Uno's 500 mA polyfuse,
arduino.cc's Uno Rev3 page).

regulator.svg: the Uno R3's SPX1117M3-L-5 (Arduino A000066 datasheet) dissipates (Vin - 5) x I. With the junction
held to 125 C in a 25 C room, Pmax = 100 / theta_JA: 46 C/W on the datasheet's best board (2,500 mm2 of copper both
sides) gives 2.17 W, 72 C/W on its smallest (900 mm2) gives 1.39 W. Allowed current = Pmax / (Vin - 5), capped at
the 800 mA rating, for Vin from 7 to 12 V (the Uno's recommended range).

duty.svg: illustrative averaging. Awake 20 mA for 1 s each minute; asleep 0.1 mA or 10 mA for the other 59 s.
Averages 0.43 mA and 10.2 mA; on 2,000 mAh, about 193 days and about 8 days.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ELEC, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

INK = "#1a202c"
WIRE = "#4a5568"


def budget() -> str:
    w, h = 900, 360
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "One project, two budgets", "middle", 17, weight="bold"))
    x0, k = 190, 1.2  # px per mA
    rows = [
        ("Through the chip", [("4 LEDs 56", 56, shade(RED, 0.35))], 200, "ATmega328P: 200 mA max"),
        ("From the 5 V rail", [("board 50*", 50, shade(MUTED, 0.45)), ("LEDs 56", 56, shade(RED, 0.35)),
                               ("relay coil 71.4", 71.4, shade(ELEC, 0.35))], 500, "USB port and polyfuse: 500 mA"),
    ]
    for i, (name, segs, limit, lname) in enumerate(rows):
        y = 110 + i * 110
        p.append(label(x0 - 14, y + 6, name, "end", 14, INK, "bold"))
        p.append(f'<rect x="{x0}" y="{y - 16}" width="{limit * k:.0f}" height="32" fill="none" stroke="{MUTED}" stroke-dasharray="4 4"/>')
        x = x0
        for text, ma, col in segs:
            p.append(f'<rect x="{x:.1f}" y="{y - 16}" width="{ma * k:.1f}" height="32" fill="{col}" stroke="{WIRE}"/>')
            p.append(label(x + ma * k / 2, y + 5, text, "middle", 11, INK, "bold"))
            x += ma * k
        total = sum(s[1] for s in segs)
        p.append(f'<line x1="{x0 + limit * k:.0f}" y1="{y - 28}" x2="{x0 + limit * k:.0f}" y2="{y + 28}" stroke="{RED}" stroke-width="3"/>')
        p.append(label(x0 + limit * k - 6, y - 32, lname, "end", 12, RED, "bold"))
        p.append(label(x0, y + 44, f"total {total:g} mA, {total / limit:.0%} of the limit", "start", 12, shade(GREEN, -0.4), "bold"))
    p.append(label(450, 330, "* example meter reading for the board itself; measure your own. The relay coil is fed by a transistor, not a pin.", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "Two bar charts for one project. Through the ATmega328P chip: four LEDs at 14 "
               "milliamps each, 56 milliamps against the chip's 200 milliamp maximum, 28 percent. From the 5 volt "
               "rail: the board itself at an example reading of 50 milliamps, the LEDs at 56 and a relay coil at "
               "71.4, 177.4 milliamps against the 500 milliamps of a USB port and the Uno's polyfuse, 35 percent. "
               "The relay coil is fed through a transistor, so it counts against the rail but not the chip.")


def regulator() -> str:
    w, h = 900, 420
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "How much the Uno's regulator can give, by input voltage", "middle", 17, weight="bold"))
    x0, y0, xw, yh = 120, 350, 620, 260
    X = lambda v: x0 + (v - 7) / 5 * xw
    Y = lambda ma: y0 - ma / 1000 * yh
    for ma in range(0, 1001, 200):
        p.append(f'<line x1="{x0}" y1="{Y(ma):.0f}" x2="{x0 + xw}" y2="{Y(ma):.0f}" stroke="{shade(MUTED, 0.6)}" stroke-width="1"/>')
        p.append(label(x0 - 10, Y(ma) + 4, f"{ma}", "end", 11, MUTED))
    for v in range(7, 13):
        p.append(label(X(v), y0 + 20, f"{v} V", "middle", 11, MUTED))
    p.append(label(x0 + xw / 2, y0 + 42, "voltage at the barrel jack or Vin", "middle", 12, MUTED, "bold"))
    p.append(label(x0 - 54, Y(500), "mA", "middle", 12, MUTED, "bold"))

    def curve(pmax):
        pts = []
        for i in range(101):
            v = 7 + i * 0.05
            pts.append((X(v), Y(min(800, pmax / (v - 5) * 1000))))
        return pts
    hi, lo = curve(2.17), curve(1.39)
    band = " ".join(f"{x:.1f},{y:.1f}" for x, y in hi) + " " + " ".join(f"{x:.1f},{y:.1f}" for x, y in reversed(lo))
    p.append(f'<polygon points="{band}" fill="{shade(AMBER, 0.6)}" opacity="0.8"/>')
    for pts, col, name in ((hi, shade(GREEN, -0.2), "lots of copper (46 °C/W)"), (lo, RED, "little copper (72 °C/W)")):
        p.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="3"/>')
    p.append(f'<line x1="{x0}" y1="{Y(800):.0f}" x2="{x0 + xw}" y2="{Y(800):.0f}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="6 4"/>')
    p.append(label(x0 + xw + 8, Y(800) + 4, "800 mA rating", "start", 12, INK, "bold"))
    p.append(label(X(9.6), Y(560), "lots of copper (46 °C/W)", "start", 12, shade(GREEN, -0.4), "bold"))
    p.append(label(X(8.6), Y(200), "little copper (72 °C/W)", "end", 12, RED, "bold"))
    for v, a, b in ((9, 543, 348), (12, 310, 199)):
        p.append(f'<circle cx="{X(v):.0f}" cy="{Y(a):.0f}" r="4.5" fill="{GREEN}" stroke="{WIRE}"/>')
        p.append(f'<circle cx="{X(v):.0f}" cy="{Y(b):.0f}" r="4.5" fill="{RED}" stroke="{WIRE}"/>')
        p.append(label(X(v) + 8, Y(a) - 6, f"{a}", "start", 11, INK, "bold"))
        p.append(label(X(v) + 8, Y(b) + 14, f"{b}", "start", 11, INK, "bold"))
    p.append(label(450, 66, "in a 25 °C room; inside a warm enclosure it gives less", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "A chart of the current the Uno's SPX1117 regulator can supply before its junction "
               "passes 125 degrees, against input voltage from 7 to 12 volts, in a 25 degree room. Two falling "
               "curves bound a shaded band: with the datasheet's best copper area, 46 degrees per watt, it can give its "
               "full 800 milliamps up to about 7.7 volts, 543 milliamps at 9 volts and 310 at 12. With little copper, "
               "72 degrees per watt, 348 milliamps at 9 volts and 199 at 12.")


def duty() -> str:
    w, h = 900, 380
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Awake 1 second in 60: the sleep current decides the battery life", "middle", 17, weight="bold"))
    x0, xw = 110, 560
    for i, (sleep, avg, days, col) in enumerate(((0.1, 0.43, "about 193 days", GREEN), (10, 10.2, "about 8 days", RED))):
        base = 160 + i * 130
        k = 4  # px per mA
        p.append(label(x0 + 150, base - 40, f"asleep at {sleep:g} mA", "start", 13, INK, "bold"))
        pts = []
        for m in range(2):
            t0 = x0 + m * xw / 2
            pts += [(t0, base - 20 * k), (t0 + 10, base - 20 * k), (t0 + 10, base - sleep * k), (t0 + xw / 2, base - sleep * k)]
        path = f"M {x0} {base} " + " ".join(f"L {x:.1f} {y:.1f}" for x, y in pts) + f" L {x0 + xw} {base}"
        p.append(f'<path d="{path} Z" fill="{shade(ELEC, 0.5)}" stroke="{ELEC}" stroke-width="2"/>')
        p.append(f'<line x1="{x0}" y1="{base}" x2="{x0 + xw}" y2="{base}" stroke="{MUTED}"/>')
        p.append(f'<line x1="{x0}" y1="{base - avg * k:.1f}" x2="{x0 + xw}" y2="{base - avg * k:.1f}" stroke="{AMBER}" stroke-width="2.5" stroke-dasharray="7 4"/>')
        p.append(label(x0 + 16, base - 20 * k + 4, "20 mA awake", "start", 11, INK, "bold"))
        p.append(label(x0 + xw + 14, base - 26, f"average {avg:g} mA", "start", 13, shade(AMBER, -0.45), "bold"))
        p.append(label(x0 + xw + 14, base - 8, f"2,000 mAh: {days}", "start", 13, shade(col, -0.4), "bold"))
        p.append(label(x0 + xw / 2, base + 16, "60 s", "middle", 11, MUTED))
        p.append(label(x0 + xw, base + 16, "120 s", "middle", 11, MUTED))
    p.append(label(450, 355, "Illustrative numbers. The awake time is identical; only the floor between wake-ups differs.", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "Two current-against-time plots over two minutes. In both, the circuit wakes for 1 "
               "second each minute at 20 milliamps. In the first it sleeps at 0.1 milliamps, the average is 0.43 "
               "milliamps, and a 2,000 milliamp-hour battery lasts about 193 days. In the second it sleeps at 10 "
               "milliamps, the average is 10.2 milliamps, and the same battery lasts about 8 days.")


if __name__ == "__main__":
    render("power_budgets", {"budget.svg": budget, "regulator.svg": regulator, "duty.svg": duty})
