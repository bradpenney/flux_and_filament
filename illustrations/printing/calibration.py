"""Figures for printing/calibration.md.

    python3 illustrations/printing/calibration.py

order.svg: the five filament calibrations in the order OrcaSlicer's calibration guide gives (temperature, max
volumetric speed, pressure advance, flow ratio, retraction), what each sets, and where the A1 mini's value comes from:
flow dynamics (pressure advance) is measured automatically on the A1 series (Bambu wiki, calibration_pa: eddy current
sensor at the purge wiper, firmware 01.04.00.00 and later); automatic flow *rate* calibration is X1 only (Bambu wiki,
calibration_flow_rate), so on an A1 mini flow ratio, temperature, max volumetric speed and retraction come from the
filament profile or a manual test.

corner.svg: illustrative, not measured. Toolhead speed into and out of a corner, and the plastic actually leaving the
nozzle, without and with pressure advance (Bambu wiki: without it, pressure lags, so the line is thin as the head
speeds up and blobs as it slows; flow dynamics pushes extra filament while accelerating and eases off while slowing).

flow.svg: volumetric flow each feature of Bambu Studio's 0.20mm Standard @BBL A1M process asks for, width x height x
speed (Bambu's formula), from the profiles at BambuStudio commit 9d78c04: outer wall 0.42 x 0.2 x 200 = 16.8;
top surface 0.42 x 0.2 x 200 = 16.8; internal solid infill 0.42 x 0.2 x 250 = 21.0; sparse infill 0.45 x 0.2 x 270
= 24.3; inner wall 0.45 x 0.2 x 300 = 27.0 mm3/s. Limits: Bambu PLA Basic 21 mm3/s; Generic PLA 12 (inherited from
fdm_filament_pla).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PLA, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

INK = "#1a202c"
BLUE = "#3182ce"


def order() -> str:
    w, h = 900, 430
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Five filament calibrations, in the order each depends on the last", "middle", 17, weight="bold"))
    steps = [
        ("1", "Temperature", "tower of blocks,", "one temperature each", "profile or test", MUTED),
        ("2", "Max volumetric", "how much plastic the", "hotend can melt (mm³/s)", "profile or test", MUTED),
        ("3", "Pressure advance", "the K value: extra push", "speeding up, less slowing", "A1 mini: automatic", GREEN),
        ("4", "Flow ratio", "scales every extrusion,", "about 0.95 to 1.05", "profile or test", MUTED),
        ("5", "Retraction", "pull-back before travel", "against stringing", "profile or test", MUTED),
    ]
    bw, gap, x0, y0 = 152, 20, 40, 100
    for i, (n, name, l1, l2, src, col) in enumerate(steps):
        x = x0 + i * (bw + gap)
        p.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="190" rx="10" fill="{shade("#e2e8f0", 0.25)}" stroke="{shade(MUTED, -0.1)}"/>')
        p.append(f'<circle cx="{x + 24}" cy="{y0 + 26}" r="14" fill="{AMBER}"/>')
        p.append(label(x + 24, y0 + 31, n, "middle", 14, INK, "bold"))
        p.append(label(x + bw / 2, y0 + 70, name, "middle", 14, INK, "bold"))
        p.append(label(x + bw / 2, y0 + 100, l1, "middle", 12, INK))
        p.append(label(x + bw / 2, y0 + 118, l2, "middle", 12, INK))
        p.append(f'<rect x="{x + 10}" y="{y0 + 145}" width="{bw - 20}" height="30" rx="15" fill="{shade(col, 0.55)}" stroke="{col}"/>')
        p.append(label(x + bw / 2, y0 + 165, src, "middle", 12, shade(col, -0.5), "bold"))
        if i < 4:
            p.append(f'<path d="M {x + bw + 3} {y0 + 95} l 13 0" stroke="{MUTED}" stroke-width="2.5" marker-end="url(#arrow)"/>')
    p.append(label(450, 330, "On an A1 mini with Bambu filament, the profile already holds Bambu's numbers for 1, 2, 4 and 5,", "middle", 13, INK))
    p.append(label(450, 352, "and flow dynamics calibration can measure 3 before a print. A spool from another maker is where the tests earn their time.", "middle", 13, INK))
    p.append(label(450, 392, "Order from OrcaSlicer's calibration guide; the A1 series measures pressure advance with a sensor in the toolhead.", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "Five filament calibrations in order. One, temperature: a tower of blocks, one "
               "temperature each. Two, maximum volumetric speed: how much plastic the hotend can melt, in cubic "
               "millimetres per second. Three, pressure advance: the K value, which pushes extra filament while "
               "speeding up and less while slowing; on the A1 mini this one is measured automatically. Four, flow ratio: "
               "scales every extrusion, about 0.95 to 1.05. Five, retraction: the pull-back before a travel move, "
               "against stringing. All but pressure advance come from the filament profile or a manual test.")


def corner() -> str:
    w, h = 900, 440
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Into and out of a corner: the nozzle's pressure lags the toolhead", "middle", 17, weight="bold"))
    x0, xw = 150, 680

    def plot(top, title, curve_fn, col, notes):
        base = top + 110
        p.append(label(x0, top - 4, title, "start", 13, INK, "bold"))
        p.append(f'<line x1="{x0}" y1="{base}" x2="{x0 + xw}" y2="{base}" stroke="{MUTED}" stroke-width="1.2"/>')
        # toolhead speed: cruise, decelerate into corner at middle, accelerate out
        def speed(t):
            if t < 0.3 or t > 0.7:
                return 1.0
            return abs(t - 0.5) / 0.2 * 0.85 + 0.15
        sp = " ".join(f"{x0 + t / 200 * xw:.1f},{base - speed(t / 200) * 90:.1f}" for t in range(201))
        p.append(f'<polyline points="{sp}" fill="none" stroke="{MUTED}" stroke-width="2.5" stroke-dasharray="7 5"/>')
        cp = " ".join(f"{x0 + t / 200 * xw:.1f},{base - curve_fn(t / 200, speed) * 90:.1f}" for t in range(201))
        p.append(f'<polyline points="{cp}" fill="none" stroke="{col}" stroke-width="3.2"/>')
        for x, y, s, c in notes:
            p.append(label(x, y, s, "middle", 12, c, "bold"))

    def lagged(t, speed):  # first-order lag of the speed profile
        acc, out = 1.0, []
        for i in range(int(t * 400) + 1):
            acc += (speed(i / 400) - acc) * 0.03
        return acc

    def advanced(t, speed):
        return speed(t)

    plot(90, "Without pressure advance", lagged, RED,
         [(x0 + 0.40 * xw, 100, "still pushing as it slows: a blob", shade(RED, -0.4)),
          (x0 + 0.84 * xw, 150, "slow to recover: a thin line", shade(RED, -0.4))])
    plot(250, "With pressure advance", advanced, PLA,
         [(x0 + 0.80 * xw, 300, "flow follows speed: a clean corner", shade(PLA, -0.4))])
    p.append(f'<line x1="{x0 + 0.5 * xw}" y1="70" x2="{x0 + 0.5 * xw}" y2="370" stroke="{AMBER}" stroke-width="1.5" stroke-dasharray="3 4"/>')
    p.append(label(x0 + 0.5 * xw, 392, "corner", "middle", 12, shade(AMBER, -0.4), "bold"))
    p.append(f'<line x1="{x0}" y1="408" x2="{x0 + 40}" y2="408" stroke="{MUTED}" stroke-width="2.5" stroke-dasharray="7 5"/>')
    p.append(label(x0 + 48, 412, "toolhead speed", "start", 12, MUTED))
    p.append(f'<line x1="{x0 + 220}" y1="408" x2="{x0 + 260}" y2="408" stroke="{INK}" stroke-width="3"/>')
    p.append(label(x0 + 268, 412, "plastic leaving the nozzle (illustrative)", "start", 12, MUTED))
    return svg(w, h, "\n".join(p), "Two illustrative graphs of a toolhead slowing into a corner and speeding up out "
               "of it. Without pressure advance, the plastic leaving the nozzle lags the toolhead's speed: it keeps "
               "flowing as the head slows, leaving a blob at the corner, and is slow to recover afterwards, leaving a "
               "thin line. With pressure advance, the extruder pushes ahead of the change, so the flow follows the "
               "speed and the corner is clean.")


def flow() -> str:
    w, h = 900, 420
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "What the A1 mini's Standard process asks of the hotend", "middle", 17, weight="bold"))
    rows = [("Outer wall", "0.42 × 0.2 × 200", 16.8), ("Top surface", "0.42 × 0.2 × 200", 16.8),
            ("Internal solid infill", "0.42 × 0.2 × 250", 21.0), ("Sparse infill", "0.45 × 0.2 × 270", 24.3),
            ("Inner wall", "0.45 × 0.2 × 300", 27.0)]
    x0, xw, y0, rh = 300, 520, 90, 46
    X = lambda v: x0 + v / 30 * xw
    for i, (name, calc, v) in enumerate(rows):
        y = y0 + i * rh
        p.append(label(x0 - 14, y + 18, name, "end", 13, INK, "bold"))
        p.append(label(x0 - 14, y + 34, calc + " mm/s", "end", 11, MUTED))
        col = PLA if v <= 12 else (AMBER if v <= 21 else RED)
        p.append(f'<rect x="{x0}" y="{y + 6}" width="{X(v) - x0:.1f}" height="26" rx="4" fill="{shade(col, 0.35)}" stroke="{col}"/>')
        p.append(label(X(v) + 8, y + 24, f"{v:g}", "start", 12, INK, "bold"))
    yb = y0 + len(rows) * rh + 6
    for v, name, col in ((12, "Generic PLA limit, 12", BLUE), (21, "Bambu PLA Basic limit, 21", GREEN)):
        p.append(f'<line x1="{X(v):.1f}" y1="{y0 - 6}" x2="{X(v):.1f}" y2="{yb}" stroke="{col}" stroke-width="2.4" stroke-dasharray="6 4"/>')
        p.append(label(X(v), y0 - 14, name, "middle", 12, shade(col, -0.4), "bold"))
    for v in range(0, 31, 5):
        p.append(label(X(v), yb + 18, str(v), "middle", 11, MUTED))
    p.append(label(X(15), yb + 38, "volumetric flow, mm³/s = line width × layer height × speed", "middle", 12, MUTED, "bold"))
    p.append(label(450, 398, "Anything past a dashed line, the slicer slows down until it fits.", "middle", 12, INK))
    return svg(w, h, "\n".join(p), "A bar chart of the volumetric flow each feature of Bambu Studio's 0.20 millimetre "
               "Standard process for the A1 mini asks for, line width times layer height times speed: outer wall and "
               "top surface 16.8 cubic millimetres per second, internal solid infill 21.0, sparse infill 24.3, and "
               "inner wall 27.0. Dashed lines mark the profile limits: 12 for Generic PLA and 21 for Bambu PLA Basic. "
               "Anything past the limit, the slicer slows down until it fits.")


if __name__ == "__main__":
    render("calibration", {"order.svg": order, "corner.svg": corner, "flow.svg": flow})
