"""Flashcards for slicing.md (Slicing).

Concept cards follow the article's three questions (where are the edges, what fills
them, what holds up an overhang), then G-code's E and the profile's speeds, on Bambu
Studio's "0.20mm Standard" profile for the A1 mini. Problem cards are generated: grid
spacing at a density, the top-layer rule, whether a slope gets support, and writing a
G1 move.
"""

import math
from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, sig, variants

ARTICLE = Article(
    slug="slicing",
    title="Slicing",
    topic="Printing Basics",
    summary=(
        "How a slicer turns a model into moves: layers and outlines, walls, shells and sparse infill, the seam, "
        "support thresholds measured from horizontal, and the E in a G1 move."
    ),
    status="published",
)

RATIO = (math.pi * 1.75**2 / 4) / ((0.42 - 0.2) * 0.2 + math.pi * 0.1**2)   # mm of line per mm of filament


def concept_cards():
    yield Card(
        "what",
        "What does a slicer do?",
        "It turns a model's <b>surface</b> into a printer's <b>list of moves</b>: cuts it into layers, decides what "
        "fills each one and what holds up overhangs, then writes <b>G-code</b>.",
    )
    yield Card(
        "stl-3mf",
        "What is the difference between an STL file and a 3MF file?",
        "Both describe a model's surface as a <b>mesh of triangles</b>. A <b>3MF</b> can also carry colours and print "
        "settings.",
    )
    yield Card(
        "layers",
        "How does the slicer find each layer's outline?",
        "It cuts the model with a <b>flat plane at every layer height</b> (0.2 mm in the standard profile) and keeps "
        "the outline where the plane meets the surface: a 20 mm cone becomes 100 circles.",
    )
    yield Card(
        "fill-kinds",
        "What three kinds of plastic fill a layer in Bambu Studio's standard profile?",
        "<b>Walls</b>: two loops round every outline (0.42 + 0.45 mm). <b>Solid shells</b>: the top 5 and bottom 3 "
        "layers. <b>Sparse infill</b>: a 15% grid, lines about 6 mm apart.",
    )
    yield Card(
        "top-more",
        "Why does a print need more solid top layers than bottom ones?",
        "The top is printed <b>over sparse infill</b>, so its first layers have to bridge the gaps between infill "
        "lines before the surface can come out flat.",
    )
    yield Card(
        "cube-air",
        "How much of a default 20 mm cube is plastic, and where is most of it?",
        "About <b>2.7 cm³ of its 8 cm³</b>, so two-thirds air, roughly 3.3 g of PLA. About <b>45%</b> of the plastic "
        "is in the walls, the only part solid in all 100 layers.",
    )
    yield Card(
        "stronger",
        "To make a loaded part stronger, is more infill or more walls the better spend?",
        "Usually <b>more walls</b>: most of a part's strength is in its shell. Doubling infill to 30% adds about a "
        "third more plastic but leaves the shell the load bears on unchanged.",
    )
    yield Card(
        "seam",
        "What is the seam, and what does Bambu Studio's \"aligned\" setting do with it?",
        "The mark where each wall loop <b>starts and ends</b>. <b>Aligned</b> stacks every layer's seam above the "
        "last, making one neat vertical line; rotate the part so it falls on a corner or the back.",
    )
    yield Card(
        "threshold",
        "How does Bambu Studio's support threshold angle differ from a datasheet's overhang angle?",
        "The slicer measures the surface's slope <b>up from horizontal</b>; datasheets measure from <b>vertical</b>. "
        "The standard 30° threshold is 60° from vertical, a little past PLA Basic's 55° limit.",
    )
    yield Card(
        "support-defaults",
        "What are Bambu Studio's standard support defaults?",
        "Supports are <b>off</b> (switch them on for a model that needs them), and the type is <b>tree(auto)</b>: thin "
        "branches grown up from the plate, with the slicer finding the overhangs itself.",
    )
    yield Card(
        "e-word",
        "What does the E word in a printer's G1 move mean, and what does M83 do?",
        "<b>E</b> is how far to push the filament during the move. <b>M83</b>, in the A1 mini's start G-code, sets "
        "relative extrusion: each E is the amount for that move alone.",
    )
    yield Card(
        "speeds",
        "What speeds does the standard profile use for each kind of line?",
        "Outer wall <b>200 mm/s</b>, inner wall 300, sparse infill 270, first layer only <b>50</b> (time to grip the "
        "plate), and travel moves, which extrude nothing, 700.",
    )


# ------------------------------------------------------------------ problem makers


def make_grid(rng):
    d = F(rng.choice((10, 20, 25, 30, 40)), 100)
    gap = 2 * F(45, 100) / d
    exact = F(sig(gap)) == gap
    return (
        f"Bambu Studio's grid infill, with 0.45 mm lines, is 6 mm apart at 15%. How far apart are the lines at "
        f"{sig(d * 100)}%?",
        f"Grid lines run two ways, so the spacing is 2w ÷ d = 2 × 0.45 ÷ {sig(d)} {'=' if exact else '≈'} "
        f"<b>{sig(gap)} mm</b>. Denser infill, closer lines.",
    )


def make_top(rng):
    h = F(rng.choice((8, 12, 16, 24, 28)), 100)
    thick = 5 * h
    if thick >= 1:
        answer = (f"5 × {sig(h)} = {sig(thick)} mm, already at least the 1.0 mm minimum, so it keeps <b>5 top "
                  f"layers</b>.")
    else:
        n = math.ceil(1 / h)
        answer = (f"5 × {sig(h)} = {sig(thick)} mm, under the 1.0 mm minimum top thickness, so Bambu Studio adds "
                  f"layers: ⌈1.0 ÷ {sig(h)}⌉ = <b>{n} top layers</b> ({sig(n * h)} mm).")
    return (
        f"The standard profile prints 5 top layers with a 1.0 mm minimum top thickness. How many top layers does a "
        f"print get at {sig(h)} mm layers?",
        answer,
    )


def make_support(rng):
    lean = rng.choice((35, 45, 50, 55, 58, 62, 65, 70))
    slope = 90 - lean
    gets = slope < 30
    note = ""
    if not gets and lean > 55:
        note = " It's past PLA Basic's 55° limit, though, so it may print a little rough."
    return (
        f"With supports switched on and the standard 30° threshold, does a surface leaning {lean}° from vertical get "
        f"support?",
        f"Slope from horizontal = 90° − {lean}° = {slope}°: {'below' if gets else 'not below'} the 30° threshold, so "
        f"it <b>{'gets support' if gets else 'gets no support'}</b>.{note}",
    )


def make_move(rng):
    length = rng.choice((16, 32, 48, 64, 80))
    speed = rng.choice((50, 200, 270, 300))
    kind = {50: "first-layer line", 200: "outer wall", 270: "sparse infill", 300: "inner wall"}[speed]
    x = 10 + length
    e = length / RATIO
    return (
        f"Write the G1 move for a straight {length} mm line of {kind} at {speed} mm/s, ending at X = {x}, Y = 20, "
        f"with relative extrusion (about 31.9 mm of line per mm of filament).",
        f"E = {length} ÷ 31.9 ≈ {e:.3f} mm of filament; F is in mm per minute: {speed} × 60 = {speed * 60:,}.<br>"
        f"<code>G1 X{x} Y20 E{e:.3f} F{speed * 60}</code>",
    )


# 12 concept cards + 4 problems = 16 cards.
PROBLEMS = (
    ("grid-spacing", 1, make_grid),
    ("top-layers", 1, make_top),
    ("support-threshold", 1, make_support),
    ("write-move", 1, make_move),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
