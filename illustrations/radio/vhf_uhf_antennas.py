"""Figures for radio/vhf_uhf_antennas.md.

    python3 illustrations/radio/vhf_uhf_antennas.py

groundplane.svg: ARRL's simple ground plane (Technical Information Service sheet "Ground-plane Antennas for 144, 222
and 440 MHz", Fig 25): an SO-239 connector, a vertical soldered to the centre pin, four radials bolted to the
connector's mounting holes and bent down 45 degrees. 146 MHz: vertical 19-5/16 in (49.1 cm), radials 18-11/16 in
(47.5 cm). Two radials are drawn; the other two point toward and away from the viewer.

tape_yagi.svg: Joe Leggio WB2HOL's tape-measure beam (archived page, tape_bm.htm): steel tape elements on half-inch
PVC. Reflector 41-3/8 in (105.1 cm); driven element two halves of 17-3/4 in (45.1 cm each), fed with RG-58 and a
5 in hairpin across the feed points; director 35-1/8 in (89.2 cm). Boom pipe: 7 in reflector to driven, 11-1/2 in
driven to director (pipe lengths; the fittings add to the spacing). 1:1 SWR at 146.565 MHz with the driven halves
about 1 in apart. Element lengths drawn to scale; boom drawn to scale on the pipe lengths alone.

trim.svg: illustrative SWR sweeps across 140-150 MHz. Before: the minimum at 142 MHz, below the 144-148 MHz band, so
the antenna is long. After trimming the vertical in proportion (length x 142/146), the minimum sits at 146 MHz.
Curve shapes are illustrative, not measured.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import RADIO, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

INK = "#1a202c"
WIRE = "#4a5568"
BRASS = "#d69e2e"


def L(x1, y1, x2, y2, col=WIRE, w=2.5, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"{d}/>'


def dim(x1, y1, x2, y2, text, off=18, size=13):
    """A dimension line offset from (x1,y1)-(x2,y2), with end ticks and a label at its middle."""
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy)
    ox, oy = -dy / n * off, dx / n * off
    a, b = (x1 + ox, y1 + oy), (x2 + ox, y2 + oy)
    tx, ty = -dy / n * 6, dx / n * 6
    out = L(*a, *b, MUTED, 1.4)
    for p in (a, b):
        out += L(p[0] - tx, p[1] - ty, p[0] + tx, p[1] + ty, MUTED, 1.4)
    mx, my = (a[0] + b[0]) / 2 + ox * 0.9, (a[1] + b[1]) / 2 + oy * 0.9
    return out + label(mx, my + 5, text, "middle", size, INK, "bold")


def groundplane() -> str:
    w, h = 900, 470
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "A quarter-wave ground plane for 146 MHz (ARRL)", "middle", 17, weight="bold"))
    cx, top_y, base_y = 330, 80, 250
    k = 165 / 49.05  # px per cm, vertical drawn to scale
    # connector
    p.append(f'<rect x="{cx - 26}" y="{base_y}" width="52" height="14" rx="3" fill="{shade(MUTED, 0.3)}" stroke="{WIRE}"/>')
    p.append(f'<rect x="{cx - 14}" y="{base_y + 14}" width="28" height="34" rx="4" fill="{shade(MUTED, 0.45)}" stroke="{WIRE}"/>')
    p.append(L(cx, base_y + 48, cx, base_y + 70, MUTED, 3))
    p.append(label(cx, base_y + 88, "SO-239 connector,", "middle", 12, MUTED))
    p.append(label(cx, base_y + 104, "coax plugs in below", "middle", 12, MUTED))
    # vertical
    p.append(L(cx, base_y, cx, base_y - 49.05 * k, BRASS, 5))
    p.append(dim(cx, base_y - 49.05 * k, cx, base_y, "49.1 cm (19 5/16 in)", off=-26))
    # radials: horizontal stub then 45 degrees down, total 47.5 cm
    r = 47.47 * k
    for s in (-1, 1):
        x0 = cx + s * 22
        x1, y1 = x0 + s * r / math.sqrt(2), base_y + 6 + r / math.sqrt(2)
        p.append(L(cx + s * 22, base_y + 6, x1, y1, BRASS, 5))
        p.append(f'<circle cx="{cx + s * 22}" cy="{base_y + 6}" r="5" fill="{shade(MUTED, 0.2)}" stroke="{WIRE}"/>')
    p.append(dim(cx + 22, base_y + 6, cx + 22 + r / math.sqrt(2), base_y + 6 + r / math.sqrt(2), "47.5 cm (18 11/16 in)", off=-30))
    # 45 degree mark
    ax = cx - 22
    p.append(L(ax, base_y + 6, ax - 70, base_y + 6, MUTED, 1.2, "4 4"))
    p.append(f'<path d="M {ax - 52} {base_y + 6} A 52 52 0 0 0 {ax - 52 / math.sqrt(2):.1f} {base_y + 6 + 52 / math.sqrt(2):.1f}" fill="none" stroke="{MUTED}" stroke-width="1.4"/>')
    p.append(label(ax - 76, base_y + 34, "45°", "end", 13, INK, "bold"))
    notes = ["Vertical: soldered to the centre pin", "Four radials: looped, bolted to the", "connector's mounting holes, soldered,", "then bent down 45°",
             "Material: 3/32 in brass welding rod,", "or #10 or #12 copper wire", "Outdoors: seal the centre pin"]
    for i, n in enumerate(notes):
        p.append(label(610, 110 + i * 24, n, "start", 13, INK))
    p.append(label(450, 448, "Two of the four radials drawn; the other two point toward and away from you.", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "A quarter-wave ground-plane antenna for 146 megahertz, from ARRL's design. An SO-239 "
               "coaxial connector at the base; a vertical element 49.1 centimetres, 19 and 5 sixteenths inches, long, "
               "soldered to its centre pin; and four radials 47.5 centimetres, 18 and 11 sixteenths inches, long, "
               "bolted and soldered to the connector's mounting holes and bent down at 45 degrees. The material is "
               "3/32 inch brass welding rod, or number 10 or 12 copper wire.")


def tape_yagi() -> str:
    w, h = 900, 470
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "WB2HOL's tape-measure Yagi for 2 m, from above", "middle", 17, weight="bold"))
    k = 3.0  # px per cm
    mid = 245
    xs = {"ref": 170, "drv": 170 + 17.78 * k * 3, "dir": 0}
    xs["dir"] = xs["drv"] + 29.21 * k * 3   # boom stretched x3 for legibility
    p.append(f'<rect x="{xs["ref"] - 14}" y="{mid - 7}" width="{xs["dir"] - xs["ref"] + 28:.0f}" height="14" rx="5" fill="{shade("#e2e8f0", 0.1)}" stroke="{WIRE}"/>')
    def element(x, length_cm, col, name, detail):
        half = length_cm * k / 2
        p.append(f'<rect x="{x - 6}" y="{mid - half:.1f}" width="12" height="{2 * half:.1f}" rx="3" fill="{shade(col, 0.35)}" stroke="{WIRE}"/>')
        p.append(f'<rect x="{x - 12}" y="{mid - 12}" width="24" height="24" rx="4" fill="{shade("#e2e8f0", 0.2)}" stroke="{WIRE}"/>')
        p.append(label(x, mid - half - 30, name, "middle", 14, INK, "bold"))
        p.append(label(x, mid - half - 12, detail, "middle", 12, INK))
    element(xs["ref"], 105.09, AMBER, "Reflector", "105.1 cm (41 3/8 in)")
    element(xs["dir"], 89.22, GREEN, "Director", "89.2 cm (35 1/8 in)")
    # driven: two halves with a gap and a hairpin
    x = xs["drv"]
    half = 45.09 * k
    gap = 2.54 * k / 2
    for s in (-1, 1):
        y0 = mid + s * gap
        y1 = mid + s * (gap + half)
        p.append(f'<rect x="{x - 6}" y="{min(y0, y1):.1f}" width="12" height="{abs(y1 - y0):.1f}" rx="3" fill="{shade(RADIO, 0.35)}" stroke="{WIRE}"/>')
    p.append(label(x, mid - gap - half - 30, "Driven element", "middle", 14, INK, "bold"))
    p.append(label(x, mid - gap - half - 12, "two halves, 45.1 cm (17 3/4 in) each", "middle", 12, INK))
    p.append(f'<path d="M {x + 6} {mid - 5} L {x + 40} {mid - 5} L {x + 40} {mid + 5} L {x + 6} {mid + 5}" fill="none" stroke="{RED}" stroke-width="2.5"/>')
    p.append(L(x + 40, mid - 5, x + 70, mid - 40, MUTED, 1.2))
    p.append(label(x + 74, mid - 58, "hairpin: 12.7 cm (5 in) of wire", "start", 12, shade(RED, -0.4), "bold"))
    p.append(label(x + 74, mid - 42, "across the feed points", "start", 12, shade(RED, -0.4)))
    p.append(L(x - 6, mid + 4, x - 60, mid + 60, MUTED, 3))
    p.append(label(x - 64, mid + 78, "RG-58 coax", "end", 12, MUTED, "bold"))
    p.append(label(x - 64, mid + 94, "to the radio", "end", 12, MUTED, "bold"))
    # boom dims
    yb = mid + 166
    p.append(dim(xs["ref"], yb, xs["drv"], yb, "", off=0))
    p.append(dim(xs["drv"], yb, xs["dir"], yb, "", off=0))
    p.append(label((xs["ref"] + xs["drv"]) / 2, yb + 20, "7 in pipe", "middle", 12, INK, "bold"))
    p.append(label((xs["drv"] + xs["dir"]) / 2, yb + 20, "11 1/2 in pipe", "middle", 12, INK, "bold"))
    p.append(label(xs["dir"] + 30, mid + 4, "beam points this way →", "start", 13, shade(GREEN, -0.4), "bold"))
    p.append(label(450, 452, "Elements to scale; boom spacing stretched for clarity. Half-inch PVC crosses and tees hold the elements.", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "WB2HOL's three-element tape-measure Yagi for 2 metres, seen from above. A PVC boom "
               "carries a reflector of 105.1 centimetres, 41 and 3 eighths inches; a driven element of two 45.1 "
               "centimetre, 17 and 3 quarter inch, halves with a 12.7 centimetre, 5 inch, hairpin of wire across their "
               "feed points and RG-58 coax to the radio; and a director of 89.2 centimetres, 35 and 1 eighth inches. "
               "The boom pipe is 7 inches from reflector to driven element and 11 and a half inches from driven "
               "element to director. The beam points toward the director.")


def trim() -> str:
    w, h = 900, 430
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Reading an SWR sweep: where the dip sits says which way to trim", "middle", 17, weight="bold"))
    x0, y0, xw, yh = 110, 330, 640, 240
    X = lambda f: x0 + (f - 140) / 10 * xw
    Y = lambda s: y0 - (s - 1) / 3 * yh
    p.append(f'<rect x="{X(144):.0f}" y="{Y(4):.0f}" width="{X(148) - X(144):.0f}" height="{yh}" fill="{shade(GREEN, 0.75)}"/>')
    p.append(label((X(144) + X(148)) / 2, Y(4) - 8, "the 2 m band, 144–148 MHz", "middle", 12, shade(GREEN, -0.45), "bold"))
    for s in (1, 1.5, 2, 3, 4):
        p.append(L(x0, Y(s), x0 + xw, Y(s), shade(MUTED, 0.6), 1))
        p.append(label(x0 - 10, Y(s) + 4, f"{s:g}:1", "end", 11, MUTED))
    for f in range(140, 151, 2):
        p.append(label(X(f), y0 + 20, f"{f}", "middle", 11, MUTED))
    p.append(label(x0 + xw / 2, y0 + 42, "frequency, MHz", "middle", 12, MUTED, "bold"))

    def curve(f0, col, dash=""):
        pts = []
        for i in range(201):
            f = 140 + i * 0.05
            s = 1.08 + 0.13 * (f - f0) ** 2
            if s <= 4:
                pts.append((X(f), Y(s)))
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="3"{d}/>'
    p.append(curve(142, RED, "8 5"))
    p.append(curve(146, RADIO))
    p.append(label(X(142), Y(1.6) - 4, "before: dip at 142 MHz, too long", "middle", 12, shade(RED, -0.4), "bold"))
    p.append(label(X(146) + 4, Y(1.08) - 14, "after trimming: dip at 146 MHz", "start", 12, shade(RADIO, -0.4), "bold"))
    p.append(label(450, 408, "Illustrative curves. Length scales inversely with frequency: new length = old length × 142 ÷ 146.", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "Two illustrative SWR sweeps from 140 to 150 megahertz, with the 2 metre band, 144 "
               "to 148 megahertz, shaded. Before trimming, the SWR dips lowest at 142 megahertz, below the band, "
               "which means the antenna is too long. After trimming its length by the ratio 142 to 146, the dip sits at "
               "146 megahertz, in the middle of the band.")


if __name__ == "__main__":
    render("vhf_uhf_antennas", {"groundplane.svg": groundplane, "tape_yagi.svg": tape_yagi, "trim.svg": trim})
