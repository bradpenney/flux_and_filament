"""Flashcards for vhf_uhf_antennas.md.

Concept cards follow the article: VHF/UHF antenna size, polarization, the ARRL ground plane, the
WB2HOL tape-measure Yagi's hairpin and rear notch, and reading an SWR dip. The problem card is the
trimming rule, new length = old length x measured / wanted frequency, in exact fractions checked
by multiplying back.

Learning cards in the site's words, never ISED bank questions.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, variants

ARTICLE = Article(
    slug="vhf_uhf_antennas",
    title="VHF and UHF Antennas to Build",
    topic="Antennas & Feedlines",
    summary="A quarter-wave ground plane and a tape-measure Yagi for 2 m, polarization on VHF, and trimming by SWR.",
    status="published",
)


def concept_cards():
    yield Card(
        "size",
        "About how long is a quarter-wave vertical for 2 m, and for 70 cm?",
        "71.3 ÷ f: about <b>49 cm</b> at 146 MHz and about <b>16 cm</b> at 445 MHz. A first cut, then measure and trim.",
    )
    yield Card(
        "polarization",
        "Why does polarization matter more on VHF and UHF than on HF?",
        "VHF and UHF travel by <b>line of sight</b> and keep their polarization; on HF the <b>ionosphere changes it</b>. "
        "FM and repeater stations are vertical, so use a vertical antenna.",
    )
    yield Card(
        "groundplane",
        "What is the ARRL's simple 2 m ground plane, and why are its radials bent down 45°?",
        "An SO-239 connector, a 49.1 cm vertical on the centre pin, and four 47.5 cm radials on the mounting holes. "
        "Sloping the radials down brings the feed point from about 36 Ω <b>close to 50 Ω</b>.",
    )
    yield Card(
        "hairpin",
        "What does the hairpin across the tape-measure Yagi's feed points do?",
        "Its <b>inductance cancels the capacitive reactance</b> at the feed point, matching the antenna to the coax.",
    )
    yield Card(
        "notch",
        "What did WB2HOL trade in designing the tape-measure Yagi, and why?",
        "Some forward gain for a <b>very deep notch toward the rear</b> (over 50 dB front to back), "
        "which marks a hidden transmitter's bearing.",
    )
    yield Card(
        "dip",
        "An antenna's SWR dip is below the band. Is it too long or too short?",
        "<b>Too long</b>: a longer antenna resonates lower. Shorten it a little at a time.",
    )


def make_trim(rng):
    old = rng.choice((F(50), F(51), F(52), F(49)))
    measured = rng.choice((F(141), F(142), F(143), F(150), F(151)))
    wanted = F(146)
    new = old * measured / wanted
    assert close(float(new * wanted / measured), float(old))
    way = "too long; shorten it" if measured < wanted else "too short; lengthen it"
    return (
        f"A {float(old):g} cm vertical has its SWR dip at {float(measured):g} MHz. "
        f"How long should it be for {float(wanted):g} MHz?",
        f"It's {way}. {float(old):g} × {float(measured):g} ÷ {float(wanted):g} ≈ <b>{float(new):.1f} cm</b>.",
    )


# 6 concept cards + 1 problem = 7 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("trim", 1, make_trim),)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
