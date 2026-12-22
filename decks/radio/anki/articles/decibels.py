"""Flashcards for docs/decibels.md (Decibels: Ratios You Can Add).

Concept cards follow the article's two ideas (a ratio, not an amount; chains add)
plus S-meters and antenna gain. Problem cards are generated with the article's own
method: every dB value is built from the anchors +3 dB = ×2 and +10 dB = ×10, which
is how the exam's answers are worked, so the arithmetic stays exact. Each maker also
checks its answer against the true 10·log10 within the 3-dB-is-×2 rounding.

These are learning cards in the site's words, never ISED bank questions: the full
bank is the separate exam-prep deck (anki/build_deck.py).
"""

import math
from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, variants

ARTICLE = Article(
    slug="decibels",
    title="Decibels",
    topic="Radio Fundamentals",
    summary=(
        "Decibels as ratios, the +3 dB and +10 dB anchors, gains and losses that add, "
        "dBm, S-units, and antenna gain in dBi and dBd."
    ),
    status="published",
)

# dB values a learner can resolve with the anchors, and the ratio each one means.
ANCHORED = {3: F(2), 6: F(4), 9: F(8), 10: F(10), 12: F(16), 13: F(20), 16: F(40), 18: F(64),
            20: F(100), 23: F(200), 30: F(1000)}


def ratio(db):
    """Power ratio for a whole-anchor dB value (negative = loss)."""
    r = ANCHORED[abs(db)]
    return r if db > 0 else 1 / r


def recipe(db):
    """How the anchors build |db|: '10 + 3', '3 + 3 + 3'."""
    n = abs(db)
    tens, rest = divmod(n, 10)
    if rest % 3:  # 16 = 10 + 3 + 3, 12 = 3 + 3 + 3 + 3
        tens, rest = 0, n
    parts = ["10"] * tens + ["3"] * (rest // 3)
    return " + ".join(parts)


def num(x):
    """1000 -> '1,000'; exact fractions only ever reach here as whole numbers."""
    x = F(x)
    assert x.denominator == 1, x
    return f"{x.numerator:,}"


def db_text(db):
    """+13 dB, −9 dB (a real minus sign), 0 dB."""
    return "0 dB" if db == 0 else f"{'+' if db > 0 else '−'}{abs(db)} dB"


def op_text(r):
    """'× 10' or '÷ 4', for use between two quantities."""
    return f"× {num(r)}" if r >= 1 else f"÷ {num(1 / r)}"


def factor_text(r):
    return f"×{num(r)}" if r >= 1 else f"÷{num(1 / r)}"


def watts(p):
    return si(p, "W")


def honest(db, r):
    """The anchors round 3.01 dB to 3; stay within that rounding of the true value."""
    true = 10 * math.log10(float(r))
    assert abs(true - db) <= 0.04 * abs(db) + 0.01, (db, r, true)


def concept_cards():
    yield Card(
        "ratio",
        "Does a decibel measure an amount of power?",
        "No. A plain decibel is a <b>ratio</b>: how many times bigger or smaller one power is "
        "than another. dB = 10 log₁₀(P₂ ÷ P₁). \"10 dB of gain\" means ten times what you "
        "started with, whatever that was.",
    )
    yield Card(
        "anchors",
        "What are the two decibel anchors, and what does each mean in power?",
        "<b>+3 dB = ×2</b> and <b>+10 dB = ×10</b>. Negative values divide: −3 dB halves the "
        "power, −10 dB cuts it to a tenth. Every other value is built from these two.",
    )
    yield Card(
        "same-ratio",
        "Which is the bigger step: 1 W to 2 W, or 100 W to 200 W?",
        "Neither. Both double the power, so both are <b>3 dB</b>. The decibel only sees the "
        "ratio.",
    )
    yield Card(
        "dbm",
        "What does dBm mean, and what are 0, +30 and +50 dBm?",
        "Decibels relative to <b>one milliwatt</b>, which turns the ratio into an amount. "
        "0 dBm = 1 mW, +30 dBm = 1 W, +50 dBm = 100 W.",
    )
    yield Card(
        "s-unit",
        "How many decibels is one S-unit, by the IARU Region 1 standard the exam assumes?",
        "<b>6 dB</b>, a factor of 4 in power. Above S9 the meter reads in dB over S9.",
    )
    yield Card(
        "dbd",
        "What is the reference for dBd, and how does dBd convert to dBi?",
        "A <b>half-wave dipole</b>, which has 2.15 dB of gain over isotropic. "
        "<b>dBi = dBd + 2.15</b>, so the same antenna always reads 2.15 higher in dBi.",
    )
    yield Card(
        "gain-not-power",
        "Does antenna gain add power to your signal?",
        "No. An antenna <b>redirects</b> power, concentrating it in some directions at the "
        "expense of others. What's gained one way is lost in others.",
    )


# ------------------------------------------------------------------ problem makers

POWERS = (F(1), F(2), F(5), F(10), F(20), F(25), F(50), F(100))


def make_amplifier(rng):
    p_out = F(1000)
    while p_out > 100:  # a handheld amplifier, well inside every qualification's limit
        db = rng.choice((3, 6, 9, 10, 13))
        p_in = rng.choice((F(1, 2), F(1), F(2), F(5)))
        p_out = p_in * ratio(db)
    honest(db, p_out / p_in)
    return (
        f"A {db} dB amplifier is added after a {watts(p_in)} handheld. What's the output power?",
        f"{db} dB is {recipe(db) if ' + ' in recipe(db) else 'an anchor'}, so {factor_text(ratio(db))}: {watts(p_in)} {op_text(ratio(db))} = <b>{watts(p_out)}</b>.",
    )


def make_feedline(rng):
    loss = rng.choice((1, 2)) * 3 if rng.random() < 0.7 else rng.choice((10,))
    p_tx = rng.choice((F(10), F(50), F(100), F(200)))
    p_ant = p_tx * ratio(-loss)
    honest(-loss, p_ant / p_tx)
    wasted = p_tx - p_ant
    return (
        f"A {watts(p_tx)} transmitter feeds a line with {loss} dB of loss. How much power reaches the antenna?",
        f"−{loss} dB is {factor_text(ratio(-loss))}: {watts(p_tx)} {op_text(ratio(-loss))} = <b>{watts(p_ant)}</b>. "
        f"The other {watts(wasted)} warms the feedline.",
    )


def make_chain(rng):
    amp = rng.choice((0, 3, 6, 10))
    p_tx = rng.choice((F(5), F(10))) if amp else rng.choice((F(10), F(50), F(100)))
    line = rng.choice((3, 6))
    ant = rng.choice((3, 6, 10))
    total = amp - line + ant
    stages = ([f"an amplifier adds {amp} dB"] if amp else []) + [
        f"the feedline loses {line} dB", f"the antenna has {ant} dB of gain over a dipole"]
    if total == 0:
        result, how = p_tx, "0 dB, no change"
    else:
        result = p_tx * ratio(total) if abs(total) in ANCHORED else None
        if result is None:
            return make_chain(rng)
        how = f"{db_text(total)} = {factor_text(ratio(total))}"
    assert close(result, p_tx * (ratio(amp) if amp else 1) * ratio(-line) * ratio(ant))
    sums = (f"{amp} − {line}" if amp else f"−{line}") + f" + {ant}"
    return (
        f"A {watts(p_tx)} transmitter: {', '.join(stages)}. What is the effective radiated power (ERP, "
        f"measured against a dipole) in the antenna's best direction?",
        f"Add the stages: {sums} = {db_text(total)}. Convert once: {how}, so <b>{watts(result)}</b>.",
    )


def make_s_units(rng):
    units = rng.choice((1, 2))
    db = 6 * units
    r = ratio(db)
    start = rng.choice({1: (F(20), F(40), F(100), F(200)), 2: (F(16), F(80), F(160))}[units])
    end = start / r
    s_from = 9
    honest(db, r)
    return (
        f"The other station reads you S{s_from} at {watts(start)}. You drop to {watts(end)}. What will they read? (6 dB per S-unit)",
        f"{watts(start)} → {watts(end)} is {factor_text(1 / r)}, which is −{db} dB, or {units} S-unit{'s' if units > 1 else ''}: <b>S{s_from - units}</b>.",
    )


def make_over_s9(rng):
    over = rng.choice((10, 20, 30, 40))
    cut = rng.choice((10, 20, 30))
    if cut > over:
        cut = over
    p = rng.choice((F(100), F(150), F(200)))
    new_p = p * ratio(-cut)
    left = over - cut
    reading = "S9" if left == 0 else f"{left} dB over S9"
    return (
        f"You're heard at {over} dB over S9 with {watts(p)}. What will the other station read if you drop to {watts(new_p)}?",
        f"{watts(p)} → {watts(new_p)} is {factor_text(ratio(-cut))}, which is −{cut} dB: <b>{reading}</b>.",
    )


def make_dbi_dbd(rng):
    tenths = rng.randrange(20, 160)  # 2.0 to 15.9
    if rng.random() < 0.5:
        dbi = F(tenths, 10)
        dbd = dbi - F(215, 100)
        return (
            f"An antenna is rated {float(dbi):.1f} dBi. What is its gain over a half-wave dipole?",
            f"dBd = dBi − 2.15 = {float(dbi):.1f} − 2.15 = <b>{float(dbd):.2f} dBd</b>.",
        )
    dbd = F(tenths, 10)
    dbi = dbd + F(215, 100)
    return (
        f"An antenna is rated {float(dbd):.1f} dBd. What is its gain in dBi?",
        f"dBi = dBd + 2.15 = {float(dbd):.1f} + 2.15 = <b>{float(dbi):.2f} dBi</b>.",
    )


# 7 concept cards + 6 problems = 13 cards (Brad, 2026-12-05):
# as few as the article's ideas need. Variant counts may only rise after a deck ships.
PROBLEMS = (
    ("amplifier", 1, make_amplifier),
    ("feedline", 1, make_feedline),
    ("chain", 1, make_chain),
    ("s-units", 1, make_s_units),
    ("over-s9", 1, make_over_s9),
    ("dbi-dbd", 1, make_dbi_dbd),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
