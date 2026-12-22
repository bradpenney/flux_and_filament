"""Flashcards for docs/swr_and_matching.md.

Concept cards follow the article's two ideas (reflections and standing waves;
matching one impedance to another). Problem cards are its two calculations: SWR for a
purely resistive load (larger ÷ smaller) with the reflected fraction
((SWR − 1) ÷ (SWR + 1))², exact in fractions and checked from the reflection
coefficient (Z − 50) ÷ (Z + 50); and a transformation ratio.

Learning cards in the site's words, never ISED bank questions.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="swr_and_matching",
    title="SWR and Matching",
    topic="Antennas & Feedlines",
    summary="Reflections and standing waves, reading an SWR meter, why line loss flatters the reading, tuners, and transformers.",
    status="published",
)


def concept_cards():
    yield Card(
        "standing",
        "What makes standing waves on a feedline, and what is SWR?",
        "A <b>mismatch</b> reflects power back down the line; the forward and reflected waves form a fixed "
        "pattern. SWR = V<sub>max</sub> ÷ V<sub>min</sub> along it.",
    )
    yield Card(
        "reflected",
        "What fraction of power do 1.5:1, 2:1 and 3:1 reflect?",
        "((SWR − 1) ÷ (SWR + 1))²: <b>4%</b>, <b>11%</b> and <b>25%</b>. Below 1.5:1 is a fairly good match.",
    )
    yield Card(
        "flatter",
        "Why does a lossy feedline make the SWR in the shack look better than it is?",
        "The reflected energy is <b>attenuated on its way back</b>, so the meter sees less of it. The "
        "mismatch at the antenna is unchanged.",
    )
    yield Card(
        "erratic",
        "An SWR reading jumps around as the wind blows. What's the likely cause?",
        "An <b>intermittent connection</b> in the antenna system.",
    )
    yield Card(
        "max-power",
        "For purely resistive source and load, what load delivers the most power?",
        "A load <b>equal to the source impedance</b>, which is why the antenna system is matched to the "
        "transmitter's 50 Ω.",
    )
    yield Card(
        "tuner",
        "How does an antenna tuner match, and where does it work best?",
        "It adds <b>inductive or capacitive reactance</b> to make the system look like 50 Ω. At the "
        "<b>feed point</b> it's best: the whole feedline then runs matched, with less loss. A tuner beside "
        "the radio leaves the line mismatched.",
    )
    yield Card(
        "transformer",
        "What does a matching transformer do that a tuner doesn't?",
        "It changes impedance by a fixed ratio <b>over a wide bandwidth</b>, with no adjustment.",
    )


def make_swr(rng):
    z = rng.choice((25, 75, 100, 150))
    swr = max(F(z), F(50)) / min(F(z), F(50))
    refl = ((swr - 1) / (swr + 1)) ** 2
    gamma = (F(z) - 50) / (F(z) + 50)
    assert refl == gamma ** 2
    zs = f"{float(z):.1f}".rstrip("0").rstrip(".")
    return (
        f"A purely resistive {zs} Ω antenna is fed with 50 Ω coax. What's the SWR, and what share of the power is reflected?",
        f"Larger ÷ smaller = <b>{float(swr):g}:1</b>; (({float(swr):g} − 1) ÷ ({float(swr):g} + 1))² = "
        f"{refl.numerator}/{refl.denominator} ≈ <b>{float(refl) * 100:.0f}%</b>.",
    )


def make_ratio(rng):
    z = rng.choice((200, 300, 450))
    r = F(z, 50)
    assert r * 50 == z
    return (
        f"A 50 Ω line feeds an antenna of about {z} Ω. What transformation ratio is needed?",
        f"{z} ÷ 50 = <b>{r}:1</b>.",
    )


# 7 concept cards + 2 problems = 9 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("swr", 1, make_swr), ("ratio", 1, make_ratio))


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
