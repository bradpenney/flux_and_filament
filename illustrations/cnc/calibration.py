"""Figures for cnc/calibration.md.

    python3 illustrations/cnc/calibration.py

steps/mm = (steps per revolution x microsteps) / mm per revolution: GRBL v1.1 Configuration wiki, $100-$102.
200 full steps a revolution (1.8 degrees a step) is the common hybrid stepper (Wikipedia, "Stepper motor").
The drives are worked examples, not any one machine's: a toothed belt with teeth 2 mm apart on a 20-tooth
pulley (40 mm a turn), and a lead screw with an 8 mm lead, both at 8 microsteps.

Soft and hard limits: GRBL v1.1 Configuration wiki, $20 and $21. A soft limit is checked before the move and
leaves the position retained; a hard limit halts at once, and steps have likely been lost.
"""
from __future__ import annotations

import math
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CNC, STEEL, arrow, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

STEPS, MICRO = 200, 8
BELT_PITCH, TEETH = 2, 20
LEAD = 8


def steps_per_mm(mm_per_rev) -> Fraction:
    return Fraction(STEPS * MICRO) / Fraction(mm_per_rev)


BELT = steps_per_mm(BELT_PITCH * TEETH)
SCREW = steps_per_mm(LEAD)


def drives() -> str:
    w, h = 860, 430
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(430, 44, f"The same motor, {STEPS} steps × {MICRO} microsteps = {STEPS * MICRO:,} a turn, on two drives", "middle", 17, weight="bold"))
    # belt drive
    cx, cy, r = 200, 190, 58
    p.append(f'<rect x="{cx - 150}" y="{cy - r - 6}" width="300" height="12" rx="6" fill="{shade(CNC, -0.2)}"/>')
    for i in range(TEETH):
        a = 2 * math.pi * i / TEETH
        p.append(f'<line x1="{cx + (r - 8) * math.cos(a):.1f}" y1="{cy + (r - 8) * math.sin(a):.1f}" x2="{cx + r * math.cos(a):.1f}" '
                 f'y2="{cy + r * math.sin(a):.1f}" stroke="{shade(STEEL, -0.45)}" stroke-width="5"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{r - 6}" fill="{STEEL}" stroke="{shade(STEEL, -0.4)}"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="{shade(STEEL, -0.5)}"/>')
    p.append(arrow(cx + 60, cy - r - 22, cx + 140, cy - r - 22))
    p.append(label(cx, cy + r + 40, f"Belt: {TEETH}-tooth pulley, teeth {BELT_PITCH} mm apart", "middle", 15, weight="bold"))
    p.append(label(cx, cy + r + 62, f"one turn moves the belt {TEETH} × {BELT_PITCH} = {BELT_PITCH * TEETH} mm", "middle", 13, MUTED))
    p.append(label(cx, cy + r + 96, f"{STEPS * MICRO:,} ÷ {BELT_PITCH * TEETH} = {BELT} steps/mm", "middle", 16, CNC, "bold"))
    p.append(label(cx, cy + r + 118, f"one microstep = {float(1 / BELT):.3f} mm", "middle", 13, MUTED))
    # lead screw
    x0, y0, L = 500, 190, 300
    p.append(f'<rect x="{x0}" y="{y0 - 14}" width="{L}" height="28" fill="url(#gloss)"/>')
    p.append(f'<rect x="{x0}" y="{y0 - 14}" width="{L}" height="28" fill="{STEEL}" opacity="0.8"/>')
    for x in range(x0 + 6, x0 + L, 16):
        p.append(f'<line x1="{x}" y1="{y0 - 14}" x2="{x + 10}" y2="{y0 + 14}" stroke="{shade(STEEL, -0.45)}" stroke-width="3"/>')
    p.append(f'<rect x="{x0 + 110}" y="{y0 - 30}" width="60" height="60" rx="6" fill="{AMBER}" opacity="0.9"/>')
    p.append(label(x0 + 140, y0 + 5, "nut", "middle", 13, weight="bold"))
    p.append(arrow(x0 + 180, y0 - 44, x0 + 240, y0 - 44))
    p.append(label(x0 + L / 2, cy + r + 40, f"Lead screw: {LEAD} mm lead", "middle", 15, weight="bold"))
    p.append(label(x0 + L / 2, cy + r + 62, f"one turn moves the nut {LEAD} mm", "middle", 13, MUTED))
    p.append(label(x0 + L / 2, cy + r + 96, f"{STEPS * MICRO:,} ÷ {LEAD} = {SCREW} steps/mm", "middle", 16, CNC, "bold"))
    p.append(label(x0 + L / 2, cy + r + 118, f"one microstep = {float(1 / SCREW):.3f} mm", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), f"One stepper motor, {STEPS * MICRO:,} microsteps a turn, on two drives. A {TEETH}-tooth pulley with "
               f"teeth {BELT_PITCH} mm apart moves its belt {BELT_PITCH * TEETH} mm a turn: {BELT} steps per millimetre, "
               f"{float(1 / BELT):.3f} mm a microstep. A lead screw with an {LEAD} mm lead moves its nut {LEAD} mm a turn: "
               f"{SCREW} steps per millimetre, {float(1 / SCREW):.3f} mm a microstep.")


def limits() -> str:
    w, h = 860, 400
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(430, 44, "Two ways GRBL stops an axis at the end of its travel", "middle", 17, weight="bold"))
    for row, (name, sub, col, y) in enumerate((
            ("Soft limit ($20)", "checked before the move: a target past $130 is refused", GREEN, 120),
            ("Hard limit ($21)", "a switch closes during the move: everything stops at once", RED, 260))):
        x0, x1 = 80, 640
        p.append(label(60, y - 30, name, "start", 16, weight="bold"))
        p.append(label(60, y - 10, sub, "start", 13, MUTED))
        p.append(f'<rect x="{x0}" y="{y + 10}" width="{x1 - x0}" height="16" rx="8" fill="{shade(CNC, 0.6)}"/>')
        p.append(label(x0, y + 48, "machine zero", "start", 13, MUTED))
        p.append(label(x1, y + 48, "end of travel", "end", 13, MUTED))
        p.append(f'<rect x="{x1}" y="{y + 2}" width="14" height="32" fill="{shade(STEEL, -0.3)}"/>')
        if row == 0:
            p.append(f'<circle cx="{x0 + 300}" cy="{y + 18}" r="12" fill="{CNC}"/>')
            p.append(f'<path d="M {x0 + 316},{y + 18} L {x1 + 80},{y + 18}" stroke="{MUTED}" stroke-dasharray="6 5" stroke-width="2.4" fill="none"/>')
            p.append(label(x1 + 84, y + 23, "target", "start", 13, MUTED))
            p.append(label(x0 + 300, y + 48, "move refused: alarm, position kept", "middle", 13, GREEN, "bold"))
        else:
            p.append(f'<circle cx="{x1 - 14}" cy="{y + 18}" r="12" fill="{CNC}"/>')
            p.append(arrow(x0 + 300, y + 18, x1 - 30, y + 18, AMBER))
            p.append(label(x1 - 20, y - 4, "switch hit: alarm, steps likely lost", "end", 13, RED, "bold"))
    p.append(label(430, 372, "Soft limits need homing on and $130 to $132 set to the real travel.", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "Soft and hard limits compared. A soft limit is checked before a move: a target past the "
               "maximum travel is refused with an alarm, and the axis keeps its position. A hard limit is a switch at the end "
               "of travel that closes during a move: GRBL stops at once, raises an alarm, and steps have likely been lost. "
               "Soft limits need homing enabled and the maximum travel settings set to the real travel.")


if __name__ == "__main__":
    render("calibration", {"drives.svg": drives, "limits.svg": limits})
    print("belt", BELT, "screw", SCREW)
