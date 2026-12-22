"""Flashcards for docs/reactance_and_impedance.md.

Concept cards follow the article: reactance in ohms, the two formulas and which way
each moves with frequency, chokes and bypass capacitors, and impedance as the total.
Problem cards compute X_L = 2πfL, X_C = 1 ÷ 2πfC and Z = √(R² + X²) with values in
the article's RF range, each checked a second way.

Learning cards in the site's words, never ISED bank questions.
"""

import math

from exploring_toolkit.anki import Article, Card, close, variants

ARTICLE = Article(
    slug="reactance_and_impedance",
    title="Reactance and Impedance",
    topic="Radio Fundamentals",
    summary="Reactance in ohms, why inductors resist RF and capacitors pass it, chokes and bypass capacitors, and impedance.",
    status="published",
)


def concept_cards():
    yield Card(
        "reactance",
        "What is reactance, and how is it different from resistance?",
        "A <b>frequency-dependent opposition to AC</b>, measured in ohms. It stores energy and returns "
        "it each cycle, so unlike resistance it <b>wastes none</b>.",
    )
    yield Card(
        "xl",
        "How does an inductor's reactance depend on frequency?",
        "X<sub>L</sub> = 2πfL: it <b>rises with frequency</b>. A coil passes DC and audio and resists RF.",
    )
    yield Card(
        "xc",
        "How does a capacitor's reactance depend on frequency?",
        "X<sub>C</sub> = 1 ÷ 2πfC: it <b>falls as frequency rises</b>. A capacitor blocks DC and passes RF.",
    )
    yield Card(
        "choke-bypass",
        "How do a series choke and a bypass capacitor each get rid of RF on an audio line?",
        "The <b>choke</b> in series is a high reactance to RF, so it blocks it. The <b>bypass capacitor</b> "
        "to ground is a low reactance to RF, so it shunts it away. Both have the opposite reactance at "
        "audio, so the audio is left alone.",
    )
    yield Card(
        "impedance",
        "What is impedance?",
        "The <b>total opposition to AC</b>, resistance and reactance together: Z = V ÷ I. They combine "
        "at right angles, as √(R² + X²), not by simple addition.",
    )


def make_xl(rng):
    f = rng.choice((3.5e6, 7.1e6, 14.2e6, 28.4e6))
    L = rng.choice((1e-6, 2.2e-6, 4.7e-6, 10e-6))
    x = 2 * math.pi * f * L
    assert close(x / (2 * math.pi * L), f)
    return (
        f"What is the reactance of a {L * 1e6:g} µH coil at {f / 1e6:g} MHz?",
        f"X<sub>L</sub> = 2πfL = 2π × {f / 1e6:g} × 10⁶ × {L * 1e6:g} × 10⁻⁶ ≈ <b>{x:,.0f} Ω</b>.",
    )


def make_xc(rng):
    f = rng.choice((3.5e6, 7.1e6, 14.2e6, 28.4e6))
    C = rng.choice((22e-12, 47e-12, 100e-12, 220e-12))
    x = 1 / (2 * math.pi * f * C)
    assert close(x * 2 * math.pi * f * C, 1)
    return (
        f"What is the reactance of a {C * 1e12:g} pF capacitor at {f / 1e6:g} MHz?",
        f"X<sub>C</sub> = 1 ÷ 2πfC = 1 ÷ (2π × {f / 1e6:g} × 10⁶ × {C * 1e12:g} × 10⁻¹²) ≈ <b>{x:,.0f} Ω</b>.",
    )


def make_z(rng):
    r, x, z = rng.choice(((30, 40, 50), (60, 80, 100), (5, 12, 13), (36, 15, 39), (48, 14, 50), (40, 30, 50)))
    assert r * r + x * x == z * z
    return (
        f"A circuit has {r} Ω of resistance in series with {x} Ω of reactance. What's its impedance?",
        f"Z = √({r}² + {x}²) = √{r * r + x * x:,} = <b>{z} Ω</b>, not {r + x} Ω: they combine at right angles.",
    )


# 5 concept cards + 3 problems = 8 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("xl", 1, make_xl), ("xc", 1, make_xc), ("impedance", 1, make_z))


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
