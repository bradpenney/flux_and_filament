"""Flashcards for docs/why_interference_happens.md.

Concept cards follow the article's spine (source, path, victim; a wrong signal vs a
right signal that's too strong) and each mechanism it names. Problem cards are the
three calculations the article teaches: a harmonic's frequency, the 2f1 − f2
intermodulation product, and the far-field estimate E ≈ √(30PG) ÷ d. Frequencies are
held in kHz as whole numbers so the arithmetic stays exact.

Learning cards in the site's words, never ISED bank questions.
"""

import math
from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, variants

ARTICLE = Article(
    slug="why_interference_happens",
    title="Why Interference Happens",
    topic="Station & Safety",
    summary=(
        "Source, path, and victim; harmonics, splatter, key clicks, and parasitics; overload, "
        "desensitization, intermodulation, and audio rectification."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "spine",
        "What three parts does every interference problem have, and why name them first?",
        "A <b>source</b> (the transmitter), a <b>path</b> (the air or the wires) and a <b>victim</b> "
        "(whatever misbehaves). Where the fault lives decides who fixes it: a wrong signal is fixed at "
        "the source, a right signal that's too strong at the victim.",
    )
    yield Card(
        "unwanted",
        "What are the two kinds of unwanted emission, and what belongs in each?",
        "<b>Out-of-band</b>: just outside the necessary bandwidth, made by the modulation itself "
        "(splatter, key clicks). <b>Spurious</b>: farther out, and reducible without affecting the "
        "information (harmonics, parasitics, mixing products). Both are fixed at the transmitter.",
    )
    yield Card(
        "harmonics",
        "What are harmonics, and what makes a transmitter produce more of them?",
        "Unwanted signals at <b>whole-number multiples</b> of the operating frequency. "
        "<b>Overdriven stages</b> (too much drive) grow them, and a missing cover lets more escape.",
    )
    yield Card(
        "splatter",
        "What causes splatter on SSB?",
        "<b>Overmodulation</b>: too much microphone gain drives the amplifier into flat-topping, "
        "and the distorted signal spreads energy just outside its necessary bandwidth.",
    )
    yield Card(
        "key-clicks",
        "Why do key clicks happen, and what's the cure?",
        "The carrier's <b>rise and decay are too sharp</b>. Hard edges spread energy far either side of "
        "the CW signal; shaping the edges over a few milliseconds removes it. Check the keying filter "
        "and the stages after it.",
    )
    yield Card(
        "parasitics",
        "What is a parasitic oscillation, and where can it appear?",
        "An amplifier turned oscillator by <b>unwanted positive feedback</b>, generating a signal of "
        "its own <b>above or below</b> the operating frequency.",
    )
    yield Card(
        "overload",
        "A neighbour's TV breaks up whenever you transmit, on any band. What's the likely mechanism, and where is it fixed?",
        "<b>Overload</b>: your clean fundamental is too strong for the TV's front end. It follows you to "
        "every band, and the fix is at the victim, starting with a high-pass filter at the TV.",
    )
    yield Card(
        "desense",
        "What is desensitization, and how does it show itself?",
        "A strong signal near the receiver's frequency makes it turn its gain down (through AGC or "
        "front-end compression), so <b>weak signals vanish</b>. Nothing new is heard; things go quiet. "
        "Two stations on one band at a field day are the classic case.",
    )
    yield Card(
        "intermod",
        "What is intermodulation, and why is nobody actually on the frequency you hear it on?",
        "Two strong signals <b>mix in a non-linear device</b>, often making 2f₁ − f₂, a signal neither "
        "station sent. The device can be a receiver's front end or a corroded joint outside "
        "(the rusty bolt effect).",
    )
    yield Card(
        "rectification",
        "What does audio rectification sound like from SSB, from CW and from FM, and why?",
        "A junction in the audio gear detects the RF envelope. <b>SSB</b>: distorted, muffled speech. "
        "<b>CW</b>: on-and-off clicking or humming. <b>FM</b>: a constant envelope, so mostly a thump "
        "as you key up and down. The volume control doesn't change it.",
    )
    yield Card(
        "first-question",
        "What is the first question to ask about an interference complaint, and what do the answers point to?",
        "<b>When does it happen?</b> Every band: overload or audio rectification, fix the victim. One "
        "band, one channel: a harmonic or spurious emission, fix the transmitter. Near another station "
        "on your band: desense. A blend of other signals: intermodulation.",
    )


# ------------------------------------------------------------------ problem makers

# (band, operating frequency in kHz): typical HF operating frequencies.
HF = (("40 m", 7_125), ("20 m", 14_200), ("15 m", 21_200), ("10 m", 28_400))


def mhz(khz):
    """21_200 -> '21.2 MHz', 63_600 -> '63.6 MHz'."""
    return f"{F(khz, 1000).numerator / F(khz, 1000).denominator:g} MHz"


def make_harmonic(rng):
    band, f = rng.choice(HF)
    n = rng.choice((2, 3))
    h = n * f
    assert close(h // n, f) and h % f == 0
    word = {2: "second", 3: "third"}[n]
    return (
        f"You transmit on {mhz(f)} ({band}). Where does your {word} harmonic land?",
        f"A harmonic is a whole-number multiple: {n} × {mhz(f)} = <b>{mhz(h)}</b>.",
    )


def make_intermod(rng):
    f1 = rng.choice((152_480, 151_820, 153_200, 154_100))
    gap = rng.choice((3_120, 5_460, 6_220, 4_800))
    f2 = f1 + gap
    im = 2 * f1 - f2
    assert im == f1 - (f2 - f1)  # second check: one spacing below f1
    return (
        f"Two strong land-mobile signals on {mhz(f1)} and {mhz(f2)} reach a receiver. Where is the 2f₁ − f₂ product?",
        f"2 × {mhz(f1)} − {mhz(f2)} = <b>{mhz(im)}</b>: one spacing ({mhz(gap)}) below f₁.",
    )


def make_field(rng):
    p = rng.choice((25, 50, 100))
    d = rng.choice((10, 15, 20, 30))
    g = F(164, 100)  # half-wave dipole, 2.15 dBi
    e = math.sqrt(30 * p * float(g)) / d
    # second check: scale the article's 100 W figure (70.1 V/m at 1 m) by √(P/100)
    assert close(e, 70.14 * math.sqrt(p / 100) / d) or abs(e - 70.14 * math.sqrt(p / 100) / d) < 0.01
    return (
        f"About what field strength does {p} W into a half-wave dipole (G = 1.64) give {d} m away? Use E ≈ √(30PG) ÷ d.",
        f"√(30 × {p} × 1.64) = √{30 * p * 1.64:,.0f} ≈ {math.sqrt(30 * p * float(g)):.1f}; "
        f"÷ {d} m ≈ <b>{e:.1f} V/m</b>.",
    )


# 11 concept cards + 3 problems = 14 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (
    ("harmonic", 1, make_harmonic),
    ("intermod", 1, make_intermod),
    ("field", 1, make_field),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
