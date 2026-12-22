"""Flashcards for docs/transmitters_and_receivers.md.

Concept cards follow the article: each transmitter's chain, the superheterodyne's
stages, detectors, the image, and the three receiver measures. Problem cards are the
article's calculations: the local oscillator and image for a 455 kHz IF (in exact
kHz), and a final stage's efficiency and heat (exact fractions).

Learning cards in the site's words, never ISED bank questions.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="transmitters_and_receivers",
    title="Transmitters and Receivers",
    topic="Radio Fundamentals",
    summary="CW, SSB, and FM transmitters stage by stage, the superheterodyne receiver, the image, and sensitivity, selectivity, and AGC.",
    status="published",
)


def concept_cards():
    yield Card(
        "cw-tx",
        "What are the stages of a CW transmitter, and why the buffer?",
        "<b>Oscillator</b> (at the transmitted frequency), <b>buffer</b>, <b>power amplifier</b>; the key "
        "switches the carrier. The buffer stops changes in the load from shifting the oscillator.",
    )
    yield Card(
        "ssb-tx",
        "How does an SSB transmitter build its signal?",
        "Speech amplifier → <b>balanced modulator</b> with a fixed oscillator (audio moved to RF, carrier "
        "removed) → <b>sideband filter</b> → <b>mixer</b> with the VFO (to the operating frequency) → final "
        "amplifier.",
    )
    yield Card(
        "fm-tx",
        "What's different about an FM transmitter?",
        "The <b>modulator alters the oscillator's frequency</b>, and a <b>frequency multiplier</b> uses a "
        "harmonic to reach the output frequency.",
    )
    yield Card(
        "superhet",
        "What is the superheterodyne's one trick?",
        "It <b>moves every station to one fixed intermediate frequency (IF)</b>, so a fixed sharp filter "
        "and a high-gain amplifier do the hard work once, whatever you tune. The tuning knob moves the "
        "local oscillator, not a filter.",
    )
    yield Card(
        "stages",
        "In a superheterodyne, which stage gives most of the gain, most of the selectivity, and sets the received frequency?",
        "The <b>IF amplifier</b>, the <b>IF filter</b>, and the <b>local oscillator</b>. The RF amplifier is "
        "the low-noise front end.",
    )
    yield Card(
        "detectors",
        "How are SSB/CW and FM detected?",
        "SSB/CW: a <b>product detector</b> mixes the IF with a <b>BFO</b> to replace the missing carrier. "
        "FM: a <b>limiter</b> removes amplitude variations, then a <b>discriminator</b> turns frequency "
        "swings into audio.",
    )
    yield Card(
        "image",
        "What is the image frequency, and where must it be stopped?",
        "A second frequency <b>twice the IF away</b>, on the far side of the oscillator, that mixes to the "
        "same IF. Once it's at the IF nothing can tell it apart, so it must be stopped <b>before the "
        "mixer</b>; a high first IF moves it far away (dual conversion).",
    )
    yield Card(
        "measures",
        "What do sensitivity, selectivity and dynamic range describe?",
        "The weakest usable signal; rejecting signals close to the wanted one; coping with very strong "
        "and very weak signals at the same time.",
    )


def make_lo(rng):
    sig = rng.choice((3_540, 3_750, 7_100, 7_150, 14_200))
    lo = sig + 455
    image = lo + 455
    assert image - sig == 2 * 455
    return (
        f"A receiver with a 455 kHz IF and its oscillator above the signal is tuned to {sig / 1000:.3f} MHz. "
        f"Where are the oscillator and the image?",
        f"Oscillator: {sig / 1000:.3f} + 0.455 = <b>{lo / 1000:.3f} MHz</b>. Image: another 455 kHz up, "
        f"<b>{image / 1000:.3f} MHz</b>.",
    )


def make_heat(rng):
    dc, rf = rng.choice(((200, 125), (160, 100), (150, 90), (250, 150), (200, 130)))
    eff = F(rf, dc)
    assert dc - rf == dc * (1 - eff)
    return (
        f"A final stage draws {dc} W of DC and delivers {rf} W of RF. How efficient is it, and where did the rest go?",
        f"{rf} ÷ {dc} = <b>{float(eff) * 100:g}%</b>; the other <b>{dc - rf} W</b> is heat.",
    )


# 8 concept cards + 2 problems = 10 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("oscillator-image", 1, make_lo), ("efficiency", 1, make_heat))


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
