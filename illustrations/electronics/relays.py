"""Figures for electronics/relays.md.

    python3 illustrations/electronics/relays.py

inside.svg: a relay's coil, iron armature, spring and contacts, unpowered and powered (Wikipedia, Relay;
the COM/NO/NC terminal names from components101's 5 V relay pinout). Unpowered, the spring holds COM against
NC; powered, the coil's field pulls the armature down and COM moves to NO.

isolation.svg: the two circuits. The Arduino side: pin, transistor, the 5 V coil (Songle SRD-05VDC-SL-C:
70 ohm, 71.4 mA) with its flyback diode. The load side: a 12 V supply, the contacts and a lamp. Nothing
connects them but the coil's magnetic field (Omron G5LE: 2,000 VAC between coil and contacts for 1 min).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ELEC, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, common_defs, panel, shade, svg  # noqa: E402

WIRE = "#4a5568"
COPPER = "#c05621"
IRON = "#718096"


def relay(ox, oy, powered):
    out = []
    # coil: a bobbin with windings
    out.append(f'<rect x="{ox + 20}" y="{oy + 120}" width="70" height="90" rx="6" fill="{shade(IRON, 0.5)}" stroke="{WIRE}" stroke-width="2"/>')
    for k in range(7):
        y = oy + 128 + k * 11
        out.append(f'<line x1="{ox + 16}" y1="{y}" x2="{ox + 94}" y2="{y + 4}" stroke="{COPPER}" stroke-width="4" stroke-linecap="round"/>')
    out.append(label(ox + 55, oy + 232, "coil", "middle", 13, MUTED, "bold"))
    if powered:
        out.append(label(ox + 55, oy + 250, "71.4 mA flowing", "middle", 12, shade(ELEC, -0.2), "bold"))
        for r in (30, 46):
            out.append(f'<ellipse cx="{ox + 55}" cy="{oy + 112}" rx="{r + 14}" ry="{r / 3:.0f}" fill="none" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="4 4"/>')
    else:
        out.append(label(ox + 55, oy + 250, "no current", "middle", 12, MUTED))
    # armature pivoting at left, tip at right
    px, py = ox + 10, oy + 100
    tipx, tipy = (ox + 210, oy + 92) if powered else (ox + 210, oy + 62)
    out.append(f'<line x1="{px}" y1="{py}" x2="{tipx}" y2="{tipy}" stroke="{IRON}" stroke-width="9" stroke-linecap="round"/>')
    out.append(f'<circle cx="{px}" cy="{py}" r="6" fill="{WIRE}"/>')
    out.append(label(ox + 100, (oy + 66) if not powered else (oy + 88), "armature", "middle", 12, MUTED, "bold"))
    # spring pulling the armature up
    sx = ox + 150
    sy_top = oy + 20
    sy_bot = py + (tipy - py) * (sx - px) / (tipx - px)
    pts = [(sx, sy_top)]
    n = 8
    for k in range(1, n):
        pts.append((sx + (8 if k % 2 else -8), sy_top + (sy_bot - sy_top) * k / n))
    pts.append((sx, sy_bot - 4))
    out.append(f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{WIRE}" stroke-width="2"/>')
    out.append(f'<line x1="{sx - 16}" y1="{sy_top}" x2="{sx + 16}" y2="{sy_top}" stroke="{WIRE}" stroke-width="3"/>')
    out.append(label(sx + 14, sy_top + 14, "spring", "start", 12, MUTED, "bold"))
    # contacts: NC above the tip, NO below
    nc_y, no_y = oy + 52, oy + 102
    for y, name, closed in ((nc_y, "NC", not powered), (no_y, "NO", powered)):
        col = GREEN if closed else MUTED
        out.append(f'<line x1="{ox + 205}" y1="{y}" x2="{ox + 270}" y2="{y}" stroke="{WIRE}" stroke-width="3"/>')
        out.append(f'<circle cx="{ox + 210}" cy="{y}" r="5" fill="{shade(col, 0.2)}" stroke="{WIRE}"/>')
        out.append(label(ox + 278, y + 5, name, "start", 14, shade(col, -0.4) if closed else MUTED, "bold"))
    out.append(label(tipx - 14, tipy + (22 if not powered else -12), "COM", "end", 12, MUTED, "bold"))
    out.append(f'<circle cx="{tipx}" cy="{tipy}" r="6" fill="{GREEN}" stroke="{WIRE}"/>')
    return "\n".join(out)


def inside() -> str:
    w, h = 900, 380
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "A relay: a coil that moves a switch", "middle", 17, weight="bold"))
    p.append(label(230, 80, "Coil off: the spring holds COM on NC", "middle", 14, MUTED, "bold"))
    p.append(label(680, 80, "Coil on: the field pulls COM to NO", "middle", 14, shade(ELEC, -0.2), "bold"))
    p.append(relay(80, 90, False))
    p.append(relay(530, 90, True))
    return svg(w, h, "\n".join(p), "Two views of a relay. A copper-wound coil sits under a pivoting iron armature "
               "held up by a spring; the armature carries the common contact, COM. With the coil off, the spring holds "
               "COM against the normally closed contact, NC. With current in the coil, its magnetic field pulls the "
               "armature down, and COM moves to the normally open contact, NO.")


def isolation() -> str:
    w, h = 900, 400
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Two circuits, joined only by a magnetic field", "middle", 17, weight="bold"))
    # divider
    p.append(f'<line x1="470" y1="70" x2="470" y2="360" stroke="{MUTED}" stroke-width="2" stroke-dasharray="7 6"/>')
    p.append(label(240, 80, "Control side: 5 V, the Arduino", "middle", 14, shade(ELEC, -0.2), "bold"))
    p.append(label(690, 80, "Load side: 12 V, a lamp", "middle", 14, shade(AMBER, -0.3), "bold"))
    # control side: +5 V -> coil -> transistor collector; emitter -> 0 V; diode across the coil, cathode to +5 V
    W = lambda x1, y1, x2, y2: f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{WIRE}" stroke-width="2.5"/>'
    p.append(f'<rect x="50" y="250" width="90" height="60" rx="6" fill="{shade("#3182ce", 0.6)}" stroke="{WIRE}"/>')
    p.append(label(95, 276, "Arduino", "middle", 13, weight="bold"))
    p.append(label(95, 294, "pin 7", "middle", 12, MUTED))
    p.append(W(140, 280, 234, 280))
    p.append(label(187, 272, "1 kΩ", "middle", 12, MUTED))
    p.append(f'<circle cx="260" cy="280" r="26" fill="none" stroke="{WIRE}" stroke-width="2"/>')
    p.append(W(234, 280, 248, 280)); p.append(W(248, 264, 248, 296))
    p.append(W(248, 272, 268, 258)); p.append(W(248, 288, 268, 302))
    p.append(label(292, 300, "transistor", "start", 12, MUTED))
    p.append(W(268, 258, 268, 250)); p.append(W(268, 250, 440, 250))          # collector to the coil's bottom
    p.append(W(268, 302, 268, 345)); p.append(W(95, 310, 95, 345)); p.append(W(95, 345, 268, 345))
    p.append(label(180, 362, "0 V (Arduino GND)", "middle", 12, MUTED))
    p.append(W(330, 110, 440, 110)); p.append(label(326, 114, "+5 V", "end", 12, MUTED, "bold"))
    p.append(W(392, 110, 392, 140)); p.append(W(392, 230, 392, 250))
    p.append(f'<rect x="372" y="140" width="40" height="90" rx="5" fill="{shade("#718096", 0.5)}" stroke="{WIRE}"/>')
    for k in range(6):
        y = 148 + k * 14
        p.append(f'<line x1="368" y1="{y}" x2="416" y2="{y + 4}" stroke="{COPPER}" stroke-width="4" stroke-linecap="round"/>')
    p.append(label(320, 186, "coil", "end", 12, weight="bold")); p.append(label(320, 202, "70 Ω, 71.4 mA", "end", 12, MUTED))
    p.append(W(440, 110, 440, 172)); p.append(W(440, 192, 440, 250))
    p.append(f'<polygon points="430,192 450,192 440,174" fill="{WIRE}"/>'); p.append(W(430, 173, 450, 173))
    p.append(label(440, 270, "flyback diode", "middle", 11, MUTED))
    # magnetic coupling
    for r in (40, 56):
        p.append(f'<path d="M 470 {185 - r} A {r} {r} 0 0 1 470 {185 + r}" fill="none" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="4 4"/>')
    p.append(label(470, 380, "no wire crosses this line", "middle", 12, MUTED))
    # load side: supply, contacts, lamp
    p.append(f'<rect x="760" y="190" width="70" height="80" rx="6" fill="{shade(AMBER, 0.6)}" stroke="{WIRE}"/>')
    p.append(label(795, 226, "12 V", "middle", 14, weight="bold")); p.append(label(795, 244, "supply", "middle", 12, MUTED))
    p.append(W(795, 190, 795, 130)); p.append(W(795, 130, 560, 130))
    p.append(f'<circle cx="560" cy="130" r="5" fill="{WIRE}"/>'); p.append(label(560, 118, "COM", "middle", 12, MUTED, "bold"))
    p.append(W(560, 130, 600, 160))
    p.append(f'<circle cx="604" cy="166" r="5" fill="{GREEN}" stroke="{WIRE}"/>'); p.append(label(604, 190, "NO", "middle", 12, shade(GREEN, -0.4), "bold"))
    p.append(W(604, 166, 680, 166)); p.append(W(680, 166, 680, 220))
    p.append(f'<circle cx="680" cy="240" r="20" fill="{shade(AMBER, 0.75)}" stroke="{WIRE}" stroke-width="2"/>')
    p.append(W(666, 226, 694, 254)); p.append(W(694, 226, 666, 254))
    p.append(label(680, 290, "lamp", "middle", 12, MUTED))
    p.append(W(680, 260, 680, 320)); p.append(W(680, 320, 795, 320)); p.append(W(795, 320, 795, 270))
    return svg(w, h, "\n".join(p), "Two circuits side by side, separated by a dashed line. On the left, an Arduino "
               "pin drives a transistor through a 1 kilohm resistor; the transistor switches the relay's 5 volt coil, 70 "
               "ohms drawing 71.4 milliamps, with a flyback diode across it. On the right, a 12 volt supply feeds a lamp "
               "through the relay's COM and NO contacts. No wire crosses between the two sides; only the coil's "
               "magnetic field reaches the contacts.")


if __name__ == "__main__":
    render("relays", {"inside.svg": inside, "isolation.svg": isolation})
