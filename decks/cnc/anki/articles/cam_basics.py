"""Flashcards for cam_basics.md (CAD/CAM Workflow).

Concept cards: what CAM decides, the Job and Tool Controller, FreeCAD's units trap, compensation and cut
side, inside corners, heights and depths, step down and step over, climb and conventional milling and
which direction climbs, tags, ramp entry, post-processing and clamps. Problem cards are generated: the
path an outside or inside profile's centre traces, and counting passes.
"""

import math
from fractions import Fraction

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="cam_basics",
    title="CAM Basics",
    topic="CAD/CAM Workflow",
    summary=(
        "Turning a FreeCAD model into toolpaths: the Job and Tool Controller, offsetting the bit's centre, depth "
        "in passes, climb and conventional milling, tags and ramps, and post-processing for GRBL."
    ),
    status="published",
)

BIT = Fraction(635, 100)


def concept_cards():
    yield Card(
        "what",
        "What does CAM decide that a CAD model doesn't say?",
        "Where the <b>bit's centre</b> travels: which side of each line, how deep each pass, which way around, "
        "and where to leave material so the part stays put. Then it writes the G-code.",
    )
    yield Card(
        "job",
        "In FreeCAD's CAM workbench, what do a Job and a Tool Controller hold?",
        "The <b>Job</b>: the model, the stock, the post-processor, and its operations in order. A <b>Tool "
        "Controller</b>: a bit plus how to run it, spindle speed and horizontal, vertical and rapid feeds.",
    )
    yield Card(
        "units",
        "What happens if you type a feed rate into FreeCAD without a unit?",
        "With the default schema it's read as <b>mm per second</b>, sixty times a feed meant in mm a minute. Type "
        "the unit (<code>2438 mm/min</code>), or use the \"Metric Small Parts &amp; CNC\" schema.",
    )
    yield Card(
        "compensation",
        "What do Use Compensation and Cut Side do in a profile?",
        "<b>Use Compensation</b> offsets the path by the bit's radius. <b>Cut Side</b> picks the direction: "
        "<b>Outside</b> to free a part, <b>Inside</b> for a hole. Without it, the bit's centre runs on the line.",
    )
    yield Card(
        "inside-corners",
        "Why can't a router cut a sharp inside corner, and what does FreeCAD offer?",
        "The bit's centre only gets within <b>one radius</b> of each wall, so inside corners come out rounded to the "
        "bit's radius. The <b>Dogbone</b> dressup overcuts each corner so a square part can seat.",
    )
    yield Card(
        "heights",
        "What are Safe Height, Start Depth, Final Depth and Step Down?",
        "<b>Safe Height</b>: rapids only above it, clear of clamps. <b>Start</b> and <b>Final Depth</b>: the top "
        "and bottom of the cut. <b>Step Down</b>: how deep each pass goes.",
    )
    yield Card(
        "step-over",
        "What is Step Over in a pocket, and what does Adaptive do differently?",
        "<b>Step Over</b>: how far apart the rows are, as a percent of the bit's diameter; smaller is cleaner but "
        "slower. <b>Adaptive</b> varies the path so the bit's engagement never exceeds a set maximum.",
    )
    yield Card(
        "climb-vs-conventional",
        "How do climb and conventional milling differ?",
        "<b>Climb</b>: each flute enters at full chip thickness and thins out; no rubbing, cleaner finish, but "
        "larger loads on the machine. <b>Conventional</b>: starts at zero, rubs, then bites; poorer finish, gentler.",
    )
    yield Card(
        "climb-direction",
        "With a clockwise spindle, which direction is climb milling around an outside profile, and around a hole?",
        "Climb keeps the stock on the bit's right as it travels: <b>clockwise</b> around an outside profile, "
        "<b>counterclockwise</b> inside a hole.",
    )
    yield Card(
        "tags",
        "Why add tags to a profile?",
        "To leave small <b>bridges of uncut material</b> holding the part. Cut free on the last pass, a loose part "
        "can be thrown by the bit or snap it. Break the tags off and sand them flat afterwards.",
    )
    yield Card(
        "ramp",
        "What does a ramp entry do?",
        "Brings the bit into the material along a <b>slope, zigzag or helix</b> instead of plunging straight "
        "down, sharing the work along the flutes instead of loading the tip like a drill.",
    )
    yield Card(
        "post",
        "What does post-processing do, and what does FreeCAD not check?",
        "The <b>post-processor</b> translates FreeCAD's internal toolpaths into one controller's dialect, "
        "<code>grbl</code> for GRBL. Operations know nothing about <b>clamps</b>: check or simulate for collisions.",
    )


def make_path(rng):
    shape = rng.choice(("square", "disc"))
    size = rng.choice((30, 40, 50, 60, 75))
    side = rng.choice(("outside", "inside"))
    path = size + BIT if side == "outside" else size - BIT
    assert path == size + (1 if side == "outside" else -1) * 2 * (BIT / 2)
    what = f"a {size} mm square" if shape == "square" else f"a {size} mm diameter circle"
    kind = "part (outside profile)" if side == "outside" else "opening (inside profile)"
    return (
        f"A 1/4-inch (6.35 mm) bit cuts {what} {kind}, compensation on. What size does the bit's centre trace?",
        f"The centre runs one radius, 3.175 mm, {side} the line all the way round: {size} {'+' if side == 'outside' else '−'} "
        f"6.35 = <b>{float(path):g} mm</b>.",
    )


def make_passes(rng):
    depth = Fraction(rng.choice((12, 15, 18, 19))) + Fraction(1, 2)
    step = Fraction(rng.choice((3, 4, 5)))
    n = math.ceil(depth / step)
    last = depth - (n - 1) * step
    assert 0 < last <= step and (n - 1) * step + last == depth
    return (
        f"A profile cuts to a Final Depth of −{float(depth):g} mm from Z0 with a Step Down of {step} mm. How many "
        f"passes, and how deep is the last?",
        f"{float(depth):g} ÷ {step} = {float(depth / step):.2f}, so <b>{n} passes</b>: {n - 1} of {step} mm, then "
        f"<b>{float(last):g} mm</b> for the last.",
    )


# 12 concept cards + 2 problems = 14 cards.
PROBLEMS = (
    ("centre-path", 1, make_path),
    ("count-passes", 1, make_passes),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
