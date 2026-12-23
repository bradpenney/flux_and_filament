"""Figures for electronics/pwm_and_servos.md.

    python3 illustrations/electronics/pwm_and_servos.py

duty.svg: analogWrite() on an Uno pin at 490 Hz (Arduino reference, analogWrite), so one period is
1/490 s = 2.04 ms. Values 64, 128 and 191 give duty cycles of 25%, 50% and 75%; the average of a 5 V
pin is duty x 5 V.

servo.svg: a hobby servo reads the width of a pulse sent about every 20 ms (Wikipedia, Servo control):
1.0 ms, 1.5 ms (neutral) and 2.0 ms are the standard ends and middle (Arduino Servo library,
writeMicroseconds). The library's write() maps 0 to 180 degrees onto 544 to 2400 us by default (attach()).
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ELEC, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, common_defs, panel, shade, svg  # noqa: E402


def duty() -> str:
    w, h = 900, 520
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "analogWrite(): the same pin, on for a different share of each 2.04 ms", "middle", 17, weight="bold"))
    x0, x1 = 170, 730
    period = (x1 - x0) / 3
    rows = ((64, 0.25), (128, 0.50), (191, 0.75))
    for i, (val, d) in enumerate(rows):
        base = 150 + i * 120
        hi = base - 60
        pts = [f"{x0},{base}"]
        for k in range(3):
            xs = x0 + k * period
            pts += [f"{xs},{hi}", f"{xs + d * period},{hi}", f"{xs + d * period},{base}", f"{xs + period},{base}"]
        p.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{ELEC}" stroke-width="2.6"/>')
        avg = base - 60 * d
        p.append(f'<line x1="{x0}" y1="{avg}" x2="{x1}" y2="{avg}" stroke="{GREEN}" stroke-width="2" stroke-dasharray="7 5"/>')
        p.append(label(x0 - 14, base - 34, f"analogWrite(9, {val})", "end", 13, weight="bold"))
        p.append(label(x0 - 14, base - 16, f"about {round(d * 100)}% on", "end", 13, MUTED))
        p.append(label(x1 + 10, avg + 5, f"average about {5 * d:.2f} V", "start", 13, shade(GREEN, -0.45), "bold"))
        p.append(label(x0 - 6, hi + 5, "5 V", "end", 11, MUTED))
    # period marker
    y = 440
    p.append(f'<line x1="{x0}" y1="{y}" x2="{x0 + period}" y2="{y}" stroke="{AMBER}" stroke-width="2"/>')
    for xx in (x0, x0 + period):
        p.append(f'<line x1="{xx}" y1="{y - 6}" x2="{xx}" y2="{y + 6}" stroke="{AMBER}" stroke-width="2"/>')
    p.append(label(x0 + period / 2, y + 22, "one period: 1 / 490 Hz = 2.04 ms", "middle", 13, shade(AMBER, -0.45), "bold"))
    p.append(label(450, 488, "The pin is only ever at 0 V or 5 V. What changes is how long it stays on, and so the average.", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p),
               "Three PWM waves from analogWrite on an Uno pin at 490 hertz, each period 2.04 milliseconds. analogWrite 64 "
               "keeps the pin at 5 volts for 25 percent of each period, averaging 1.25 volts; 128 for 50 percent, averaging "
               "2.5 volts; 191 for 75 percent, averaging 3.75 volts. The pin is only ever at 0 or 5 volts; what changes is "
               "how long it stays on.")


def servo() -> str:
    w, h = 900, 500
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "A servo reads the pulse's width, not the share of time it's on", "middle", 17, weight="bold"))
    x0, x1 = 150, 620
    ms = (x1 - x0) / 20           # 20 ms frame
    rows = ((1.0, -90, "1.0 ms"), (1.5, 0, "1.5 ms, neutral"), (2.0, 90, "2.0 ms"))
    for i, (pw, ang, txt) in enumerate(rows):
        base = 150 + i * 120
        hi = base - 50
        pts = [f"{x0},{base}", f"{x0},{hi}", f"{x0 + pw * ms},{hi}", f"{x0 + pw * ms},{base}",
               f"{x1},{base}", f"{x1},{hi}", f"{x1 + pw * ms},{hi}", f"{x1 + pw * ms},{base}", f"{x1 + pw * ms + 14},{base}"]
        p.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{ELEC}" stroke-width="2.6"/>')
        p.append(label(x0 - 12, base - 20, txt, "end", 13, weight="bold"))
        # horn dial
        cx, cy = 760, base - 26
        p.append(f'<circle cx="{cx}" cy="{cy}" r="34" fill="{shade(MUTED, 0.7)}" stroke="{MUTED}"/>')
        a = math.radians(ang - 90)
        p.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + 30 * math.cos(a):.1f}" y2="{cy + 30 * math.sin(a):.1f}" '
                 f'stroke="{AMBER}" stroke-width="7" stroke-linecap="round"/>')
        p.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="{shade(AMBER, -0.3)}"/>')
    y = 450
    p.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{AMBER}" stroke-width="2"/>')
    for xx in (x0, x1):
        p.append(f'<line x1="{xx}" y1="{y - 6}" x2="{xx}" y2="{y + 6}" stroke="{AMBER}" stroke-width="2"/>')
    p.append(label((x0 + x1) / 2, y + 22, "a pulse about every 20 ms (50 Hz)", "middle", 13, shade(AMBER, -0.45), "bold"))
    p.append(label(760, 92 + 360, "the output shaft", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "Three servo signals, each a pulse repeated about every 20 milliseconds. A 1.0 "
               "millisecond pulse turns the servo's horn to one end, 1.5 milliseconds to the neutral middle, and 2.0 "
               "milliseconds to the other end. Only the pulse's width matters, not how much of the time the signal is on.")


if __name__ == "__main__":
    render("pwm_and_servos", {"duty.svg": duty, "servo.svg": servo})
