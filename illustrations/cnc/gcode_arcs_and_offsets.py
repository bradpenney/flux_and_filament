"""Figures for cnc/gcode_arcs_and_offsets.md.

    python3 illustrations/cnc/gcode_arcs_and_offsets.py

arc.svg: G0 X0 Y0 then G2 X20 Y0 I10 J0: the centre is the start plus (I, J) = (10, 0), both radii are 10, and the
clockwise arc (viewed from +Z, LinuxCNC's G2 definition) passes over the top through (10, 10). Beside it, the
same line typed with I9: the centre moves to (9, 0), the start radius is 9 and the end radius 11. GRBL's gcode.c
refuses an arc whose radii differ by more than 0.5 mm (error 33, "Motion command target is invalid").

modes.svg: one line, G1 X10, sent with the bit at X30: under G90 it goes to X10, under G91 it moves 10 mm to X40.

offsets.svg: GRBL's own formula (gcode.c): WPos = MPos - WCS - G92 - TLO. Illustrative X numbers: machine position
150, G54 offset 100, no G92: work X is 50. Then G92 X0 there: the G92 offset becomes 50 and work X reads 0.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CNC, WOOD, arrow, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

INK = "#1a202c"
WIRE = "#4a5568"


def arc() -> str:
    w, h = 900, 430
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "G2 X20 Y0 I10 J0, from X0 Y0", "middle", 17, weight="bold"))
    k = 12  # px per mm

    def axes(ox, oy):
        out = [f'<line x1="{ox - 20}" y1="{oy}" x2="{ox + 26 * k}" y2="{oy}" stroke="{MUTED}" stroke-width="1"/>',
               f'<line x1="{ox}" y1="{oy + 40}" x2="{ox}" y2="{oy - 14 * k}" stroke="{MUTED}" stroke-width="1"/>',
               label(ox + 26 * k + 6, oy + 4, "X", "start", 12, MUTED), label(ox + 4, oy - 14 * k - 4, "Y", "start", 12, MUTED)]
        return "\n".join(out)

    # left: the good arc
    ox, oy = 90, 290
    P = lambda x, y: (ox + x * k, oy - y * k)
    p.append(axes(ox, oy))
    sx, sy = P(0, 0)
    ex, ey = P(20, 0)
    cx, cy = P(10, 0)
    p.append(f'<path d="M {sx} {sy} A {10 * k} {10 * k} 0 0 1 {ex} {ey}" fill="none" stroke="{CNC}" stroke-width="3.5"/>')
    p.append(f'<polygon points="{cx + 6},{cy - 10 * k - 7} {cx + 20},{cy - 10 * k} {cx + 6},{cy - 10 * k + 7}" fill="{CNC}"/>')
    p.append(arrow(sx, sy + 18, cx - 6, cy + 18, AMBER, 2.2))
    p.append(label((sx + cx) / 2, sy + 36, "I10 J0: start to centre", "middle", 12, shade(AMBER, -0.4), "bold"))
    for (x, y), name, anchor, dx in (((sx, sy), "start (0, 0)", "end", -8), ((ex, ey), "end (20, 0)", "start", 8)):
        p.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{GREEN}" stroke="{WIRE}"/>')
        p.append(label(x + dx, y - 10, name, anchor, 12, INK, "bold"))
    p.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="{AMBER}" stroke="{WIRE}"/>')
    p.append(label(cx, cy - 12, "centre (10, 0)", "middle", 12, INK, "bold"))
    p.append(label(cx, cy - 10 * k - 14, "clockwise, seen from above", "middle", 12, MUTED))
    p.append(label(cx, 405, "both radii 10 mm: a true semicircle", "middle", 13, shade(GREEN, -0.4), "bold"))
    # right: the typo
    ox, oy = 520, 250
    P = lambda x, y: (ox + x * k, oy - y * k)
    p.append(axes(ox, oy))
    sx, sy = P(0, 0)
    ex, ey = P(20, 0)
    cx, cy = P(9, 0)
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{9 * k}" fill="none" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{11 * k}" fill="none" stroke="{RED}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    p.append(f'<line x1="{cx}" y1="{cy}" x2="{sx}" y2="{sy}" stroke="{MUTED}" stroke-width="2"/>')
    p.append(f'<line x1="{cx}" y1="{cy}" x2="{ex}" y2="{ey}" stroke="{RED}" stroke-width="2"/>')
    for (x, y) in ((sx, sy), (ex, ey)):
        p.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{GREEN}" stroke="{WIRE}"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="{AMBER}" stroke="{WIRE}"/>')
    p.append(label((sx + cx) / 2, sy + 22, "9 mm", "middle", 12, MUTED, "bold"))
    p.append(label((ex + cx) / 2, sy + 22, "11 mm", "middle", 12, RED, "bold"))
    p.append(label(ox + 10 * k, 84, "Typed as I9: centre at (9, 0)", "middle", 14, INK, "bold"))
    p.append(label(ox + 10 * k, 405, "radii differ by 2 mm: GRBL refuses it (error 33)", "middle", 13, RED, "bold"))
    return svg(w, h, "\n".join(p), "Two plots on X and Y axes. On the left, an arc from a start at 0, 0 to an end "
               "at 20, 0 with I10 J0: an amber arrow from the start to the centre at 10, 0, and a clockwise semicircle "
               "over the top through 10, 10; both radii are 10 millimetres. On the right, the same line typed with I9: "
               "the centre moves to 9, 0, the start is 9 millimetres from it and the end 11, shown as two dashed "
               "circles that don't meet; GRBL refuses this arc with error 33.")


def modes() -> str:
    w, h = 900, 300
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "One line, two meanings: G1 X10 with the bit at X30", "middle", 17, weight="bold"))
    x0, k = 100, 12
    for i, (mode, target, col, note) in enumerate((("G90", 10, GREEN, "absolute: go to X10"), ("G91", 40, RED, "incremental: move 10 mm, to X40"))):
        y = 120 + i * 100
        p.append(f'<line x1="{x0}" y1="{y}" x2="{x0 + 50 * k}" y2="{y}" stroke="{MUTED}" stroke-width="1.5"/>')
        for t in range(0, 51, 10):
            p.append(f'<line x1="{x0 + t * k}" y1="{y - 5}" x2="{x0 + t * k}" y2="{y + 5}" stroke="{MUTED}" stroke-width="1.5"/>')
            p.append(label(x0 + t * k, y + 22, f"X{t}", "middle", 11, MUTED))
        p.append(label(x0 - 20, y + 5, mode, "end", 15, INK, "bold"))
        p.append(f'<circle cx="{x0 + 30 * k}" cy="{y}" r="7" fill="{CNC}"/>')
        p.append(arrow(x0 + 30 * k, y - 16, x0 + target * k + (6 if target < 30 else -6), y - 16, col, 2.6))
        p.append(f'<circle cx="{x0 + target * k}" cy="{y}" r="7" fill="none" stroke="{col}" stroke-width="2.5"/>')
        p.append(label(x0 + 50 * k + 20, y + 5, note.split(": ")[0] + ":", "start", 12, shade(col, -0.35), "bold"))
        p.append(label(x0 + 50 * k + 20, y + 21, note.split(": ")[1], "start", 12, shade(col, -0.35), "bold"))
    return svg(w, h, "\n".join(p), "Two number lines from X0 to X50 with the bit at X30. Under G90, absolute "
               "mode, G1 X10 moves the bit to X10, 20 millimetres to the left. Under G91, incremental mode, the same "
               "line moves it 10 millimetres to the right, to X40.")


def offsets() -> str:
    w, h = 900, 360
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Where work X comes from: WPos = MPos − G54 − G92 − TLO", "middle", 17, weight="bold"))
    x0, k = 70, 3.6
    rows = [("Before", 100, 0, "work X = 150 − 100 − 0 = 50"),
            ("After G92 X0", 100, 50, "work X = 150 − 100 − 50 = 0")]
    for i, (name, wcs, g92, note) in enumerate(rows):
        y = 110 + i * 120
        p.append(label(x0, y - 26, name, "start", 14, INK, "bold"))
        # machine zero to WCS
        p.append(f'<rect x="{x0}" y="{y - 12}" width="{wcs * k:.0f}" height="24" fill="{shade(CNC, 0.45)}" stroke="{CNC}"/>')
        p.append(label(x0 + wcs * k / 2, y + 5, f"G54 offset {wcs}", "middle", 12, INK, "bold"))
        x = x0 + wcs * k
        if g92:
            p.append(f'<rect x="{x:.0f}" y="{y - 12}" width="{g92 * k:.0f}" height="24" fill="{shade(RED, 0.55)}" stroke="{RED}"/>')
            p.append(label(x + g92 * k / 2, y + 5, f"G92 {g92}", "middle", 12, INK, "bold"))
        else:
            p.append(f'<rect x="{x:.0f}" y="{y - 12}" width="{50 * k:.0f}" height="24" fill="{shade(GREEN, 0.55)}" stroke="{GREEN}"/>')
            p.append(label(x + 25 * k, y + 5, "work X 50", "middle", 12, INK, "bold"))
        p.append(f'<line x1="{x0}" y1="{y - 22}" x2="{x0}" y2="{y + 22}" stroke="{INK}" stroke-width="2"/>')
        p.append(f'<line x1="{x0 + 150 * k:.0f}" y1="{y - 22}" x2="{x0 + 150 * k:.0f}" y2="{y + 22}" stroke="{AMBER}" stroke-width="3"/>')
        p.append(label(x0 + 150 * k + 10, y - 6, "bit: machine X 150", "start", 12, shade(AMBER, -0.4), "bold"))
        p.append(label(x0 + 150 * k + 10, y + 12, note, "start", 12, MUTED))
    p.append(label(x0, 330, "machine zero", "middle", 12, MUTED))
    p.append(label(450, 330, "Illustrative numbers. G92 shifts every coordinate system, and GRBL forgets it at a reset.", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "Two bars measuring the bit's X position from machine zero to machine X 150. "
               "Before: a G54 offset of 100, then work X of 50, so work X reads 50. After G92 X0 at the same spot: the "
               "G54 offset of 100 plus a G92 offset of 50 fill the whole distance, so work X reads 0 although the G54 "
               "offset never changed. The formula from GRBL's source: work position equals machine position minus "
               "the G54 offset, minus G92, minus the tool length offset.")


if __name__ == "__main__":
    render("gcode_arcs_and_offsets", {"arc.svg": arc, "modes.svg": modes, "offsets.svg": offsets})
