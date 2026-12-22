"""Flashcards for docs/dipoles_and_verticals.md.

Concept cards follow the article: length sets frequency, the dipole's pattern and
impedance, height and takeoff angle, polarization, verticals and their radials,
loading coils, and multi-band designs. Problem cards: the article's length rules
(143 ÷ f and 71.3 ÷ f, exact fractions, checked by multiplying back) and the
perfect-ground takeoff angle sin θ = λ ÷ 4h.

Learning cards in the site's words, never ISED bank questions.
"""

import math
from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, variants

ARTICLE = Article(
    slug="dipoles_and_verticals",
    title="Dipoles and Verticals",
    topic="Antennas & Feedlines",
    summary="Antenna length and frequency, the dipole's pattern and takeoff angle, polarization, verticals and radials, loading coils, and multi-band antennas.",
    status="published",
)


def concept_cards():
    yield Card(
        "retune",
        "Your dipole resonates too high in the band. How do you bring it down?",
        "Make it <b>longer</b>, or add a <b>series coil</b>: more length or more inductance, lower frequency. "
        "Shorter moves it up.",
    )
    yield Card(
        "pattern",
        "What does a half-wave dipole's pattern look like, and which way does a north–south dipole radiate?",
        "A <b>torus</b> around the wire: strongest <b>broadside</b>, nearly nothing off the ends. A north–south "
        "wire radiates mostly <b>east and west</b>. About 73 Ω in free space; 2.15 dBi.",
    )
    yield Card(
        "takeoff",
        "What sets a horizontal dipole's takeoff angle?",
        "Its <b>height in wavelengths</b>: the ground reflection shapes lobes, and the lowest peaks at "
        "sin θ = λ ÷ 4h. A quarter wave up sends energy straight up (NVIS); higher means lower angles and "
        "longer hops.",
    )
    yield Card(
        "polarization",
        "What decides an antenna's polarization, and when does it matter?",
        "The orientation of the <b>electric field</b>, which lies along the element: horizontal element, "
        "horizontal polarization. On <b>VHF/UHF</b> transmit and receive should match; on HF the ionosphere "
        "scrambles it.",
    )
    yield Card(
        "radials",
        "What do a ground plane's radials do, and why droop them?",
        "They complete the antenna. With horizontal radials the feed point is about <b>36 Ω</b>; drooping "
        "them brings it close to <b>50 Ω</b>. Radials on the ground at a vertical's base cut ground losses.",
    )
    yield Card(
        "loading-coil",
        "Why does an HF mobile whip need a loading coil?",
        "It's much shorter than a quarter wave, so it shows <b>capacitive reactance</b>; the coil adds "
        "inductance to tune it out. That makes it resonant, not as efficient as full size.",
    )
    yield Card(
        "multiband",
        "What are the trade-offs of trap dipoles, end-fed half-waves and random wires?",
        "<b>Traps</b>: several bands, but may radiate harmonics more readily. <b>EFHW</b>: several bands from "
        "one feed via a transformer. <b>Random wire</b>: easy, but the station wiring becomes part of the "
        "antenna, bringing RF into the shack.",
    )


def make_length(rng):
    kind = rng.choice(("half", "quarter"))
    f = rng.choice((F(3_750, 1000), F(7_150, 1000), F(14_200, 1000), F(21_200, 1000), F(28_150, 1000), F(146)))
    k = F(143) if kind == "half" else F(713, 10)
    length = k / f
    assert close(float(length * f), float(k))
    name = "half-wave dipole" if kind == "half" else "quarter-wave vertical"
    shown = f"{float(length):.2f} m" if length >= 1 else f"{float(length) * 100:.0f} cm"
    return (
        f"About how long is a {name} for {float(f):g} MHz?",
        f"{float(k):g} ÷ {float(f):g} ≈ <b>{shown}</b>. Cut a little long and trim.",
    )


def make_takeoff(rng):
    band, lam = rng.choice((("20 m", F(2113, 100)), ("15 m", F(1415, 100)), ("10 m", F(1056, 100))))
    h = rng.choice((F(106, 10), F(15)))
    s = lam / (4 * h)
    if s > 1:
        return make_takeoff(rng)
    theta = math.degrees(math.asin(float(s)))
    assert close(math.sin(math.radians(theta)) * 4 * float(h), float(lam))
    return (
        f"A dipole is {float(h):g} m up. Over perfect ground, where does its lowest lobe peak on {band} (λ = {float(lam):g} m)?",
        f"sin θ = λ ÷ 4h = {float(lam):g} ÷ {float(4 * h):g} = {float(s):.2f}, so θ ≈ <b>{theta:.1f}°</b>.",
    )


# 7 concept cards + 2 problems = 9 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("length", 1, make_length), ("takeoff", 1, make_takeoff))


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
