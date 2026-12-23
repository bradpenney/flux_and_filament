"""Figures for cnc/running_a_job.md.

    python3 illustrations/cnc/running_a_job.py

GRBL v1.1's states and the commands between them, from the gnea/grbl wiki ("Grbl v1.1 Commands"):
with homing enabled, Grbl powers up in Alarm "because it does not know its position"; $H homes; $X unlocks
"only ... in emergency situations. The position has likely been lost"; "!" feed hold decelerates to a stop
and suspends, "~" resumes; Ctrl-X soft reset during motion throws an alarm because "position may be lost";
a hard limit is Alarm 1, "Re-homing is highly recommended"; $C toggles check mode and leaving it soft-resets.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CNC, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, pill, shade, svg  # noqa: E402

STATES = {  # name: (x, y, colour)
    "Alarm": (150, 230, RED),
    "Idle": (430, 230, GREEN),
    "Run": (710, 230, CNC),
    "Hold": (710, 410, AMBER),
    "Jog": (430, 110, shade(CNC, 0.3)),
    "Check": (430, 410, shade(GREEN, -0.2)),
}


def _edge(a, b, text_, dy=0, dx=0, colour=AMBER, dash="", bend=0, anchor="middle", tx=None, ty=None):
    (x1, y1, _), (x2, y2, _) = STATES[a], STATES[b]
    # trim to the pills' edges
    sx, sy = (x2 - x1), (y2 - y1)
    n = max(abs(sx), abs(sy)) or 1
    ox, oy = (62 if abs(sx) >= abs(sy) else 0), (24 if abs(sy) > abs(sx) else 0)
    ux, uy = (sx / n, sy / n)
    p1 = (x1 + ux * ox + dx, y1 + uy * oy + dy)
    p2 = (x2 - ux * ox + dx, y2 - uy * oy + dy)
    mx, my = (p1[0] + p2[0]) / 2 + bend * (-uy), (p1[1] + p2[1]) / 2 + bend * ux
    d = f'M {p1[0]:.1f},{p1[1]:.1f} Q {mx:.1f},{my:.1f} {p2[0]:.1f},{p2[1]:.1f}'
    out = [f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="2.4"{dash} marker-end="url(#arrow)"/>']
    lx = tx if tx is not None else (p1[0] + p2[0]) / 2 + bend * (-uy) * 0.5
    ly = ty if ty is not None else (p1[1] + p2[1]) / 2 + bend * ux * 0.5
    for i, line in enumerate(text_.split("\n")):
        out.append(label(lx, ly + 16 * i, line, anchor, 13, weight="bold" if i == 0 else "normal", fill=None or ("#e6e6e6" if i == 0 else MUTED)))
    return out


def states() -> str:
    w, h = 860, 480
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(430, 40, "GRBL is always in one state; every button in the sender moves it to another", "middle", 17, weight="bold"))
    p += _edge("Alarm", "Idle", "$H: home\nposition known", dy=-10, ty=186)
    p += _edge("Alarm", "Idle", "", dy=12, colour=MUTED, dash=' stroke-dasharray="6 5"')
    p.append(label(290, 266, "$X: unlock without homing", "middle", 13, MUTED, "bold"))
    p.append(label(290, 282, "(position not trusted)", "middle", 13, MUTED))
    p += _edge("Idle", "Run", "start the file", dy=-10, ty=200)
    p += _edge("Run", "Idle", "file ends", dy=12, ty=270)
    p += _edge("Run", "Hold", "", dx=-14)
    p.append(label(680, 320, "! feed hold", "end", 13, weight="bold"))
    p += _edge("Hold", "Run", "", dx=14)
    p.append(label(740, 320, "~ resume", "start", 13, weight="bold"))
    p += _edge("Idle", "Jog", "", dx=-14)
    p += _edge("Jog", "Idle", "", dx=14)
    p.append(label(400, 172, "jog", "end", 13, weight="bold"))
    p += _edge("Idle", "Check", "", dx=-14)
    p += _edge("Check", "Idle", "", dx=14)
    p.append(label(400, 320, "$C", "end", 13, weight="bold"))
    p.append(label(460, 320, "$C again", "start", 13, weight="bold"))
    p += _edge("Run", "Alarm", "", bend=-190, colour=RED)
    p.append(label(250, 350, "hard limit, or reset while moving:", "middle", 13, RED, "bold"))
    p.append(label(250, 366, "back to Alarm, home again", "middle", 13, RED))
    for name, (x, y, col) in STATES.items():
        p += pill(x, y, name, col, wpx=120, size=16, h=44)
    p.append(label(150, 160, "power on, homing enabled", "middle", 13, MUTED, "bold"))
    p.append(f'<line x1="150" y1="168" x2="150" y2="202" stroke="{MUTED}" stroke-width="2.4" marker-end="url(#arrow)"/>')
    p.append(label(150, 452, "Alarm: motion locked until homed", "middle", 13, RED, "bold"))
    p.append(label(710, 452, "Hold: stopped, spindle still turning", "middle", 13, AMBER, "bold"))
    return svg(w, h, "\n".join(p), "GRBL's states. With homing enabled it powers up in Alarm. $H homes it into Idle; $X unlocks "
               "into Idle without homing, position not trusted. From Idle: starting a file goes to Run and the file ending returns "
               "to Idle; jogging goes to Jog and back; $C enters Check mode and $C again leaves it. From Run, ! feed hold goes to "
               "Hold, where motion stops but the spindle keeps turning, and ~ resumes. A hard limit, or a reset while moving, "
               "drops the machine into Alarm, and it has to be homed again.")


if __name__ == "__main__":
    render("running_a_job", {"states.svg": states})
