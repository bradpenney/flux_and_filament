"""Flashcards for docs/beam_antennas.md.

Concept cards follow the article's two ideas (parasitic elements; what gain means)
plus quads and loops. The problem card uses the article's element-length rules
(reflector 150 ÷ f, driven 143 ÷ f, director 136 ÷ f, loop 306 ÷ f), in exact
fractions checked by multiplying back.

Learning cards in the site's words, never ISED bank questions.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, variants

ARTICLE = Article(
    slug="beam_antennas",
    title="Beam Antennas",
    topic="Antennas & Feedlines",
    summary="Yagis and their parasitic elements, gain, front-to-back ratio and bandwidth, and quads and delta loops.",
    status="published",
)


def concept_cards():
    yield Card(
        "parasitic",
        "How do a Yagi's parasitic elements get their energy, and which way does each push the beam?",
        "From the <b>driven element's field</b>, with no feedline. A <b>shorter</b> element is a director: the "
        "beam goes <b>toward</b> it. A <b>longer</b> one is a reflector: the beam goes <b>away</b> from it.",
    )
    yield Card(
        "gain",
        "What increases a Yagi's gain, and what does stacking two give?",
        "More directors, a longer boom and wider spacing. Stacking two identical beams adds about <b>3 dB</b>. "
        "Gain is redirected power, measured against a reference.",
    )
    yield Card(
        "f-b",
        "What does a beam's front-to-back ratio describe?",
        "The <b>power radiated forward ÷ the power radiated in the opposite direction</b>.",
    )
    yield Card(
        "bandwidth",
        "What is an antenna's bandwidth, and what widens it?",
        "The range of frequencies it works well over. <b>Thicker elements</b> widen it.",
    )
    yield Card(
        "loops",
        "How big is each loop of a quad or delta loop, and what sets its polarization?",
        "About <b>one wavelength</b> around, 306 ÷ f metres. The <b>feed point</b> sets polarization: on a "
        "horizontal side, horizontal; on a vertical side, vertical. Quads suffer more weather damage.",
    )


RULES = (("reflector", F(150)), ("driven element", F(143)), ("director", F(136)), ("quad driven loop", F(306)))


def make_element(rng):
    part, k = rng.choice(RULES)
    f = rng.choice((F(14), F(142, 10), F(214, 10), F(281, 10), F(501, 10)))
    length = k / f
    assert close(float(length * f), float(k))
    return (
        f"About how long is a beam's {part} for {float(f):g} MHz?",
        f"{float(k):g} ÷ {float(f):g} ≈ <b>{float(length):.2f} m</b>.",
    )


# 5 concept cards + 1 problem = 6 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("element", 1, make_element),)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
