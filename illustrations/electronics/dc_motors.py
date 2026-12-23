"""Figures for electronics/dc_motors.md.

    python3 illustrations/electronics/dc_motors.py

hbridge.svg: four switches around a motor, the "H" (Wikipedia, H-bridge). Forward and reverse close
opposite diagonal pairs; brake closes both low switches so the motor's terminals are connected together;
closing both switches on one side shorts the supply, shoot-through.

decay.svg: TI's DRV8833 datasheet, Table 2: PWM on xIN1 with xIN2 low alternates forward with coast
(fast decay); xIN1 high with PWM on xIN2 alternates forward with brake (slow decay).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ELEC, arrow, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

WIRE = "#4a5568"


def bridge(ox, oy, closed, flow, title, colour, note):
    """One H-bridge at (ox, oy). closed: set of 'S1'..'S4'. flow: list of polyline points for current."""
    out = []
    L, R, T, B = ox + 30, ox + 170, oy + 40, oy + 200
    mx, my = (L + R) / 2, (T + B) / 2
    out.append(label((L + R) / 2, oy + 14, title, "middle", 14, shade(colour, -0.35), "bold"))
    out.append(f'<line x1="{L}" y1="{T}" x2="{R}" y2="{T}" stroke="{WIRE}" stroke-width="2.5"/>')
    out.append(f'<line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="{WIRE}" stroke-width="2.5"/>')
    out.append(label(R + 8, T + 4, "+V", "start", 11, MUTED, "bold"))
    out.append(label(R + 8, B + 4, "0 V", "start", 11, MUTED, "bold"))
    sw = {"S1": (L, T, my), "S2": (L, my, B), "S3": (R, T, my), "S4": (R, my, B)}
    for name, (x, y0, y1) in sw.items():
        on = name in closed
        ym = (y0 + y1) / 2
        out.append(f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{ym - 14}" stroke="{WIRE}" stroke-width="2.5"/>')
        out.append(f'<line x1="{x}" y1="{ym + 14}" x2="{x}" y2="{y1}" stroke="{WIRE}" stroke-width="2.5"/>')
        if on:
            out.append(f'<line x1="{x}" y1="{ym - 14}" x2="{x}" y2="{ym + 14}" stroke="{WIRE}" stroke-width="3.5"/>')
        else:
            out.append(f'<line x1="{x}" y1="{ym + 14}" x2="{x + 14}" y2="{ym - 10}" stroke="{WIRE}" stroke-width="2.5"/>')
        out.append(f'<circle cx="{x}" cy="{ym - 14}" r="3" fill="{WIRE}"/><circle cx="{x}" cy="{ym + 14}" r="3" fill="{WIRE}"/>')
        out.append(label(x + (-10 if x == L else 10), ym + 4, name, "end" if x == L else "start", 11, MUTED, "bold"))
    # motor across the middle
    out.append(f'<line x1="{L}" y1="{my}" x2="{mx - 24}" y2="{my}" stroke="{WIRE}" stroke-width="2.5"/>')
    out.append(f'<line x1="{mx + 24}" y1="{my}" x2="{R}" y2="{my}" stroke="{WIRE}" stroke-width="2.5"/>')
    out.append(f'<circle cx="{mx}" cy="{my}" r="22" fill="{shade(ELEC, 0.7)}" stroke="{shade(ELEC, -0.3)}" stroke-width="2"/>')
    out.append(label(mx, my + 5, "M", "middle", 15, shade(ELEC, -0.5), "bold"))
    if flow:
        pp = flow(L, R, T, B, mx, my)
        pts = " ".join(f"{x:.0f},{y:.0f}" for x, y in pp)
        out.append(f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="5" stroke-opacity="0.55" '
                   f'stroke-linejoin="round"/>')
        (xa, ya), (xb, yb) = pp[-2], pp[-1]
        out.append(arrow(xa, ya + (yb - ya) * 0.6, xb, yb, colour, 2.4))
    out.append(label((L + R) / 2, B + 30, note, "middle", 12, shade(colour, -0.35)))
    return "\n".join(out)


def hbridge() -> str:
    w, h = 900, 330
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "An H-bridge: four switches, and which pair is closed", "middle", 17, weight="bold"))
    fwd = lambda L, R, T, B, mx, my: [(L - 8, T + 8), (L - 8, my - 8), (R + 8, my - 8), (R + 8, B - 8)]
    rev = lambda L, R, T, B, mx, my: [(R + 8, T + 8), (R + 8, my + 8), (L - 8, my + 8), (L - 8, B - 8)]
    short = lambda L, R, T, B, mx, my: [(L - 10, T + 6), (L - 10, B - 6)]
    panels = (({"S1", "S4"}, fwd, "forward", GREEN, "S1 + S4: current left to right"),
              ({"S3", "S2"}, rev, "reverse", AMBER, "S3 + S2: right to left"),
              ({"S2", "S4"}, None, "brake", ELEC, "S2 + S4: terminals joined"),
              ({"S1", "S2"}, short, "shoot-through", RED, "S1 + S2: supply shorted"))
    for i, (closed, flow, title, col, note) in enumerate(panels):
        p.append(bridge(30 + i * 215, 60, closed, flow, title, col, note))
    return svg(w, h, "\n".join(p), "Four H-bridges, each with a motor across the middle of four switches, S1 and S2 "
               "on the left from the supply down to 0 volts, S3 and S4 on the right. Forward: S1 and S4 closed, current "
               "flows left to right through the motor. Reverse: S3 and S2 closed, current flows the other way. Brake: "
               "S2 and S4 closed, joining the motor's terminals. Shoot-through: S1 and S2 closed together, shorting the "
               "supply through the left side.")


def decay() -> str:
    w, h = 900, 400
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "PWM on a DRV8833: what the motor sees between pulses", "middle", 17, weight="bold"))
    x0, x1 = 230, 820
    per = (x1 - x0) / 4
    rows = (("AIN1 = PWM, AIN2 = 0", "coast", MUTED, "fast decay: drive, then coast"),
            ("AIN1 = 1, AIN2 = PWM", "brake", ELEC, "slow decay: drive, then brake"))
    for r, (pins, off, offc, note) in enumerate(rows):
        y = 120 + r * 130
        p.append(label(x0 - 16, y + 4, pins, "end", 13, weight="bold"))
        p.append(label(x0 - 16, y + 22, note, "end", 12, MUTED))
        for k in range(4):
            xa = x0 + k * per
            p.append(f'<rect x="{xa}" y="{y - 22}" width="{per * 0.6}" height="44" fill="{shade(GREEN, 0.45)}" stroke="{shade(GREEN, -0.3)}"/>')
            p.append(label(xa + per * 0.3, y + 5, "forward", "middle", 12, shade(GREEN, -0.5), "bold"))
            p.append(f'<rect x="{xa + per * 0.6}" y="{y - 22}" width="{per * 0.4}" height="44" fill="{shade(offc, 0.6)}" stroke="{shade(offc, -0.3)}"/>')
            p.append(label(xa + per * 0.8, y + 5, off, "middle", 12, shade(offc, -0.5), "bold"))
    p.append(label((x0 + x1) / 2, 346, "Both rows drive the motor for 60% of each cycle. In the second, the PWM pin", "middle", 13, MUTED))
    p.append(label((x0 + x1) / 2, 364, "is high for the braking part, so its duty cycle is the inverse: 40%.", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "Two timelines of PWM speed control on a DRV8833 at 60 percent duty. With AIN1 "
               "pulsed and AIN2 low, each cycle alternates forward drive with coasting, called fast decay. With AIN1 high "
               "and AIN2 pulsed, each cycle alternates forward drive with braking, called slow decay.")


if __name__ == "__main__":
    render("dc_motors", {"hbridge.svg": hbridge, "decay.svg": decay})
