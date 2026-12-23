"""Figures for printing/resin_safety_and_supports.md.

    python3 illustrations/printing/resin_safety_and_supports.py

supports.svg: a part hanging upside down from the Bean's platform, after Kudo3D's Bean Printing Guide v1.1: lifted
at least 5 mm (the manual: 5 to 10 mm) on supports over a 0.25-0.3 mm base; supports on the local minima ("upside-
down hills or tips"), one standing on the model itself (the guide's example is a chin); tips small enough not to
scar, strong enough to hold; longer supports thicker. The part is tilted, which the guide recommends to cut the
largest layer area and break symmetry.

islands.svg: the guide's check after slicing: "Missing supports can be identified by white dots that are not
connected to a prior slice." Three consecutive slices, the third with a dot that has nothing under it.

label.svg: the hazard statements on Photocentric's 3D printer (LCD) resin SDS (rev. 1, 2019), H315, H317, H319,
H412, with the precautions the same sheet gives: protective gloves, safety glasses and an eye bath, wash with
plenty of soap and water, and no discharge into drains. The exclamation-mark pictogram is the one CCOHS says WHMIS
2015 uses for skin sensitizers.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PLA, arrow, label, render  # noqa: E402
from style3d import AMBER, MUTED, RED, SLATE_DARK, common_defs, panel, shade, svg  # noqa: E402

RESIN = "#7f5ab6"
CURED = "#5a3d8a"
INK = "#1a202c"
WIRE = "#4a5568"
METAL = "#a0aec0"


def supports() -> str:
    w, h = 900, 440
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "In the slicer: the part lifted onto supports", "middle", 17, weight="bold"))
    floor = 380
    p.append(f'<rect x="120" y="{floor}" width="460" height="22" rx="4" fill="{METAL}" stroke="{WIRE}" stroke-width="2"/>')
    p.append(label(350, floor + 16, "build platform (the printer hangs it upside down)", "middle", 11, INK, "bold"))
    p.append(f'<rect x="170" y="{floor - 7}" width="360" height="7" fill="{CURED}"/>')
    # the part: a tilted egg with a chin, as a sampled outline so the supports can meet its underside
    cx, cy, rx, ry, a = 350, 190, 100, 82, math.radians(-16)
    outline = []
    for k in range(360):
        t = math.radians(k)
        x, y = rx * math.cos(t), ry * math.sin(t)
        if 60 <= k <= 120:  # the chin: push the bottom out into a point
            y += 34 * math.sin(math.radians((k - 60) * 3))
        outline.append((cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)))
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in outline)
    p.append(f'<polygon points="{pts}" fill="{shade(CURED, 0.25)}" stroke="{CURED}" stroke-width="2.5"/>')

    def underside(x):
        ys = [y for (px, y) in outline if abs(px - x) < 2.5]
        return max(ys) if ys else None
    chin = max(outline, key=lambda q: q[1])
    for x in (262, 300, round(chin[0]), 408, 440):
        yb = underside(x)
        if yb is None:
            continue
        thick = 3 + (floor - 7 - yb) / 45
        p.append(f'<line x1="{x}" y1="{floor - 7}" x2="{x}" y2="{yb + 9:.1f}" stroke="{shade(CURED, 0.1)}" stroke-width="{thick:.1f}"/>')
        p.append(f'<polygon points="{x - thick / 2:.1f},{yb + 10:.1f} {x + thick / 2:.1f},{yb + 10:.1f} {x},{yb:.1f}" fill="{CURED}"/>')
    # the chin's tip: the lowest point
    p.append(f'<circle cx="{chin[0]:.1f}" cy="{chin[1]:.1f}" r="13" fill="none" stroke="{RED}" stroke-width="2.5"/>')
    p.append(f'<line x1="100" y1="{floor - 7}" x2="100" y2="{chin[1]:.0f}" stroke="{AMBER}" stroke-width="2"/>')
    p.append(label(92, (floor + chin[1]) / 2, "5–10 mm", "end", 12, shade(AMBER, -0.45), "bold"))
    p.append(label(600, 120, "tilted: smaller layers,", "start", 12, INK, "bold"))
    p.append(label(600, 136, "symmetry broken", "start", 12, MUTED))
    p.append(label(600, 196, "every low point (the chin, circled)", "start", 12, INK, "bold"))
    p.append(label(600, 212, "gets a support, or it prints in air", "start", 12, MUTED))
    p.append(label(600, 268, "longer supports thicker; tips small", "start", 12, INK, "bold"))
    p.append(label(600, 284, "enough not to scar, strong enough to hold", "start", 12, MUTED))
    p.append(label(600, 356, "base 0.25–0.3 mm: thin, so its", "start", 12, INK, "bold"))
    p.append(label(600, 372, "shrinkage can't peel the part off", "start", 12, MUTED))
    p.append(label(450, 424, "After Kudo3D's Bean Printing Guide. Hide the tips on faces nobody sees.", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "A part shaped like a tilted head, as a slicer shows it: lifted 5 to 10 "
               "millimetres above the build platform on a row of supports that stand on a thin base 0.25 to 0.3 "
               "millimetres thick. The supports meet the part's underside with small pointed tips, thicker where "
               "they're longer. The chin, the lowest point, is circled: every low point needs a support. Tilting the "
               "part shrinks its largest layers and breaks its symmetry. The printer hangs all of this upside down.")


def islands() -> str:
    w, h = 900, 340
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "Checking the slices: a white dot with nothing under it", "middle", 17, weight="bold"))
    for i, (name, dot) in enumerate((("layer 120", False), ("layer 121", False), ("layer 122", True))):
        x = 90 + i * 260
        p.append(f'<rect x="{x}" y="80" width="200" height="200" rx="6" fill="#111111" data-shade="1"/>')
        p.append(f'<ellipse cx="{x + 80}" cy="180" rx="50" ry="62" fill="#ffffff" data-shade="1"/>')
        if dot:
            p.append(f'<circle cx="{x + 160}" cy="120" r="9" fill="#ffffff" data-shade="1"/>')
            p.append(f'<circle cx="{x + 160}" cy="120" r="20" fill="none" stroke="{RED}" stroke-width="3"/>')
            p.append(label(x + 100, 306, "new white, nothing below: an island", "middle", 12, RED, "bold"))
        else:
            p.append(f'<circle cx="{x + 160}" cy="120" r="20" fill="none" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="4 4"/>')
            p.append(label(x + 100, 306, "nothing here", "middle", 12, MUTED, "bold"))
        p.append(label(x + 100, 72, name, "middle", 13, INK, "bold"))
    p.append(arrow(296, 180, 344, 180, MUTED, 2))
    p.append(arrow(556, 180, 604, 180, MUTED, 2))
    return svg(w, h, "\n".join(p), "Three consecutive slice images, white where the layer cures on black. Layers 120 "
               "and 121 show only the part's main section. Layer 122 adds a small white dot to one side, with nothing "
               "under it in the layers before: an island, which would cure attached to nothing and needs a support.")


def sds_label() -> str:
    w, h = 900, 420
    p = [common_defs(), panel(10, 10, w - 20, h - 20)]
    p.append(label(450, 44, "What one resin's safety data sheet says, and what it asks", "middle", 17, weight="bold"))
    # pictogram: red diamond with !
    cx, cy, s = 120, 210, 62
    p.append(f'<polygon points="{cx},{cy - s} {cx + s},{cy} {cx},{cy + s} {cx - s},{cy}" fill="#ffffff" stroke="{RED}" stroke-width="7"/>')
    p.append(f'<text x="{cx}" y="{cy + 24}" text-anchor="middle" font-size="68" font-weight="bold" fill="{INK}">!</text>')
    p.append(label(cx, cy + 92, "the pictogram for", "middle", 12, MUTED))
    p.append(label(cx, cy + 108, "a skin sensitizer", "middle", 12, MUTED))
    rows = [("H315", "Causes skin irritation", "gloves; wash with plenty of soap and water"),
            ("H317", "May cause an allergic skin reaction", "gloves, every time: the allergy builds"),
            ("H319", "Causes serious eye irritation", "safety glasses; rinse 15 minutes, see a doctor"),
            ("H412", "Harmful to aquatic life", "never down a drain; collect for disposal")]
    for i, (code, says, does) in enumerate(rows):
        y = 100 + i * 70
        col = RED if code == "H317" else shade(RESIN, -0.1)
        p.append(f'<rect x="230" y="{y - 24}" width="74" height="40" rx="6" fill="{shade(col, 0.6)}" stroke="{col}" stroke-width="2"/>')
        p.append(label(267, y + 2, code, "middle", 15, INK, "bold"))
        p.append(label(320, y - 4, says, "start", 14, INK, "bold"))
        p.append(label(320, y + 14, does, "start", 13, shade(PLA, -0.4), "bold"))
    p.append(label(450, 400, "From Photocentric's 3D printer (LCD) resin SDS. Other resins differ: read the sheet for yours.", "middle", 12, MUTED))
    return svg(w, h, "\n".join(p), "An exclamation-mark hazard pictogram, the one used for skin sensitizers, beside four "
               "hazard statements from one LCD resin's safety data sheet, each with the precaution the sheet gives. "
               "H315, causes skin irritation: gloves, and wash with plenty of soap and water. H317, may cause an "
               "allergic skin reaction: gloves every time. H319, causes serious eye irritation: safety glasses, and "
               "rinse for 15 minutes and see a doctor. H412, harmful to aquatic life: never down a drain.")


if __name__ == "__main__":
    render("resin_safety_and_supports", {"supports.svg": supports, "islands.svg": islands, "label.svg": sds_label})
