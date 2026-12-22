"""Flashcards for docs/resonance.md.

Concept cards follow the article: the resonance condition, retuning, series and
parallel behaviour, bandwidth and Q, and traps. Problem cards compute the resonant
frequency f = 1 ÷ 2π√(LC) with HF-range parts like the article's 10 µH / 50 pF
example, checked by confirming X_L = X_C there, and the retuning rule (four times
the C halves the frequency).

Learning cards in the site's words, never ISED bank questions.
"""

import math

from exploring_toolkit.anki import Article, Card, close, variants

ARTICLE = Article(
    slug="resonance",
    title="Resonance and Tuned Circuits",
    topic="Radio Fundamentals",
    summary="Resonance where the reactances cancel, series and parallel tuned circuits, bandwidth and Q, and traps.",
    status="published",
)


def concept_cards():
    yield Card(
        "condition",
        "What defines resonance in a circuit with an inductor and a capacitor?",
        "<b>X<sub>L</sub> = X<sub>C</sub></b>: the two reactances are equal and opposite, so they cancel. "
        "f = 1 ÷ 2π√(LC).",
    )
    yield Card(
        "series",
        "What does a series tuned circuit do at resonance?",
        "Its impedance is at its <b>lowest</b> (just the resistance), so current is at its greatest: it "
        "<b>passes</b> the resonant frequency.",
    )
    yield Card(
        "parallel",
        "What does a parallel tuned circuit do at resonance?",
        "Its impedance is at its <b>highest</b>: a tank that blocks the resonant frequency, which is how a "
        "trap or a filter uses it.",
    )
    yield Card(
        "resistance",
        "Does adding resistance change a tuned circuit's resonant frequency?",
        "<b>No.</b> Resistance isn't in the formula. It lowers the Q and <b>widens the bandwidth</b>.",
    )
    yield Card(
        "q",
        "What is a circuit's Q, and what does it set?",
        "Its quality factor: for a series circuit, the <b>reactance at resonance ÷ the resistance</b>. "
        "Higher Q, narrower bandwidth (bandwidth ≈ f ÷ Q).",
    )
    yield Card(
        "trap",
        "What is an antenna trap, and why does it work?",
        "A <b>coil and capacitor in parallel</b>. At its resonant frequency its impedance is very high, "
        "so it cuts off the wire beyond it.",
    )


def make_resonant(rng):
    L = rng.choice((2.2e-6, 4.7e-6, 10e-6))
    C = rng.choice((22e-12, 50e-12, 100e-12, 200e-12))
    f = 1 / (2 * math.pi * math.sqrt(L * C))
    assert close(2 * math.pi * f * L, 1 / (2 * math.pi * f * C))  # X_L = X_C at f
    return (
        f"What is the resonant frequency of a {L * 1e6:g} µH coil with a {C * 1e12:g} pF capacitor?",
        f"f = 1 ÷ 2π√(LC) = 1 ÷ 2π√({L * 1e6:g} × 10⁻⁶ × {C * 1e12:g} × 10⁻¹²) ≈ <b>{f / 1e6:.2f} MHz</b>. "
        f"There, each reactance is about {2 * math.pi * f * L:,.0f} Ω.",
    )


def make_retune(rng):
    f0 = rng.choice((3.56, 7.12, 14.2))
    k = rng.choice((4, 0.25))
    f1 = f0 / math.sqrt(k)
    assert close(f1 * f1 * k, f0 * f0)
    change = "four times the capacitance" if k == 4 else "a quarter of the capacitance"
    return (
        f"A tuned circuit resonates at {f0:g} MHz. With the same coil and {change}, where does it resonate?",
        f"C is under a square root, so {change} {'halves' if k == 4 else 'doubles'} the frequency: "
        f"<b>{f1:.2f} MHz</b>.",
    )


# 6 concept cards + 2 problems = 8 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("resonant", 1, make_resonant), ("retune", 1, make_retune))


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
