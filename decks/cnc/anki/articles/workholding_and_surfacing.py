"""Flashcards for workholding_and_surfacing.md (Workholding and Surfacing).

Concept cards: the two promises a file makes, locating vs supporting, positive stops vs friction, the corner
layout, clamps and the toolpath, heights over clamps, tabs, the spoilboard, why surface, surfacing advice,
the DWP611's limits, FreeCAD's Face operation. Problem cards are generated: surfacing pass count, and whether
a clamp is clear of a toolpath.
"""

import math

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="workholding_and_surfacing",
    title="Workholding and Surfacing",
    topic="Machine Control",
    summary=(
        "Stops and clamps, keeping clamps out of the toolpath, tabs and the sacrificial spoilboard, and "
        "surfacing the spoilboard flat to the machine."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "two-promises",
        "What two things does a G-code file assume about the stock?",
        "That it <b>never moves</b> from where work zero was set, and that its top is a <b>flat plane at a "
        "constant Z</b>. The machine can't check either.",
    )
    yield Card(
        "locate-support",
        "In fixture design, what's the difference between locating and supporting?",
        "<b>Locating</b> puts the work in the right position and orientation. <b>Supporting</b> keeps it there "
        "against the cutting forces, by a positive stop or by friction.",
    )
    yield Card(
        "stops-vs-friction",
        "Why do milling fixtures prefer positive stops over friction?",
        "The machine's <b>vibration</b> can make friction let go. A <b>stop</b> physically blocks movement and "
        "can't slip. Clamps pressing down hold only by friction.",
    )
    yield Card(
        "corner",
        "What's a simple hobby layout for holding a board?",
        "Two strips screwed to the spoilboard at a <b>right angle</b> as stops; push the board into the corner and "
        "<b>clamp</b> the other edges. The corner also puts the next board in the same place.",
    )
    yield Card(
        "clamps-path",
        "How do you keep the bit off the clamps?",
        "Clamps <b>outside the toolpath by more than the bit's radius</b>, Clearance and Safe Height <b>above "
        "the tallest clamp</b>, and trace the job with <b>Outline</b> before cutting.",
    )
    yield Card(
        "tabs",
        "Why does a part cut all the way through need tabs?",
        "The clamps hold the board, <b>not the part</b>. Without tabs the freed part can be thrown into the bit "
        "in the last few millimetres.",
    )
    yield Card(
        "spoilboard",
        "What is a spoilboard for?",
        "A <b>sacrificial sheet</b> (often MDF) under the stock. Cuts through the stock go slightly deeper, into "
        "the spoilboard, so the part's bottom edge comes out clean.",
    )
    yield Card(
        "why-surface",
        "Why surface a spoilboard, even a new one?",
        "Grooves from cut-throughs stop it supporting the work, and a sheet laid on the table <b>isn't "
        "automatically flat to the machine</b>. Surfacing makes it a plane parallel to X and Y travel.",
    )
    yield Card(
        "surfacing-advice",
        "How does CNCCookbook suggest running a surfacing bit?",
        "<b>Light cuts</b> (about 1/8 inch, or 1/16 inch), steps of about <b>two-thirds of the diameter</b> "
        "(not full, not half), and <b>arc into</b> the cut from the edge.",
    )
    yield Card(
        "dwp611-limits",
        "What limits a surfacing bit on the DeWalt DWP611?",
        "A <b>1/4-inch shank</b> and the manual's maximum bit diameter of <b>1-3/8 inch</b> (34.9 mm). Check the "
        "bit's rated speed too.",
    )
    yield Card(
        "face-op",
        "Which FreeCAD operation surfaces a spoilboard, and how deep should it go?",
        "The CAM <b>Face</b> operation. Just below the <b>deepest groove</b> and no deeper: every surfacing takes "
        "thickness for good.",
    )


def make_passes(rng):
    width = rng.choice((300, 400, 500, 600, 750))
    inch, dia = rng.choice((("1", 25.4), ("1-1/8", 28.575), ("1-1/4", 31.75)))
    step = dia * 2 / 3
    n = 1 + math.ceil((width - dia) / step - 1e-9)
    return (
        f"Surfacing a spoilboard {width} mm wide with a {inch}-inch ({dia:.1f} mm) bit, stepping over two-thirds "
        f"of its diameter. How many passes?",
        f"Step = {dia:.1f} × 2 ÷ 3 = {step:.2f} mm. 1 + ({width} − {dia:.1f}) ÷ {step:.2f} = "
        f"{1 + (width - dia) / step:.1f}, so <b>{n} passes</b>.",
    )


def make_clear(rng):
    inch, dia = rng.choice((("1/8", 3.175), ("1/4", 6.35)))
    gap = rng.choice((1, 2, 3, 4, 5, 6))
    r = dia / 2
    ok = gap > r
    return (
        f"A toolpath passes {gap} mm from a clamp's edge, with a {inch}-inch ({dia:g} mm) bit. Does the bit clear "
        f"the clamp?",
        f"The path is the bit's <b>centre</b>, and its edge reaches {r:.3f} mm beyond. "
        + (f"<b>Yes</b>, by only {gap - r:.3f} mm: allow more margin." if ok
           else f"<b>No</b>: it reaches {r - gap:.3f} mm into the clamp."),
    )


# 11 concept cards + 2 problems = 13 cards.
PROBLEMS = (
    ("surfacing-passes", 1, make_passes),
    ("clamp-clearance", 1, make_clear),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
