"""Flashcards for feeds_and_speeds.md (Materials and Cutting).

Concept cards: spindle speed and feed rate, chip load and its formula, raising RPM alone, the floor and the
ceiling, chips not dust, burning, charts per bit series, the depth rule, and the levers on a slow machine.
Problem cards are generated: a feed rate from a chart's chip load, a chip load from settings, and the
depth reduction.
"""

from fractions import Fraction

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="feeds_and_speeds",
    title="Feeds and Speeds",
    topic="Materials and Cutting",
    summary=(
        "Chip load, the bite each flute takes, and its formula; why too thin a chip rubs and burns and too thick "
        "a chip overloads the bit; and working out a feed rate from a bit maker's chart."
    ),
    status="published",
)

INCH = Fraction(254, 10)


def mm(x: Fraction, places: int = 3) -> str:
    return f"{float(x):,.{places}f}"


def concept_cards():
    yield Card(
        "two-settings",
        "What are spindle speed and feed rate, and where do they appear in G-code?",
        "<b>Spindle speed</b>: how fast the bit turns, in RPM, the <code>S</code> word (<code>M3 S16000</code>). "
        "<b>Feed rate</b>: how fast it travels through the stock, the <code>F</code> word on a <code>G1</code>.",
    )
    yield Card(
        "chip-load",
        "What is chip load, and how is it calculated?",
        "The <b>thickness each cutting edge takes per revolution</b>: how far the bit advances between one flute "
        "and the next. <b>chip load = feed rate ÷ (RPM × flutes)</b>.",
    )
    yield Card(
        "rpm-alone",
        "What happens to the chip if you raise the RPM but not the feed rate?",
        "It gets <b>thinner</b>: the same advance is shared among more flute passes. Speed and feed have to move "
        "together to keep the chip the same.",
    )
    yield Card(
        "floor",
        "What goes wrong when the chip load is too small?",
        "The edge <b>rubs instead of cutting</b>. Much of the heat of cutting should leave in the chips; a chip "
        "that thin can't carry it, so the bit dulls, the wood burns, and dust can smoulder.",
    )
    yield Card(
        "ceiling",
        "What goes wrong when the chip load is too large?",
        "Each edge is <b>overloaded</b>: a rough surface first, then the bit bends, the machine chatters, and "
        "eventually the bit breaks.",
    )
    yield Card(
        "burning",
        "A cut is burning. What is the usual fix?",
        "Usually <b>feed faster</b>, not slower: burning is a sign of rubbing, a chip too thin to carry the heat "
        "away. The shop rule is chips, not dust.",
    )
    yield Card(
        "chart",
        "Where does the chip load to aim for come from?",
        "The <b>bit maker's chart for that bit series</b>, by diameter and material. Series differ a lot: Amana's "
        "1/8-inch compression chart lists about a third of its spiral plunge chart's chip load in wood.",
    )
    yield Card(
        "depth-rule",
        "How do bit makers adjust chip load for deeper cuts?",
        "Charts assume a depth of cut <b>no more than the bit's diameter</b>. At twice the diameter, reduce by "
        "<b>25%</b>; at three times, by <b>50%</b> (Amana and Freud).",
    )
    yield Card(
        "levers",
        "A machine can't cut cleanly at the chart's feed rate, and the spindle is already at its slowest. What "
        "keeps the chip in the window?",
        "<b>Fewer flutes</b>: a one-flute bit doubles the chip at the same feed. <b>Shallower passes</b>: less "
        "force without thinning the chip. Slowing the feed just thins it.",
    )
    yield Card(
        "dwp611",
        "What spindle speeds does a DeWalt DWP611 run at?",
        "About <b>16,000 RPM at dial 1 to 27,000 RPM at dial 6</b>, set by hand. It can't run slower than about "
        "16,000, so small bits usually start at dial 1.",
    )


def make_feed(rng):
    rpm = rng.choice((16000, 18200, 20400))
    flutes = rng.choice((1, 2))
    thou = rng.choice((3, 4, 5))
    chip = Fraction(thou, 1000) * INCH
    feed = rpm * flutes * chip
    assert feed / (rpm * flutes) == chip
    return (
        f"A {flutes}-flute bit, {rpm:,} RPM, and a chart chip load of 0.00{thou} inch ({mm(chip, 4)} mm). What feed rate?",
        f"feed = RPM × flutes × chip load = {rpm:,} × {flutes} × {mm(chip, 4)} mm = <b>{float(feed):,.0f} mm a minute</b>.",
    )


def make_chip(rng):
    rpm = rng.choice((16000, 18200))
    flutes = rng.choice((1, 2))
    feed = rng.choice((800, 1000, 1500, 2500, 3000))
    chip = Fraction(feed, rpm * flutes)
    assert chip * rpm * flutes == feed
    low, high = Fraction(3, 1000) * INCH, Fraction(5, 1000) * INCH
    verdict = ("below the 0.076 mm floor: it rubs" if chip < low else
               "inside the 0.076 to 0.127 mm window" if chip <= high else "above the 0.127 mm ceiling")
    return (
        f"A {flutes}-flute 1/8-inch spiral at {rpm:,} RPM and {feed:,} mm a minute. What is the chip load, and is it in "
        f"Amana's 0.076 to 0.127 mm range for wood?",
        f"chip load = {feed:,} ÷ ({rpm:,} × {flutes}) = <b>{mm(chip)} mm</b>, {verdict}.",
    )


def make_depth(rng):
    times, cut = rng.choice(((2, Fraction(3, 4)), (3, Fraction(1, 2))))
    thou = rng.choice((3, 4, 5))
    chip = Fraction(thou, 1000) * INCH
    new = chip * cut
    feed = 16000 * 2 * new
    return (
        f"A chart gives 0.00{thou} inch ({mm(chip, 4)} mm) for a 2-flute bit. You'll cut {times} times the bit's "
        f"diameter deep in one pass at 16,000 RPM. What chip load and feed rate?",
        f"At {times} × diameter, reduce by {100 - int(cut * 100)}%: {mm(chip, 4)} × {float(cut):g} = "
        f"<b>{mm(new, 5)} mm</b>, so feed = 16,000 × 2 × {mm(new, 5)} = <b>{float(feed):,.0f} mm a minute</b>.",
    )


# 10 concept cards + 3 problems = 13 cards.
PROBLEMS = (
    ("feed-from-chip", 1, make_feed),
    ("chip-from-feed", 1, make_chip),
    ("depth-reduction", 1, make_depth),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
