"""Flashcards for docs/antennas_and_neighbours.md.

Concept cards: the rules the article cites to CPC-2-0-03 Issue 6, Safety Code 6
(2015) and EMCAB-2 Issue 1. Re-check against those sources whenever the article is
re-verified (CPC-2-0-03 has proposed changes pending, DGSO-001-26). The problem card
is ISED's default consultation radius, three times the antenna height.

Learning cards in the site's words, never ISED bank questions.
"""

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="antennas_and_neighbours",
    title="Antennas and Neighbours",
    topic="Getting Licensed",
    summary="Federal authority over antennas and local consultation under CPC-2-0-03, Safety Code 6 exposure limits, and EMCAB-2 interference criteria.",
    status="published",
)


def concept_cards():
    yield Card(
        "authority",
        "Who has authority over amateur antenna installations in Canada?",
        "The <b>Minister of Innovation, Science and Industry</b>, not the town. RBR-4 s. 12 requires amateurs to "
        "follow <b>CPC-2-0-03</b>, which still makes you consult the land-use authority.",
    )
    yield Card(
        "exclusions",
        "Which antenna projects are excluded from consultation under CPC-2-0-03?",
        "A new system <b>under 15 m</b>; a cumulative rise of <b>25% or less</b>; a <b>temporary</b> one for up to "
        "three months; and maintenance. General requirements still apply.",
    )
    yield Card(
        "default-process",
        "What is ISED's default public consultation, for a municipality with no process of its own?",
        "Notify everyone within <b>three times the antenna height</b>, allow <b>30 days</b> for written comments, "
        "and respond in writing to reasonable and relevant concerns.",
    )
    yield Card(
        "disputes",
        "Which concerns count in a consultation, and who settles an impasse?",
        "<b>Reasonable and relevant</b> ones; property values don't count. At an impasse, <b>ISED decides</b>.",
    )
    yield Card(
        "sc6",
        "What does Safety Code 6 cover, and where are its limits lowest?",
        "Health Canada's RF exposure limits from 3 kHz to 300 GHz, for controlled and uncontrolled "
        "environments. The lowest are <b>48–300 MHz</b>, where an adult body is close to resonance (Safety Code 6 "
        "doesn't state a reason; the bank says the body absorbs most there). <b>No transmitter is exempt.</b>",
    )
    yield Card(
        "emcab2",
        "What field strengths does EMCAB-2 use, and what do they decide?",
        "<b>1.83 V/m</b> for receivers and associated equipment, <b>3.16 V/m</b> for radio-sensitive equipment, "
        "measured on the affected premises. Above: your transmission is the cause. Below: their equipment's "
        "lack of immunity.",
    )


def make_radius(rng):
    h = rng.choice((18, 20, 25, 30))
    r = 3 * h
    assert r // 3 == h
    return (
        f"Under ISED's default process, how far out must you notify people about a {h} m tower?",
        f"Three times the height: 3 × {h} = <b>{r} m</b>. They get 30 days to comment in writing.",
    )


# 6 concept cards + 1 problem = 7 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("radius", 1, make_radius),)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
