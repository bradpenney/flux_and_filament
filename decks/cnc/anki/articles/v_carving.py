"""Flashcards for v_carving.md (V-Carving).

Concept cards: depth is width, the centre line and inscribed circle, sharp corners, angle and depth, Z and
flatness sensitivity, the full-diameter ceiling, Final Depth, what to do with wide areas, preparing shapes in
FreeCAD, the V-bit Tool Controller. Problem cards are generated: depth for a stroke, and what happens in an
area wider than the bit.
"""

import math

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="v_carving",
    title="V-Carving",
    topic="CAD/CAM Workflow",
    summary=(
        "Depth set by width along a shape's centre line, sharp corners, the bit's angle, the widest a V-bit "
        "can cut, and FreeCAD's Vcarve operation."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "depth-rule",
        "In a V-carve, how deep does the bit go for a stroke of a given width?",
        "<b>depth = (width ÷ 2) ÷ tan(angle ÷ 2).</b> For a 90° bit, half the width: a 6 mm stroke is cut "
        "3 mm deep.",
    )
    yield Card(
        "centre-line",
        "Where does a V-carve's path run, and how does FreeCAD set the depth along it?",
        "Down the shape's <b>centre line</b> (its medial axis, found with a Voronoi diagram). At each point the "
        "<b>largest inscribed circle</b>'s radius and the bit's angle give the depth.",
    )
    yield Card(
        "sharp-corners",
        "Why can a V-carve leave sharp inside corners?",
        "Toward a corner the largest circle that fits <b>shrinks to nothing</b>, so the depth does too and the "
        "bit rises to its <b>point</b>. A flat end mill always leaves its own radius.",
    )
    yield Card(
        "angle",
        "For the same stroke, how do a 60° and a 90° V-bit differ?",
        "The <b>60° goes deeper</b> (a 6 mm stroke: 5.20 mm against 3.00 mm): deeper letters, more wood removed, "
        "a more fragile tip. The 90° stays shallow, which suits thin stock.",
    )
    yield Card(
        "z-sensitivity",
        "Why is a V-carve so sensitive to Z zero and flat stock?",
        "Width follows depth: for a 90° bit every <b>0.1 mm</b> of depth error is <b>0.2 mm</b> of width. A "
        "board that isn't flat carves wider on one side than the other.",
    )
    yield Card(
        "ceiling",
        "What is the widest a V-bit can cut, and how deep does it go there?",
        "<b>Its own diameter.</b> It stops at <b>radius ÷ tan(angle ÷ 2)</b>, 6.35 mm for a 1/2-inch 90° bit. "
        "A wider area is left with an uncut strip along each side.",
    )
    yield Card(
        "final-depth",
        "What happens if a Vcarve's Final Depth is shallower than the deepest point?",
        "The bit stops at Final Depth, so the <b>wide parts come out narrower</b> than drawn.",
    )
    yield Card(
        "wide-areas",
        "A design's widest region is wider than your V-bit. What are the options?",
        "Use a <b>wider bit</b>, or a design with <b>narrower strokes</b>. Large bold letters are a job for a "
        "flat bit's pocket.",
    )
    yield Card(
        "prepare-shapes",
        "What does FreeCAD's Vcarve need as its base geometry?",
        "A Draft <b>ShapeString</b> as it is, or <b>faces</b>: an imported SVG is turned into faces with Draft "
        "Upgrade/Downgrade. One object per Vcarve operation.",
    )
    yield Card(
        "tool-controller",
        "What does Vcarve need from its Tool Controller?",
        "A cutter with a <b>cutting edge angle</b> (a V-bit or engraver); it refuses to run without one. Set the "
        "real bit's <b>angle and diameter</b>: the depth calculation uses both.",
    )


def make_depth(rng):
    width = rng.choice((4, 5, 6, 8, 10))
    angle = rng.choice((60, 90))
    d = (width / 2) / math.tan(math.radians(angle / 2))
    return (
        f"A V-carved stroke is {width} mm wide. How deep does a {angle}° V-bit cut there?",
        f"({width} ÷ 2) ÷ tan({angle // 2}°) = {width / 2:g} ÷ {math.tan(math.radians(angle / 2)):.3f} = "
        f"<b>{d:.2f} mm</b>.",
    )


def make_too_wide(rng):
    dia_in, dia = rng.choice(((("1/2", 12.7)), ("1", 25.4)))
    region = round(dia + rng.choice((2.3, 3.3, 5.3)), 1)
    stop = (dia / 2) / math.tan(math.radians(45))
    uncut = (region - dia) / 2
    return (
        f"A design's widest region is {region:g} mm across. Your 90° V-bit is {dia_in} inch ({dia:g} mm) in "
        f"diameter. How deep does it go there, and what's left?",
        f"It stops at its full diameter, <b>{stop:.2f} mm</b> deep, cutting {dia:g} mm wide and leaving "
        f"<b>{uncut:.2f} mm</b> uncut along each side.",
    )


# 10 concept cards + 2 problems = 12 cards.
PROBLEMS = (
    ("depth-for-width", 1, make_depth),
    ("wider-than-bit", 1, make_too_wide),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
