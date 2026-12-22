"""Flashcards for docs/what_is_a_radio_wave.md.

Concept cards follow the article's two ideas (AC set loose from the wire; one number,
two units) plus the spectrum and the two comparison words. The calculation the
article teaches is λ = 300 ÷ f; problem cards use exact fractions and check the
answer by multiplying back (f × λ = 300).

Learning cards in the site's words, never ISED bank questions.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, variants

ARTICLE = Article(
    slug="what_is_a_radio_wave",
    title="What Is a Radio Wave?",
    topic="Radio Fundamentals",
    summary="Radio waves as AC set loose from the wire, frequency and wavelength, the spectrum, phase, and harmonics.",
    status="published",
)


def concept_cards():
    yield Card(
        "what",
        "What is a radio wave?",
        "<b>AC set loose from the wire</b>: electric and magnetic fields at right angles to each other "
        "and to the direction of travel, moving together.",
    )
    yield Card(
        "speed",
        "How fast does a radio wave travel?",
        "At the <b>speed of light</b>, about 300,000 km/s in free space; slower in cable.",
    )
    yield Card(
        "wavelength",
        "What is wavelength, and how do you get it from frequency?",
        "The distance a wave travels in <b>one cycle</b>. λ (m) = <b>300 ÷ f (MHz)</b>.",
    )
    yield Card(
        "inverse",
        "What happens to wavelength when frequency goes up?",
        "It goes <b>down</b>, in proportion: four times the frequency, a quarter of the wavelength. "
        "Band names are rounded wavelengths (the 20 m band is about 14 MHz).",
    )
    yield Card(
        "spectrum",
        "What frequency ranges are MF, HF, VHF and UHF?",
        "MF 0.3–3 MHz, <b>HF 3–30 MHz</b>, <b>VHF 30–300 MHz</b>, UHF 300–3,000 MHz: decade bands.",
    )
    yield Card(
        "phase",
        "What is phase?",
        "The <b>timing difference</b> between two waves of the same frequency whose cycles don't start at "
        "the same instant, measured in degrees of a cycle: a quarter-cycle late is 90°.",
    )
    yield Card(
        "harmonic",
        "What is a harmonic?",
        "A <b>whole-number multiple</b> of a frequency, the fundamental. For 2 kHz, 4 kHz is the second "
        "harmonic and 6 kHz the third.",
    )


def make_wavelength(rng):
    f = rng.choice((F(3_750, 1000), F(7_125, 1000), F(14_200, 1000), F(28_400, 1000),
                    F(50_125, 1000), F(146_520, 1000), F(446), F(25), F(2)))
    lam = F(300) / f
    assert close(float(f * lam), 300)
    shown = f"{float(lam):.3g}" if lam < 10 else f"{float(lam):.1f}"
    return (
        f"What's the free-space wavelength of a {float(f):g} MHz signal?",
        f"λ = 300 ÷ {float(f):g} = <b>{shown} m</b>.",
    )


def make_frequency(rng):
    lam = rng.choice((F(160), F(80), F(40), F(20), F(10), F(6), F(2)))
    f = F(300) / lam
    assert close(float(f * lam), 300)
    return (
        f"Roughly what frequency has a wavelength of {lam} m?",
        f"f = 300 ÷ λ = 300 ÷ {lam} = <b>{float(f):g} MHz</b>, near the {lam} m band.",
    )


# 7 concept cards + 2 problems = 9 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("wavelength", 1, make_wavelength), ("frequency", 1, make_frequency))


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
