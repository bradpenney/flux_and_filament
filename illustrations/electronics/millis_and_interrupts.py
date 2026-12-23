"""Figures for electronics/millis_and_interrupts.md.

    python3 illustrations/electronics/millis_and_interrupts.py

blocked.svg: the same two seconds run two ways. With delay(1000), loop() runs once a second and spends the rest
stopped (Arduino's delay() reference: "No other reading of sensors ... can go on during the delay function"), so
a 300 ms button press that falls inside a delay is never seen. With millis(), loop() runs over and over and sees it.
The loop ticks are schematic: how often loop() runs depends on what else it does.

wrap.svg: millis() as a 32-bit unsigned counter on a dial, 0 to 4,294,967,295 (2^32 - 1), wrapping to 0 after
2^32 ms = 49.7 days (Arduino's millis() reference: "about 49 days"). A start at 4,294,967,000 and a now of 200,
after the wrap: now - start = 496 in unsigned arithmetic, the true elapsed time.

isr.svg: an interrupt. loop() is running; the pin falls; the processor sets loop() aside, runs the ISR, and
resumes loop() where it stopped. Inside the ISR millis() doesn't advance and delay() doesn't work (Arduino's
attachInterrupt() reference).
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ELEC, arrow, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

WIRE = "#4a5568"
BLUE = "#3182ce"
INK = "#1a202c"


def blocked() -> str:
    w, h = 900, 420
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "A 300 ms button press, against two ways of waiting", "middle", 17, weight="bold"))
    x0, x1 = 150, 860
    px = lambda ms: x0 + (x1 - x0) * ms / 2000
    # time axis
    for ms in range(0, 2001, 500):
        p.append(f'<line x1="{px(ms):.0f}" y1="370" x2="{px(ms):.0f}" y2="376" stroke="{MUTED}" stroke-width="1.5"/>')
        p.append(label(px(ms), 392, f"{ms / 1000:g} s", "middle", 12, MUTED))
    p.append(f'<line x1="{x0}" y1="370" x2="{x1}" y2="370" stroke="{MUTED}" stroke-width="1.5"/>')
    # the button press, both rows
    b0, b1 = 1200, 1500
    p.append(f'<rect x="{px(b0):.0f}" y="66" width="{px(b1) - px(b0):.0f}" height="296" fill="{shade(AMBER, 0.75)}" opacity="0.7"/>')
    p.append(label((px(b0) + px(b1)) / 2, 80, "button held", "middle", 12, shade(AMBER, -0.4), "bold"))
    # row 1: delay
    y = 150
    p.append(label(30, y - 18, "delay(1000)", "start", 14, weight="bold"))
    p.append(label(30, y + 2, "loop() runs, then", "start", 12, MUTED))
    p.append(label(30, y + 18, "stops for a second", "start", 12, MUTED))
    for k in range(2):
        a = px(k * 1000)
        p.append(f'<rect x="{a:.0f}" y="{y - 22}" width="6" height="44" fill="{ELEC}"/>')
        p.append(f'<rect x="{a + 6:.0f}" y="{y - 12}" width="{px(1000) - px(0) - 8:.0f}" height="24" rx="4" fill="{shade(MUTED, 0.8)}" stroke="{MUTED}"/>')
        p.append(label(a + 6 + (px(1000) - px(0)) / 2, y + 5, "inside delay(): nothing else runs", "middle", 12, INK))
    p.append(label(px(1350), y + 46, "press never seen", "middle", 13, RED, "bold"))
    # row 2: millis
    y = 290
    p.append(label(30, y - 18, "millis()", "start", 14, weight="bold"))
    p.append(label(30, y + 2, "loop() runs again", "start", 12, MUTED))
    p.append(label(30, y + 18, "and again", "start", 12, MUTED))
    for k in range(0, 72):
        a = px(k * 2000 / 72)
        p.append(f'<rect x="{a:.1f}" y="{y - 22}" width="3" height="44" fill="{ELEC}" opacity="0.85"/>')
    p.append(f'<circle cx="{px(b0) + 6:.0f}" cy="{y - 34}" r="6" fill="{GREEN}"/>')
    p.append(label(px(b0) + 16, y - 30, "seen on the next pass", "start", 13, shade(GREEN, -0.4), "bold"))
    p.append(label(x0, y + 46, "each red tick is one run of loop(); the LED still changes once a second, when millis() says so",
                   "start", 12, MUTED))
    return svg(w, h, "\n".join(p), "Two timelines over two seconds, with a button held from 1.2 to 1.5 seconds. "
               "In the top one, using delay of 1000, loop runs at 0 and at 1 second and spends the rest of each second "
               "inside delay, where nothing else runs, so the press is never seen. In the bottom one, using millis, loop "
               "runs dozens of times a second, drawn as close-set ticks, and sees the press on the next pass.")


def wrap() -> str:
    w, h = 900, 440
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "millis() wraps to 0 after 49.7 days, and subtraction still works", "middle", 17, weight="bold"))
    cx, cy, r = 250, 240, 150
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{shade(BLUE, 0.85)}" stroke="{WIRE}" stroke-width="2"/>')
    # ticks every 1/8
    for k in range(8):
        a = -math.pi / 2 + k * math.pi / 4
        p.append(f'<line x1="{cx + (r - 10) * math.cos(a):.1f}" y1="{cy + (r - 10) * math.sin(a):.1f}" x2="{cx + r * math.cos(a):.1f}" y2="{cy + r * math.sin(a):.1f}" stroke="{WIRE}" stroke-width="1.5"/>')
    p.append(label(cx, cy - r - 12, "0", "middle", 14, weight="bold"))
    p.append(label(cx, cy + r + 24, "about 2,147,483,648 (24.9 days)", "middle", 12, MUTED))
    p.append(label(cx + r + 10, cy + 5, "12.4 days", "start", 12, MUTED))
    p.append(label(cx - r - 10, cy + 5, "37.3 days", "end", 12, MUTED))
    # the window, drawn exaggerated around the top
    a0, a1 = -math.pi / 2 - 0.42, -math.pi / 2 + 0.28
    rr = r - 26
    p.append(f'<path d="M {cx + rr * math.cos(a0):.1f} {cy + rr * math.sin(a0):.1f} A {rr} {rr} 0 0 1 {cx + rr * math.cos(a1):.1f} {cy + rr * math.sin(a1):.1f}" fill="none" stroke="{GREEN}" stroke-width="6" stroke-linecap="round"/>')
    for a, txt, anc, dx in ((a0, "start", "end", -10), (a1, "now", "start", 10)):
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{AMBER if txt == "start" else GREEN}" stroke="{WIRE}"/>')
        p.append(label(x + dx, y - 12, txt, anc, 14, weight="bold"))
    p.append(label(cx, cy - 20, "496 ms", "middle", 16, shade(GREEN, -0.4), "bold"))
    p.append(label(cx, cy + 2, "(window exaggerated)", "middle", 11, MUTED))
    # the arithmetic
    tx = 470
    rows = [("start", "4,294,967,000", "296 ms before the wrap"), ("now", "200", "200 ms after it")]
    y = 130
    for name, val, note in rows:
        p.append(label(tx, y, name, "start", 14, weight="bold"))
        p.append(label(tx + 90, y, val, "start", 14))
        p.append(label(tx + 90, y + 18, note, "start", 12, MUTED))
        y += 56
    p.append(f'<line x1="{tx}" y1="{y - 18}" x2="{tx + 370}" y2="{y - 18}" stroke="{WIRE}" stroke-width="1.5"/>')
    p.append(label(tx, y + 8, "now - start", "start", 14, weight="bold"))
    p.append(label(tx + 120, y + 8, "= 496", "start", 14, shade(GREEN, -0.4), "bold"))
    p.append(label(tx, y + 32, "Unsigned arithmetic wraps the same way the counter", "start", 12, MUTED))
    p.append(label(tx, y + 48, "does, so the difference is the real elapsed time.", "start", 12, MUTED))
    p.append(label(tx, y + 84, "now >= start + 1000", "start", 14, weight="bold"))
    p.append(label(tx, y + 104, "start + 1000 wraps to 704, so while now is still big,", "start", 12, RED))
    p.append(label(tx, y + 120, "the test is true at once, long before 1 s has passed.", "start", 12, RED))
    return svg(w, h, "\n".join(p), "A dial standing for millis as a 32-bit unsigned counter, 0 at the top, about "
               "2.1 billion at the bottom, wrapping back to 0 after 49.7 days. A start time 296 milliseconds before the "
               "wrap, at 4,294,967,000, and a now 200 milliseconds after it, at 200, are joined by a short green arc of "
               "496 milliseconds, drawn exaggerated. Beside it, the arithmetic: now minus start equals 496 because "
               "unsigned subtraction wraps the same way; the alternative test, now at least start plus 1000, breaks "
               "because start plus 1000 itself wraps to 704.")


def isr() -> str:
    w, h = 900, 330
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "An interrupt: set loop() aside, run the ISR, carry on", "middle", 17, weight="bold"))
    y = 170
    # loop bar, broken by the ISR
    p.append(f'<rect x="60" y="{y - 16}" width="330" height="32" rx="5" fill="{shade(ELEC, 0.55)}" stroke="{ELEC}"/>')
    p.append(f'<rect x="510" y="{y - 16}" width="330" height="32" rx="5" fill="{shade(ELEC, 0.55)}" stroke="{ELEC}"/>')
    p.append(label(225, y + 5, "loop() running", "middle", 13, INK, "bold"))
    p.append(label(675, y + 5, "loop() resumes at the same line", "middle", 13, INK, "bold"))
    # ISR raised
    p.append(f'<rect x="400" y="{y - 96}" width="100" height="40" rx="5" fill="{shade(AMBER, 0.45)}" stroke="{shade(AMBER, -0.3)}"/>')
    p.append(label(450, y - 71, "ISR", "middle", 15, INK, "bold"))
    p.append(arrow(392, y - 18, 410, y - 52, WIRE, 2))
    p.append(arrow(490, y - 52, 508, y - 18, WIRE, 2))
    p.append(label(390, y - 71, "count++; then return", "end", 12, MUTED))
    # pin edge
    p.append(f'<polyline points="300,{y + 80} 395,{y + 80} 395,{y + 110} 600,{y + 110}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
    p.append(label(290, y + 85, "pin 2", "end", 13, weight="bold"))
    p.append(label(405, y + 102, "FALLING edge", "start", 12, shade(BLUE, -0.3), "bold"))
    p.append(f'<line x1="395" y1="{y + 74}" x2="395" y2="{y + 20}" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="4 4"/>')
    # notes
    p.append(label(560, y - 82, "inside the ISR:", "start", 12, weight="bold"))
    p.append(label(560, y - 66, "millis() doesn't advance", "start", 12, MUTED))
    p.append(label(560, y - 50, "delay() doesn't work", "start", 12, MUTED))
    return svg(w, h, "\n".join(p), "A timeline. loop runs; pin 2 falls from high to low; at that moment the "
               "processor leaves loop, runs a short interrupt service routine that adds one to a count, and returns, "
               "and loop resumes at the line where it stopped. A note says that inside the ISR millis doesn't advance "
               "and delay doesn't work.")


if __name__ == "__main__":
    render("millis_and_interrupts", {"blocked.svg": blocked, "wrap.svg": wrap, "isr.svg": isr})
