"""Flashcards for docs/ground_and_line_of_sight.md.

Concept cards follow the article: the three paths, ground wave, line of sight and the
radio horizon, the troposphere's bending, ducting and scatter, and multipath. The
calculation it teaches is the 4/3-Earth radio horizon, 4.12 (√h₁ + √h₂) km; heights
are chosen as perfect squares so the roots are exact, and checked a second way as the
sum of each antenna's own horizon.

Learning cards in the site's words, never ISED bank questions.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, variants

ARTICLE = Article(
    slug="ground_and_line_of_sight",
    title="Ground Wave and Line of Sight",
    topic="Propagation",
    summary="Ground wave on the low bands, the VHF radio horizon, tropospheric bending, ducting and scatter, and multipath fading.",
    status="published",
)


def concept_cards():
    yield Card(
        "paths",
        "What are the three ways a signal gets from one station to another?",
        "<b>Ground wave</b> along the surface, <b>line of sight</b> in a straight line, and <b>sky wave</b> "
        "returned by the ionosphere.",
    )
    yield Card(
        "ground-wave",
        "Which bands give the longest ground-wave range, and why?",
        "The <b>lowest</b>: ground-wave loss rises with frequency, so 160 m reaches farthest, about 200 km by "
        "day on the lower HF bands.",
    )
    yield Card(
        "height",
        "For a VHF or UHF line-of-sight path, what extends range most: power or height?",
        "<b>Height.</b> The radio horizon grows with the square roots of both antenna heights; more power "
        "can't get a signal past the horizon.",
    )
    yield Card(
        "refraction",
        "Why does the VHF radio horizon reach beyond the visible horizon?",
        "<b>Normal refraction in the troposphere</b> bends the waves slightly downward, following the "
        "Earth's curve a little.",
    )
    yield Card(
        "ducting",
        "What causes tropospheric ducting, and what does it do?",
        "A <b>temperature inversion</b>, warm air over cooler air, traps VHF and UHF signals and carries "
        "them far beyond the normal horizon.",
    )
    yield Card(
        "multipath",
        "Why can moving a handheld less than a metre make a signal vanish?",
        "<b>Multipath</b>: signals arriving by different paths add and cancel, leaving nulls about every "
        "half wavelength. It also causes fading and phase-shift distortion.",
    )


def make_horizon(rng):
    h1, h2 = rng.choice(((4, 25), (9, 36), (1, 16), (16, 49), (4, 100)))
    r1, r2 = int(h1 ** 0.5), int(h2 ** 0.5)
    assert r1 * r1 == h1 and r2 * r2 == h2
    d = F(412, 100) * (r1 + r2)
    assert close(float(d), float(F(412, 100) * r1 + F(412, 100) * r2))
    return (
        f"Estimate the radio horizon between antennas {h1} m and {h2} m up.",
        f"4.12 × (√{h1} + √{h2}) = 4.12 × ({r1} + {r2}) ≈ <b>{float(d):.1f} km</b>.",
    )


# 6 concept cards + 1 problem = 7 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("horizon", 1, make_horizon),)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
