"""Flashcards for first_print.md (First Print and Calibration).

Concept cards follow the article's three questions (what the printer does before it
prints, why the first layer is so sensitive, how to tell if it worked), then levelling,
the textured plate's offset, and flow ratio, from the A1 mini's start G-code and
Bambu Studio's profiles. Problem cards are generated on the article's line model: line
width at a first-layer height, what a flow ratio changes, and how much of the plate
levelling measures.
"""

import math

from exploring_toolkit.anki import Article, Card, close, sig, variants

ARTICLE = Article(
    slug="first_print",
    title="First Print and Calibration",
    topic="Printing Basics",
    summary=(
        "What the A1 mini does before it prints, why a tenth of a millimetre makes or breaks the first layer, "
        "levelling, reading a first layer by eye, and flow ratio."
    ),
    status="published",
)

AREA = (0.42 - 0.2) * 0.2 + math.pi * 0.1**2   # mm², the planned line's cross-section, about 0.0754
PITCH = 0.377                                    # mm between line centres


def width(h, area=AREA):
    """A line with rounded ends, height h, holding `area` mm² of plastic."""
    return (area - math.pi / 4 * h * h) / h + h


def concept_cards():
    yield Card(
        "start-gcode",
        "What is start G-code?",
        "The block of commands Bambu Studio puts at the <b>front of every print file</b>: heating, measuring the bed, "
        "priming the nozzle, and the printer's checks, each named in Bambu's comments.",
    )
    yield Card(
        "three-steps",
        "What three start-up steps do the essential work before a first layer?",
        "<b>Heat</b> the bed and nozzle (65 and 220 °C for PLA on a textured plate), <b>measure the bed</b>, and "
        "<b>prime the nozzle</b> with a load line along the plate's edge so plastic is flowing when the part begins.",
    )
    yield Card(
        "protective-checks",
        "What do the A1 mini's other start-up checks protect against?",
        "The <b>vibration check</b> measures resonance so vibration suppression can cancel it; <b>plate detection</b> "
        "catches a wrong or missing plate; <b>runout, clog and tangle</b> detection watch the filament.",
    )
    yield Card(
        "optional",
        "Which two start-up steps are optional, and how should a first print set them?",
        "<b>Auto Bed Leveling</b> and <b>Flow Dynamics Calibration</b>. Leave both on <b>automatic</b>: bed height "
        "and how a new spool flows are the two things most likely to be off.",
    )
    yield Card(
        "sensitive",
        "Why is the first layer so much more sensitive than the rest?",
        "Every other layer lands on plastic the printer just made, at a height it controls exactly. The first lands on "
        "the <b>plate</b>, which is never perfectly flat or exactly where expected.",
    )
    yield Card(
        "gap-width",
        "Why does the nozzle's height decide a first-layer line's width?",
        "The extruder pushes a <b>set volume per millimetre</b> whatever is below. Too high, the plastic stays a round "
        "bead with gaps; too low, it's forced sideways into ridges. 0.1 mm high turns 0.42 mm into 0.32 mm.",
    )
    yield Card(
        "first-layer-settings",
        "What do the A1 mini's profiles do differently for the first layer?",
        "The PLA profile turns the <b>cooling fan off</b> so the plastic flows into the plate, and the process prints "
        "it at only <b>50 mm/s</b>, a quarter of the outer-wall speed.",
    )
    yield Card(
        "textured-offset",
        "Why does the A1 mini lower the nozzle 0.02 mm for the textured plate?",
        "Homing touches the <b>tops of the texture's bumps</b>, but the first layer must fill the valleys too. "
        "0.02 mm, a tenth of a layer, gives the same squish as on a smooth plate.",
    )
    yield Card(
        "levelling",
        "What does bed levelling do, and which area does the A1 mini level?",
        "It measures the plate's height at points, maps it, and <b>moves the nozzle to keep the gap even</b>. The A1 "
        "mini measures only the area the <b>first layer</b> will cover.",
    )
    yield Card(
        "read-layer",
        "How do you read a first layer by eye?",
        "<b>Good</b>: flat, closed lines, no gaps or ridges. <b>Round lines with gaps</b>: too high or too little "
        "plastic. <b>Ridges or scraping</b>: too low or too much. A <b>lifting corner</b>: it isn't gripping.",
    )
    yield Card(
        "clean-plate",
        "How does Prusa's handbook say to clean a PEI plate?",
        "With the plate <b>cold</b>: isopropyl alcohol on an unscented paper towel, or warm water with a few drops of "
        "dish soap. Then don't touch the surface with hands or dirty tools.",
    )
    yield Card(
        "flow-ratio",
        "What is flow ratio, and when should you change it?",
        "A number that <b>scales every extrusion</b> for a filament; Bambu recommends 0.95 to 1.05 (PLA Basic 0.98). "
        "Leave it alone until prints are reliable and a surface shows a consistent fault.",
    )


# ------------------------------------------------------------------ problem makers


def make_width(rng):
    h = rng.choice((0.12, 0.15, 0.25, 0.3))
    w = width(h)
    gap = PITCH - w
    if gap > 0:
        verdict = (f"narrower than the 0.377 mm between lines, so there's a gap of about {sig(gap, 1)} mm: the layer "
                   f"<b>won't close</b> and grips the plate less (nozzle <b>too high</b>).")
    else:
        verdict = (f"wider than the 0.377 mm between lines by about {sig(-gap, 2)} mm, so the excess is pushed up "
                   f"into <b>ridges</b> (nozzle <b>too low</b>).")
    assert close((w - h) * h + math.pi / 4 * h * h, AREA)
    return (
        f"A first-layer line planned at 0.42 × 0.2 mm (0.0754 mm²) comes out {h} mm tall because the nozzle is off. "
        f"How wide is it, and what does the layer look like? (Width = (0.0754 − 0.785 h²) ÷ h + h.)",
        f"(0.0754 − 0.785 × {h}²) ÷ {h} + {h} ≈ <b>{w:.3f} mm</b>, {verdict}",
    )


def make_flow(rng):
    ratio = rng.choice((0.94, 0.96, 0.98, 1.02, 1.04))
    length = rng.choice((100, 200, 500))
    fil = length / ((math.pi * 1.75**2 / 4) / AREA)
    area = AREA * ratio
    w = width(0.2, area)
    return (
        f"A {length} mm line takes about {fil:.2f} mm of 1.75 mm filament at a flow ratio of 1.00. How much does it "
        f"take at {ratio:.2f}, and how wide does a 0.2 mm tall line come out?",
        f"Flow ratio scales every extrusion: {fil:.2f} × {ratio:.2f} ≈ <b>{fil * ratio:.2f} mm</b>. The cross-section "
        f"becomes {area:.4f} mm², so the line is ({area:.4f} − 0.0314) ÷ 0.2 + 0.2 ≈ <b>{w:.2f} mm</b> wide instead "
        f"of 0.42.",
    )


def make_level_area(rng):
    side = rng.choice((10, 20, 40, 60, 90))
    frac = side * side / (180 * 180)
    return (
        f"The A1 mini's plate is 180 × 180 mm, and it levels only the area under the first layer. For a part with a "
        f"{side} × {side} mm footprint, roughly what fraction of the plate is that, and why is it enough?",
        f"{side * side:,} ÷ 32,400 mm² ≈ <b>{sig(frac * 100, 2)}%</b> of the plate. Only the first layer touches the "
        f"plate; every layer above lands on plastic.",
    )


# 12 concept cards + 3 problems = 15 cards.
PROBLEMS = (
    ("first-layer-width", 1, make_width),
    ("flow-ratio", 1, make_flow),
    ("levelling-area", 1, make_level_area),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
