"""Flashcards for how_fdm_printing_works.md (How FDM Printing Works).

Concept cards follow the article's three ideas (the line, the layer, the bond), then
the parts of the machine, extrusion, the first layer, overhangs and bridges,
orientation, and safety. Problem cards are generated: the line a length of filament
becomes, what that filament weighs, layer counts, and whether an overhang needs support.
The geometry is the article's: a 0.42 × 0.2 mm line with rounded ends, 1.75 mm filament.
"""

import math
from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, sig, variants

ARTICLE = Article(
    slug="how_fdm_printing_works",
    title="How FDM Printing Works",
    topic="Printing Basics",
    summary=(
        "The line, the layer and the bond: how an extruder and hotend lay plastic, why one millimetre of "
        "filament becomes 32 of line, why parts are weakest between layers, overhangs, and orienting for the load."
    ),
    status="published",
)

FILAMENT_AREA = math.pi * 1.75**2 / 4          # mm², about 2.405
LINE_AREA = (0.42 - 0.2) * 0.2 + math.pi * 0.1**2   # mm², about 0.0754: a rectangle with rounded ends
RATIO = FILAMENT_AREA / LINE_AREA              # about 31.9 mm of line per mm of filament
PLA_DENSITY = 1.24                              # g/cm³, Bambu's datasheet


def concept_cards():
    yield Card(
        "fdm-fff",
        "What are FDM and FFF?",
        "Two names for the same process: <b>fused deposition modelling</b> (Stratasys's trademark, from 1988) and "
        "<b>fused filament fabrication</b>, coined by the open-source RepRap project so anyone could use a name.",
    )
    yield Card(
        "three-ideas",
        "What three ideas describe how an FDM print is built?",
        "<b>The line</b> (melted plastic laid down like icing), <b>the layer</b> (lines side by side, stacked), and "
        "<b>the bond</b> (each layer sticks only where hot plastic meets plastic that has cooled).",
    )
    yield Card(
        "extruder",
        "What does the extruder do besides feed filament?",
        "It <b>meters the plastic</b>: toothed gears push a precise length, so the printer controls how much comes out "
        "by how far the gears turn. On the A1 mini it's <b>direct-drive</b>, right above the hotend.",
    )
    yield Card(
        "hotend-nozzle",
        "What are the hotend and the nozzle?",
        "The <b>hotend</b> is a metal block with a heater and a temperature sensor that melts the filament (PLA: 190 to "
        "230 °C). The melt's only way out is the <b>nozzle</b>, usually 0.4 mm across.",
    )
    yield Card(
        "line-shape",
        "Why is the line wider than the nozzle?",
        "The nozzle sits a fraction of a millimetre above the surface and <b>presses the melt flat</b>, so a 0.4 mm "
        "nozzle lays a line about <b>0.42 mm wide and 0.2 mm tall</b>.",
    )
    yield Card(
        "extrusion-ratio",
        "Why does 1 mm of filament become about 32 mm of line?",
        "Plastic in equals plastic out: the 1.75 mm filament's 2.41 mm² ÷ the line's 0.075 mm² ≈ <b>32</b>. Too little "
        "pushed is <b>under-extrusion</b> (thin, gappy); too much is <b>over-extrusion</b> (blobs).",
    )
    yield Card(
        "walls-infill",
        "What are walls and infill?",
        "<b>Walls</b> (perimeters) are the loops tracing each layer's outline, the surfaces you see and touch. "
        "<b>Infill</b> fills the inside: solid for the top and bottom layers, sparse (often about 15%) between.",
    )
    yield Card(
        "layer-height",
        "What does a thinner layer height buy, and what does it cost?",
        "<b>Smoother</b> curves and slopes, since each step is smaller. But every halving of the layer height "
        "<b>doubles the number of layers</b>, so the print takes much longer.",
    )
    yield Card(
        "bond",
        "Why is a print weakest between its layers?",
        "A layer fuses to the one below only in a <b>brief hot window</b>, before the plastic falls below its glass "
        "transition. A line is one continuous strand; the joint between layers is the newest, briefest bond.",
    )
    yield Card(
        "strength-gap",
        "How much strength does a bar printed standing up keep, compared with one lying flat?",
        "Pulled end to end, Bambu's standing bars kept <b>89%</b> (PLA Basic), <b>82%</b> (TPU) and only <b>68%</b> "
        "(PETG HF): standing up, the pull separates layers instead of breaking lines.",
    )
    yield Card(
        "cooling",
        "Why is part cooling a balancing act?",
        "The fan sets each line quickly so it <b>holds its shape</b>, but the more it cools, the <b>less heat is left "
        "to fuse</b> it to the layer below. PETG HF allows only 0 to 60% fan.",
    )
    yield Card(
        "overhang",
        "What limits an overhang, and what fixes one past the limit?",
        "Each layer can only bond to plastic beneath it; leaning out, more of each line hangs on air and sags. PLA "
        "Basic's limit is <b>55° from vertical</b>. Past it: <b>supports</b>, or turn the part.",
    )
    yield Card(
        "bridge",
        "What is a bridge, and why can it print without support?",
        "A short <b>horizontal span between two walls</b>: each line stretches across like a rope between posts. PLA "
        "Basic manages bridges up to about <b>30 mm</b>.",
    )
    yield Card(
        "orient",
        "How should you orient a part that takes a load?",
        "So the load runs <b>along its layers, not across them</b>. A wall hook printed lying on its side holds far "
        "more than one printed standing up, which snaps at a layer line.",
    )
    yield Card(
        "fumes",
        "What does UL Research Institutes recommend about printing fumes?",
        "Melting plastic gives off <b>VOCs and ultrafine particles</b>, ABS most, then nylon, then PLA. Prefer PLA, "
        "ventilate (an exhaust fan if you can), print at the lowest temperature, and don't hover; not where you sleep.",
    )
    yield Card(
        "thermal-runaway",
        "What is thermal-runaway protection, and why keep firmware updated?",
        "Firmware that <b>shuts the heater off</b> if the temperature reading stops making sense. It lives in the "
        "firmware, and a printer running overnight is a heater running overnight.",
    )


# ------------------------------------------------------------------ problem makers


def make_line_length(rng):
    metres = rng.choice((1.5, 2.5, 4.5, 6, 12))
    line = metres * RATIO
    assert close(line / RATIO, metres)
    return (
        f"The slicer says a part needs {sig(metres)} m of filament. About how long is the line the printer draws?",
        f"Each millimetre of filament becomes about 32 mm of line (2.405 ÷ 0.0754 ≈ 31.9), so about "
        f"{sig(metres)} × 31.9 ≈ <b>{sig(line)} m</b> of line.",
    )


def make_weight(rng):
    metres = rng.choice((1.5, 2.5, 4.5, 6, 12))
    mm3 = FILAMENT_AREA * metres * 1000
    cm3 = mm3 / 1000
    grams = cm3 * PLA_DENSITY
    assert close(grams / PLA_DENSITY, mm3 / 1000)
    return (
        f"What does {sig(metres)} m of 1.75 mm PLA weigh, at 1.24 g/cm³?",
        f"2.405 mm² × {int(metres * 1000):,} mm ≈ {float(sig(mm3)):,.0f} mm³ = {sig(cm3)} cm³, and × 1.24 ≈ "
        f"<b>{sig(grams)} g</b>, about {sig(grams / 10, 2)}% of a 1 kg spool.",
    )


def make_layers(rng):
    height = F(rng.choice((12, 24, 36, 48, 60)))
    coarse, fine = F(2, 10), rng.choice((F(12, 100), F(8, 100), F(16, 100)))
    n1, n2 = height / coarse, height / fine
    assert n1.denominator == 1 and n2.denominator == 1
    return (
        f"A part is {sig(height)} mm tall. How many layers does it take at {sig(coarse)} mm, and at {sig(fine)} mm?",
        f"{sig(height)} ÷ {sig(coarse)} = <b>{n1} layers</b>; {sig(height)} ÷ {sig(fine)} = <b>{n2} layers</b>. The "
        f"finer setting is smoother on slopes and curves, and takes {n2 - n1} more layers to draw.",
    )


def make_overhang(rng):
    angle = rng.choice((30, 40, 45, 50, 60, 65))
    step = 0.2 * math.tan(math.radians(angle))
    frac = step / 0.42
    ok = angle <= 55
    verdict = ("inside PLA Basic's 55° limit, so it <b>prints without support</b>" if ok
               else "past PLA Basic's 55° limit, so it <b>needs support</b> or a new orientation")
    off = (f"each 0.42 mm line hangs about <b>{sig(min(frac, 1) * 100, 2)}%</b> off the one below" if frac < 1
           else "each line misses the one below entirely")
    return (
        f"A PLA wall leans out {angle}° from vertical, printed in 0.2 mm layers. How far does each layer step out, "
        f"and does it need support?",
        f"0.2 × tan {angle}° {'=' if angle == 45 else '≈'} {sig(step, 2)} mm per layer: {off}. That's {verdict}.",
    )


# 16 concept cards + 4 problems = 20 cards, the site's limit.
PROBLEMS = (
    ("line-length", 1, make_line_length),
    ("filament-weight", 1, make_weight),
    ("layer-count", 1, make_layers),
    ("overhang-support", 1, make_overhang),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
