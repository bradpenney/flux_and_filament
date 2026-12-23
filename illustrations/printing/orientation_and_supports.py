"""Figures for printing/orientation_and_supports.md.

    python3 illustrations/printing/orientation_and_supports.py

A shelf bracket (an L, both legs 40 mm) printed three ways. Layer lines are drawn horizontal: the layer
plane. Supports per Bambu Studio's 30-degree slope threshold (Bambu wiki, Support). Support anatomy (base,
interface, top Z distance about 0.2 mm when the support is the body filament) from the same page.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PLA, arrow, label, render  # noqa: E402
from style3d import AMBER, GREEN, MUTED, RED, common_defs, panel, shade, svg  # noqa: E402

PLATE = "#5a6470"
SUPPORT = "#c9ced6"


def layers(x, y, w, h, step=7):
    """A printed block with horizontal layer lines."""
    p = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{PLA}" stroke="{shade(PLA, -0.45)}" stroke-width="1.5"/>']
    yy = y + h - step
    while yy > y + 1:
        p.append(f'<line x1="{x}" y1="{yy}" x2="{x + w}" y2="{yy}" stroke="{shade(PLA, -0.3)}" stroke-width="1"/>')
        yy -= step
    return "\n".join(p)


def bracket() -> str:
    w, h = 900, 470
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "One shelf bracket, three ways onto the plate", "middle", 17, weight="bold"))
    base = 330
    T, L = 16, 120  # leg thickness and length, px (40 mm legs)
    cols = (150, 450, 750)
    for cx in cols:
        p.append(f'<rect x="{cx - 130}" y="{base}" width="260" height="10" fill="{PLATE}"/>')
    # A: standing as it hangs: vertical leg up from the plate, shelf leg sticking out at the top
    cx = cols[0]
    x0 = cx - 70
    p.append(layers(x0, base - L, T, L))
    p.append(f'<rect x="{x0 + T}" y="{base - L + T}" width="{L - T}" height="{L - T}" fill="{SUPPORT}" stroke="{shade(SUPPORT, -0.3)}"/>')
    p.append(layers(x0 + T, base - L, L - T, T))
    p.append(arrow(x0 + L - 10, base - L - 34, x0 + L - 10, base - L - 6, RED))
    p.append(label(cx, 84, "A: as it hangs", "middle", 15, weight="bold"))
    p.append(label(cx, 366, "support under the shelf", "middle", 13, RED, "bold"))
    p.append(label(cx, 384, "load pulls the corner across layers", "middle", 13, RED, "bold"))
    # B: on its side: the L lies flat, profile in the layer plane, so seen from the front it is a low slab
    cx = cols[1]
    p.append(layers(cx - 90, base - 40, 180, 40, 6))
    p.append(label(cx, base - 50, "from the front", "middle", 12, MUTED))
    # seen from above: the L's outline, which every layer contains
    ox, oy = cx - 60, 110
    p.append(f'<path d="M {ox},{oy} h 16 v 104 h 104 v 16 h -120 z" fill="{PLA}" stroke="{shade(PLA, -0.45)}" stroke-width="1.5"/>')
    p.append(label(cx + 70, oy + 40, "from above:", "start", 12, MUTED))
    p.append(label(cx + 70, oy + 56, "the L is in", "start", 12, MUTED))
    p.append(label(cx + 70, oy + 72, "every layer", "start", 12, MUTED))
    p.append(arrow(ox + 110, oy + 156, ox + 110, oy + 126, GREEN))
    p.append(label(cx, 84, "B: lying on its side", "middle", 15, weight="bold"))
    p.append(label(cx, 366, "no support", "middle", 13, shade(GREEN, -0.3), "bold"))
    p.append(label(cx, 384, "load runs along the layers", "middle", 13, shade(GREEN, -0.3), "bold"))
    # C: upside down: shelf leg on the plate, wall leg standing up
    cx = cols[2]
    x0 = cx - 60
    p.append(layers(x0, base - T, L, T))
    p.append(layers(x0, base - L, T, L - T))
    p.append(arrow(x0 + L - 10, base - T + 2, x0 + L - 10, base - T - 34, RED))
    p.append(label(cx, 84, "C: shelf leg on the plate", "middle", 15, weight="bold"))
    p.append(label(cx, 366, "no support, biggest contact", "middle", 13, shade(GREEN, -0.3), "bold"))
    p.append(label(cx, 384, "but the corner bends across layers", "middle", 13, RED, "bold"))
    p.append(label(450, 430, "Lines are layers. Arrows show the shelf's load on the bracket, in the part's own direction.", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "A shelf bracket, an L with two 40 mm legs, printed three ways. A: standing as it hangs, "
               "with the shelf leg sticking out at the top: the shelf leg needs support under it, and the load pulls the "
               "corner apart across the layers. B: lying on its side, the L's outline flat in every layer: no support, and "
               "the load runs along the layers. C: upside down, with the shelf leg on the plate: no support and the most "
               "contact with the plate, but the load still bends the corner across the layers.")


def anatomy() -> str:
    w, h = 900, 400
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "What a support is made of, and the gap that lets it come off", "middle", 17, weight="bold"))
    base = 330
    p.append(f'<rect x="80" y="{base}" width="740" height="10" fill="{PLATE}"/>')
    # the part: an overhang shelf from a wall
    p.append(layers(120, base - 240, 40, 240))
    p.append(layers(160, base - 240, 420, 40))
    # support base (sparse) and interface (dense), with a gap
    gap = 10
    sb_top = base - 200 + gap + 18
    for x in range(200, 560, 22):
        p.append(f'<line x1="{x}" y1="{base}" x2="{x}" y2="{sb_top}" stroke="{shade(SUPPORT, -0.25)}" stroke-width="5"/>')
    p.append(f'<rect x="190" y="{base - 200 + gap}" width="380" height="18" fill="{SUPPORT}" stroke="{shade(SUPPORT, -0.35)}"/>')
    p.append(f'<line x1="600" y1="{base - 200}" x2="600" y2="{base - 200 + gap}" stroke="{AMBER}" stroke-width="3"/>')
    p.append(label(610, base - 216, "top Z distance: the gap", "start", 13, shade(AMBER, -0.45), "bold"))
    p.append(label(610, base - 198, "about 0.2 mm with the same filament,", "start", 13, MUTED))
    p.append(label(610, base - 180, "0 with a support filament", "start", 13, MUTED))
    p.append(label(610, base - 150, "interface: dense layers", "start", 13, weight="bold"))
    p.append(label(610, base - 132, "that touch the part", "start", 13, MUTED))
    p.append(label(610, base - 80, "base: sparse, holds it up", "start", 13, weight="bold"))
    p.append(arrow(606, base - 155, 574, base - 182))
    p.append(arrow(606, base - 85, 566, base - 85))
    p.append(label(450, 372, "A bigger gap comes off easier but leaves the supported face rougher; a smaller one, the reverse.", "middle", 13, MUTED))
    return svg(w, h, "\n".join(p), "A support under an overhanging shelf. The base is sparse and holds it up from the plate. "
               "On top, the interface is a few dense layers that face the part. Between the interface and the part is a "
               "gap, the top Z distance: about 0.2 mm when the support is printed in the same filament, 0 with a dedicated "
               "support filament. A bigger gap comes off more easily but leaves the supported face rougher.")


if __name__ == "__main__":
    render("orientation_and_supports", {"bracket.svg": bracket, "anatomy.svg": anatomy})
