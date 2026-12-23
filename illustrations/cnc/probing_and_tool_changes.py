"""Figures for cnc/probing_and_tool_changes.md.

    python3 illustrations/cnc/probing_and_tool_changes.py

The probe sequence is UGS Platform's Z probe (ProbeModule ProbeService.performZProbe): probe down at the
fast feed, retract, probe again at the slow feed, return, then set work Z with G10 L20 from the second
contact and the plate thickness. G38.2 stops on contact and alarms if the travel ends first (GRBL v1.1
Interface wiki, alarms 4 and 5).

The stick-out figure is a worked example: 1.6 mm is the DWP611 manual's 1/16-inch back-out, used here only
as a plausible difference between two clampings.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CNC, STEEL, WOOD, arrow, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

PLATE = 15.0
STICK = 1.6


def bit(x, tip, length=120, w=22, colour=STEEL):
    """A flat end mill hanging from a collet, tip at y=tip."""
    top = tip - length
    p = [f'<rect x="{x - 30}" y="{top - 46}" width="60" height="46" rx="5" fill="{shade(CNC, -0.1)}"/>',
         f'<rect x="{x - w / 2}" y="{top}" width="{w}" height="{length}" fill="{colour}" stroke="{shade(colour, -0.4)}"/>']
    for y in range(int(tip - 60), int(tip - 4), 12):
        p.append(f'<line x1="{x - w / 2}" y1="{y}" x2="{x + w / 2}" y2="{y + 9}" stroke="{shade(colour, -0.45)}" stroke-width="2"/>')
    return "\n".join(p)


def sequence() -> str:
    w, h = 900, 440
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "A Z probe: touch, back off, touch slowly, then set Z", "middle", 17, weight="bold"))
    stock_y, plate_h = 330, 46
    p.append(f'<rect x="40" y="{stock_y}" width="{w - 80}" height="60" fill="{WOOD}"/>')
    p.append(label(54, stock_y + 36, "top of the stock", "start", 13, "#3b2a18", "bold"))
    steps = (("1  Fast touch", "G38.2 down at the fast feed", 0),
             ("2  Back off", "a short rapid move up", 26),
             ("3  Slow touch", "G38.2 again, slowly: the reading kept", 0),
             ("4  Set Z", f"G10 L20 P1 Z{PLATE:g}", 0))
    for i, (name, sub, lift) in enumerate(steps):
        cx = 150 + i * 200
        plate_top = stock_y - plate_h
        p.append(f'<rect x="{cx - 50}" y="{plate_top}" width="100" height="{plate_h}" rx="3" fill="{shade(STEEL, -0.15)}" stroke="{shade(STEEL, -0.5)}"/>')
        tip = plate_top - lift
        p.append(bit(cx, tip, 92))
        p.append(label(cx, 84, name, "middle", 15, weight="bold"))
        p.append(label(cx, 104, sub, "middle", 12, MUTED))
        if lift == 0 and i < 3:
            p.append(f'<circle cx="{cx}" cy="{plate_top}" r="7" fill="{GREEN}"/>')
        if i == 1:
            p.append(arrow(cx + 40, tip + 18, cx + 40, tip - 18))
        if i == 3:
            p.append(f'<line x1="{cx + 64}" y1="{plate_top}" x2="{cx + 64}" y2="{stock_y}" stroke="{AMBER}" stroke-width="2.4"/>')
            p.append(label(cx + 72, plate_top + 28, f"{PLATE:g} mm", "start", 13, AMBER, "bold"))
    p.append(label(450, 418, f"At contact the tip is {PLATE:g} mm above the stock, so setting Z = {PLATE:g} puts Z zero on the stock's top.", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "A Z probe in four steps, with a 15 mm touch plate lying on the stock. 1: the bit moves down "
               "at the fast feed until it touches the plate. 2: it backs off a few millimetres. 3: it touches again slowly, "
               "and that contact is the reading kept. 4: the tip is 15 mm above the stock, so G10 L20 P1 Z15 makes the current "
               "position Z 15, which puts Z zero on the stock's top. A clip on the bit completes the circuit when they touch.")


def stickout() -> str:
    w, h = 860, 420
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(430, 44, "Z zero belongs to the bit as it's clamped, not to the stock", "middle", 17, weight="bold"))
    k = 26  # px per mm in the depth zone
    stock_y = 250
    for i, (name, extra, col, verdict) in enumerate((
            ("First bit, zeroed on the stock", 0.0, STEEL, ("cuts the depth asked for", GREEN)),
            (f"Second bit, {STICK:g} mm further out, old zero", STICK, shade(STEEL, 0.15), (f"cuts {STICK:g} mm too deep", RED)))):
        x0 = 60 + i * 400
        p.append(f'<rect x="{x0}" y="{stock_y}" width="340" height="80" fill="{WOOD}"/>')
        cx = x0 + 170
        tip = stock_y + extra * k
        p.append(f'<rect x="{cx - 22}" y="{stock_y}" width="44" height="{extra * k + 0.01:.1f}" fill="{shade(WOOD, -0.45)}"/>')
        p.append(bit(cx, tip, 96 + extra * k))
        p.append(label(cx, 84, name, "middle", 14, weight="bold"))
        p.append(f'<line x1="{x0 - 6}" y1="{stock_y}" x2="{x0 + 346}" y2="{stock_y}" stroke="{CNC}" stroke-dasharray="7 5" stroke-width="2"/>')
        p.append(label(x0 + 346, stock_y - 8, "Z = 0 as set", "end", 12, CNC, "bold"))
        p.append(label(cx, stock_y + 112, verdict[0], "middle", 14, verdict[1], "bold"))
        if extra:
            p.append(f'<line x1="{cx + 40}" y1="{stock_y}" x2="{cx + 40}" y2="{tip:.1f}" stroke="{AMBER}" stroke-width="2.4"/>')
            p.append(label(cx + 48, stock_y + extra * k / 2 + 5, f"{STICK:g} mm", "start", 13, "#3b2a18", "bold"))
    p.append(label(430, 396, "Both bits are told Z = 0. Only a new probe tells the controller where the new tip is.", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), f"Two bits sent to the same Z zero. The first was zeroed on the stock's top and stops there. "
               f"The second was clamped sticking {STICK:g} mm further out of the collet; with the old zero it goes {STICK:g} mm "
               f"below the stock's top, so every pass cuts {STICK:g} mm too deep. Only a new probe tells the controller where "
               f"the new tip is.")


if __name__ == "__main__":
    render("probing_and_tool_changes", {"sequence.svg": sequence, "stickout.svg": stickout})
