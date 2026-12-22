"""Flashcards for docs/what_you_may_transmit.md.

Concept cards: the facts the article quotes from RBR-4 Issue 3 (July 2022): the
30 MHz line, Schedule I bandwidths, section 10 power limits, the technical rules of
section 11 and identification under section 9. Re-check them against RBR-4 whenever
the article is re-verified. The problem card is the article's band-edge arithmetic
for an SSB signal, in exact kHz.

Learning cards in the site's words, never ISED bank questions.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="what_you_may_transmit",
    title="What You May Transmit",
    topic="Getting Licensed",
    summary="RBR-4's bands, bandwidths, power limits, and technical rules, and when and how to identify.",
    status="published",
)


def concept_cards():
    yield Card(
        "four-questions",
        "Which four questions about a transmission does RBR-4 answer?",
        "<b>Where</b> (the bands), <b>how wide</b> (bandwidth), <b>how strong</b> (power) and <b>who</b> (identification).",
    )
    yield Card(
        "30-mhz",
        "Which bands may a Basic-only operator use?",
        "Every amateur band <b>above 30 MHz</b>. Below it needs Basic plus Honours, Morse code or Advanced.",
    )
    yield Card(
        "bandwidth",
        "What is the maximum bandwidth on most HF bands, on 30 m, and on 2 m?",
        "Measured 26 dB down: <b>6 kHz</b> on most HF bands, <b>1 kHz</b> on 30 m (no SSB voice), <b>30 kHz</b> on 6 m "
        "and 2 m.",
    )
    yield Card(
        "power-basic",
        "What are a Basic holder's power limits?",
        "<b>250 W DC input</b> to the final stage, or as output <b>560 W PEP</b> for SSB or <b>190 W carrier</b> for "
        "other emissions. Advanced: 1,000 W, 2,250 W PEP, 750 W. Use the minimum power that works.",
    )
    yield Card(
        "whole-signal",
        "Near a band edge, what has to be inside the band?",
        "The <b>whole signal</b>, not just the dial frequency: USB spreads about 2.8 kHz above the dial, LSB below.",
    )
    yield Card(
        "technical",
        "What technical rules does RBR-4 add?",
        "Unmodulated carriers below 30 MHz only for <b>brief tests</b>; AM at most <b>100%</b> modulation; a way "
        "to <b>measure your frequency</b> and to indicate or prevent overmodulation.",
    )
    yield Card(
        "identify",
        "When and how must a station identify?",
        "With its own call sign, in <b>English or French</b>, at the <b>start and end</b> of each exchange and at "
        "intervals of <b>no more than 30 minutes</b>. Test transmissions too.",
    )


def make_edge(rng):
    edge, side = rng.choice(((14_350, "upper"), (21_450, "upper"), (7_000, "lower"), (3_500, "lower")))
    width = F(28, 10)
    offset = rng.choice((F(1), F(2), F(3), F(5)))
    if side == "upper":
        dial = edge - offset
        top = dial + width
        fits = top <= edge
        ans = (f"USB spreads about 2.8 kHz up: {float(dial):,.0f} + 2.8 = {float(top):,.1f} kHz. "
               f"{'<b>Inside</b>' if fits else '<b>Outside</b>'} the {edge:,} kHz edge.")
        mode = "USB"
    else:
        dial = edge + offset
        bottom = dial - width
        fits = bottom >= edge
        ans = (f"LSB spreads about 2.8 kHz down: {float(dial):,.0f} − 2.8 = {float(bottom):,.1f} kHz. "
               f"{'<b>Inside</b>' if fits else '<b>Outside</b>'} the {edge:,} kHz edge.")
        mode = "LSB"
    assert fits == (offset >= width)
    return (
        f"Your radio is on {mode} at {float(dial):,.0f} kHz; the band edge is {edge:,} kHz. Is the whole signal in the band?",
        ans,
    )


# 7 concept cards + 1 problem = 8 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("band-edge", 1, make_edge),)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
