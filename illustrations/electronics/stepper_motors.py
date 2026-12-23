"""Figures for electronics/stepper_motors.md.

    python3 illustrations/electronics/stepper_motors.py

sequence.svg: a two-phase bipolar stepper driven A+ B+ A- B- (Wikipedia, Stepper motor: "A typical
driving pattern for a two coil bipolar stepper motor"). Drawn as a simplified two-pole rotor, so each
step turns it 90 degrees; a real hybrid motor's toothed rotor makes each step 1.8 degrees, 200 a turn.

driver.svg: an Arduino driving an A4988 carrier (Pololu 1182): STEP and DIR from two pins, logic supply
3-5.5 V, motor supply 8-35 V on VMOT, two coil pairs to the motor; MS1-MS3 choose full to 1/16 step.

torque.svg: the shape of a stepper's torque curve, falling with speed (Wikipedia: winding inductance and
back-EMF leave less time at full current as the motor speeds up), against a load. No numbers: the shape is
the point, and every motor's datasheet curve differs.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ELEC, arrow, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

COIL_A = "#3182ce"
COIL_B = "#805ad5"


def sequence() -> str:
    w, h = 900, 420
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Full steps: energize the coils in turn and the rotor follows", "middle", 17, weight="bold"))
    states = (("A+", "A", 1, -90), ("B+", "B", 1, 0), ("A−", "A", -1, 90), ("B−", "B", -1, 180))
    for i, (name, coil, sign, ang) in enumerate(states):
        cx, cy = 135 + i * 210, 215
        p.append(f'<circle cx="{cx}" cy="{cy}" r="78" fill="{shade(MUTED, 0.75)}" stroke="{MUTED}" stroke-width="1.5"/>')
        # four poles: A top/bottom, B left/right
        for pang, c in ((-90, "A"), (90, "A"), (0, "B"), (180, "B")):
            a = math.radians(pang)
            px, py = cx + 78 * math.cos(a), cy + 78 * math.sin(a)
            on = c == coil
            col = COIL_A if c == "A" else COIL_B
            p.append(f'<rect x="{px - 16}" y="{py - 16}" width="32" height="32" rx="5" fill="{col if on else shade(col, 0.7)}" '
                     f'stroke="{shade(col, -0.3)}" stroke-width="1.4"/>')
            if on:
                north = (pang == ang)
                p.append(label(px, py + 5, "S" if north else "N", "middle", 14, "#ffffff", "bold"))
        # rotor magnet pointing at the pole it's pulled to
        a = math.radians(ang)
        tipx, tipy = cx + 44 * math.cos(a), cy + 44 * math.sin(a)
        tailx, taily = cx - 44 * math.cos(a), cy - 44 * math.sin(a)
        p.append(f'<line x1="{tailx:.1f}" y1="{taily:.1f}" x2="{cx:.1f}" y2="{cy:.1f}" stroke="{MUTED}" stroke-width="14" stroke-linecap="round"/>')
        p.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{tipx:.1f}" y2="{tipy:.1f}" stroke="{RED}" stroke-width="14" stroke-linecap="round"/>')
        p.append(label(tipx + 0, tipy + 5, "N", "middle", 12, "#ffffff", "bold"))
        p.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="{shade(MUTED, -0.4)}"/>')
        p.append(label(cx, 330, f"{i + 1}. {name}", "middle", 15, shade(COIL_A if coil == "A" else COIL_B, -0.3), "bold"))
        if i < 3:
            p.append(arrow(cx + 82, 325, cx + 126, 325, AMBER))
    p.append(label(450, 388, "Drawn with a two-pole rotor, so each step is 90°. A real motor's toothed rotor makes each step 1.8°: 200 a turn.",
                   "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "Four full steps of a two-phase bipolar stepper, driven A plus, B plus, A minus, B "
               "minus. In each step one coil is energized and the rotor's north pole turns to the pole that coil makes "
               "south: up, then right, then down, then left. The rotor is drawn with two poles, so each step is 90 "
               "degrees; a real hybrid motor's toothed rotor makes each step 1.8 degrees, 200 a turn.")


def driver() -> str:
    w, h = 900, 400
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "A driver turns two logic signals into coil currents", "middle", 17, weight="bold"))

    def box(x, y, bw, bh, title, colour, lines=()):
        out = [f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="8" fill="{shade(colour, 0.6)}" stroke="{shade(colour, -0.3)}" stroke-width="1.8"/>',
               label(x + bw / 2, y + 26, title, "middle", 15, shade(colour, -0.6), "bold")]
        for k, t in enumerate(lines):
            out.append(label(x + bw / 2, y + 48 + k * 18, t, "middle", 12, shade(colour, -0.5)))
        return "\n".join(out)

    p.append(box(50, 120, 170, 150, "Arduino", ELEC, ("pin 3: STEP", "pin 4: DIR", "5 V logic")))
    p.append(box(360, 110, 190, 170, "A4988 driver", MUTED, ("VDD 3–5.5 V", "VMOT 8–35 V", "MS1–MS3: step size", "pot: current limit")))
    p.append(box(690, 120, 160, 150, "stepper", COIL_A, ("coil A: 2 wires", "coil B: 2 wires")))
    p.append(arrow(222, 165, 356, 165, AMBER))
    p.append(label(289, 158, "STEP pulses", "middle", 12, shade(AMBER, -0.5), "bold"))
    p.append(arrow(222, 215, 356, 215, AMBER))
    p.append(label(289, 208, "DIR level", "middle", 12, shade(AMBER, -0.5), "bold"))
    p.append(f'<line x1="552" y1="170" x2="686" y2="170" stroke="{COIL_A}" stroke-width="3"/>')
    p.append(f'<line x1="552" y1="182" x2="686" y2="182" stroke="{COIL_A}" stroke-width="3"/>')
    p.append(label(619, 162, "1A, 1B", "middle", 12, shade(COIL_A, -0.4), "bold"))
    p.append(f'<line x1="552" y1="218" x2="686" y2="218" stroke="{COIL_B}" stroke-width="3"/>')
    p.append(f'<line x1="552" y1="230" x2="686" y2="230" stroke="{COIL_B}" stroke-width="3"/>')
    p.append(label(619, 250, "2A, 2B", "middle", 12, shade(COIL_B, -0.4), "bold"))
    p.append(box(360, 300, 190, 60, "motor supply", GREEN, ("12 V, with a capacitor at VMOT",)))
    p.append(arrow(455, 300, 455, 284, GREEN))
    p.append(label(450, 378, "Each STEP pulse moves one microstep in the DIR direction. The pin never carries motor current.", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "Wiring blocks. An Arduino sends STEP pulses on one pin and a DIR level on another to "
               "an A4988 driver, which takes a 3 to 5.5 volt logic supply and an 8 to 35 volt motor supply, has three "
               "pins that set the step size and a potentiometer that sets the current limit. The driver's four outputs, "
               "1A and 1B, 2A and 2B, go to the stepper's two coils. A 12 volt motor supply with a capacitor at VMOT "
               "feeds the driver. The Arduino pin never carries motor current.")


def torque() -> str:
    w, h = 900, 470
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Torque falls as speed rises; past the crossing, the motor skips", "middle", 17, weight="bold"))
    x0, x1, y0, y1 = 120, 800, 390, 90
    p.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="{MUTED}" stroke-width="1.6"/>')
    p.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="{MUTED}" stroke-width="1.6"/>')
    p.append(label((x0 + x1) / 2, y0 + 34, "step rate (speed)", "middle", 13, MUTED, "bold"))
    p.append(f'<text x="{x0 - 22}" y="{(y0 + y1) / 2}" font-size="13" fill="{MUTED}" font-weight="bold" text-anchor="middle" '
             f'transform="rotate(-90 {x0 - 22} {(y0 + y1) / 2})" font-family="IBM Plex Sans, sans-serif">torque</text>')

    def curve(vmax_frac, colour, name, ly):
        pts = []
        for i in range(101):
            t = i / 100
            tq = 1 / (1 + (t / vmax_frac) ** 2.2)
            pts.append(f"{x0 + t * (x1 - x0):.1f},{y0 - tq * (y0 - y1 - 20):.1f}")
        p.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{colour}" stroke-width="3"/>')
        p.append(label(x0 + 30, ly, name, "start", 13, shade(colour, -0.35), "bold"))

    curve(0.32, ELEC, "lower supply voltage", y0 - 150)
    curve(0.55, AMBER, "higher voltage, current limited", y1 + 4)
    load_y = y0 - 0.32 * (y0 - y1 - 20)
    p.append(f'<line x1="{x0}" y1="{load_y:.1f}" x2="{x1}" y2="{load_y:.1f}" stroke="{GREEN}" stroke-width="2.4" stroke-dasharray="8 5"/>')
    p.append(label(x0 + 10, load_y - 8, "what the axis needs (load)", "start", 13, shade(GREEN, -0.45), "bold"))
    # crossing points
    for vmax, col in ((0.32, ELEC), (0.55, AMBER)):
        t = vmax * ((1 / 0.32) - 1) ** (1 / 2.2)
        x = x0 + t * (x1 - x0)
        p.append(f'<circle cx="{x:.1f}" cy="{load_y:.1f}" r="7" fill="{col}" stroke="white" stroke-width="2"/>')
    p.append(label(x0 + 10, load_y + 24, "past each dot, the load wins and steps are lost", "start", 12, shade(RED, -0.2), "bold"))
    p.append(label(450, 445, "The shape, not the numbers: every motor's datasheet curve differs", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "A sketch of stepper torque against step rate. Torque is highest at low speed and "
               "falls as speed rises. A higher supply voltage with the current limited by the driver keeps torque up to a "
               "higher speed. A dashed horizontal line is the torque the axis needs. Where each curve crosses it, the "
               "motor can no longer keep up, and past that speed it loses steps.")


if __name__ == "__main__":
    render("stepper_motors", {"sequence.svg": sequence, "driver.svg": driver, "torque.svg": torque})
