"""Flashcards for calibration.md.

Concept cards follow the article: what the A1 mini calibrates itself, the order of the five tests, volumetric
speed and the slicer's slowdown, pressure advance and the K value, reading the flow blocks, and what to check
before trusting a result. Problem cards: the flow-ratio update new = old x (100 + modifier) / 100, and the
tower reading start + height x step, in exact fractions checked by multiplying back.

Learning cards in the site's words.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, variants

ARTICLE = Article(
    slug="calibration",
    title="Calibrating a Filament",
    topic="Materials and Fixes",
    summary="What the A1 mini calibrates by itself, the five filament tests in order, and how to read and trust each one.",
    status="published",
)


def concept_cards():
    yield Card(
        "automatic",
        "Which filament calibration does an A1 mini run by itself, and how?",
        "<b>Pressure advance</b> (Bambu's flow dynamics): it purges at the wiper and an <b>eddy current sensor</b> in the "
        "toolhead measures the extrusion force. Automatic flow rate calibration is X1 only.",
    )
    yield Card(
        "order",
        "In what order are the five filament calibrations run?",
        "<b>Temperature, max volumetric speed, pressure advance, flow ratio, retraction</b>: each depends on the ones before.",
    )
    yield Card(
        "volumetric",
        "How do you work out the volumetric flow a line asks for, and what does the slicer do past the limit?",
        "<b>Layer height × line width × speed</b>, in mm³/s. Past the profile's maximum, the slicer <b>slows that feature</b> "
        "until it fits.",
    )
    yield Card(
        "pa",
        "What does pressure advance correct, and what does a higher K value mean?",
        "Nozzle pressure lags the toolhead: lines thin as it speeds up, blob as it slows. It pushes ahead of speed changes; "
        "a higher K means <b>more compensation</b>, for a combination with more delay.",
    )
    yield Card(
        "flow-blocks",
        "On a flow ratio test, which block do you choose?",
        "The <b>smoothest top surface</b>. Between two close ones, never the one with faint gaps: under-extrusion grows on "
        "larger prints.",
    )
    yield Card(
        "trust",
        "What should be true before you trust a calibration result?",
        "<b>Dry filament</b>, a <b>clean nozzle and extruder</b>, and a <b>washed plate</b>. Save the result to that "
        "filament's profile.",
    )


def make_flow(rng):
    old = rng.choice((F(98, 100), F(1), F(95, 100), F(102, 100)))
    mod = rng.choice((-10, -5, 5, 10, -3, 3))
    new = old * (100 + mod) / 100
    assert close(float(new * 100 / (100 + mod)), float(old))
    return (
        f"A filament's flow ratio is {float(old):g}. The smoothest test block is {mod:+d}. What's the new flow ratio?",
        f"{float(old):g} × {100 + mod} ÷ 100 = <b>{float(new):.4g}</b>.",
    )


def make_tower(rng):
    step = rng.choice((F(2, 1000), F(5, 1000)))
    height = rng.choice((F(8), F(11), F(15), F(20)))
    k = step * height
    assert close(float(k / height), float(step))
    return (
        f"A PA tower starts at K = 0 and rises {float(step):g} per millimetre. The corners look best at "
        f"{float(height):g} mm. What's the K value?",
        f"{float(step):g} × {float(height):g} = <b>{float(k):g}</b>.",
    )


# 6 concept cards + 2 problems = 8 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("flow", 1, make_flow), ("tower", 1, make_tower))


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
