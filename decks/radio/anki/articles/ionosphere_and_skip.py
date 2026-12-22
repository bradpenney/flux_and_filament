"""Flashcards for docs/ionosphere_and_skip.md.

Concept cards follow the article's two ideas (the sun builds the ionosphere;
frequency, angle and skip). The arithmetic it teaches is counting hops from the
typical hop lengths, about 2,000 km for E and 4,000 km for F2, done in whole numbers
and checked by multiplying back.

Learning cards in the site's words, never ISED bank questions.
"""

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="ionosphere_and_skip",
    title="The Ionosphere and Skip",
    topic="Propagation",
    summary="The D, E, and F regions, day and night on the low bands, skip and hop distances, NVIS, the critical frequency and MUF, and HF fading.",
    status="published",
)


def concept_cards():
    yield Card(
        "formation",
        "What forms the ionosphere, and when is it most ionized?",
        "Solar <b>ultraviolet and X-rays</b> ionizing the upper atmosphere, about 80–600 km up. Most at "
        "<b>midday</b>, least just <b>before dawn</b>.",
    )
    yield Card(
        "d-region",
        "What does the D region do, and why are 160 m and 80 m short-range by day?",
        "It's the lowest region and it <b>absorbs</b> rather than returns, hardest at low frequencies. It "
        "disappears at night, which is when the low bands open up.",
    )
    yield Card(
        "f-region",
        "Which region gives the longest hops, and what happens to F by day?",
        "<b>F2</b>, the highest. By day F splits into F1 and F2; E sits below them.",
    )
    yield Card(
        "skip-zone",
        "What is the skip zone?",
        "The gap where nothing is heard: <b>too far for the ground wave, too close for the first sky "
        "wave</b> to come down.",
    )
    yield Card(
        "angle",
        "How do the radiation angle and the region's height change the skip distance?",
        "A <b>lower angle</b> lengthens the hop, and so does a <b>higher region</b>. Low-angle antennas are "
        "prized for distance.",
    )
    yield Card(
        "nvis",
        "What is NVIS, and what is it good for?",
        "Near vertical incidence sky wave: a low horizontal antenna on 80 m or 40 m sends energy almost "
        "straight up and it comes down all around, giving <b>medium-range coverage in rough terrain</b>.",
    )
    yield Card(
        "muf",
        "What are the critical frequency, the MUF and the optimum working frequency?",
        "Critical frequency: the highest returned when sent <b>straight up</b>. MUF: the highest that reaches "
        "a given <b>destination</b>, possible because oblique waves bend back above the critical frequency. "
        "Optimum working frequency: <b>slightly below</b> the MUF.",
    )


def make_hops(rng):
    region, per = rng.choice((("F2", 4_000), ("E", 2_000)))
    d = rng.choice((6_000, 9_000, 12_000, 15_000)) if region == "F2" else rng.choice((3_000, 5_000, 7_000))
    hops = -(-d // per)
    assert (hops - 1) * per < d <= hops * per
    return (
        f"At about {per:,} km per {region} hop, how many hops does a {d:,} km path need?",
        f"{d:,} ÷ {per:,} = {d / per:g}, so <b>{hops} hops</b>, with an Earth reflection between each.",
    )


# 7 concept cards + 1 problem = 8 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("hops", 1, make_hops),)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
