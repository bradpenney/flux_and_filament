"""Flashcards for resistor_color_codes.md (Resistor Colour Codes).

Concept cards follow the article: why bands, the four bands' order, the colour key and
its mnemonic, gold and silver, the tolerance colours, which end to read from, five-band
parts, the E12 series and what the bands don't say. Problem cards are generated and
exact: decoding four bands, choosing the bands for a value, decoding five bands, and the
range a tolerance allows.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, variants

ARTICLE = Article(
    slug="resistor_color_codes",
    title="Resistor Colour Codes",
    topic="Components",
    summary=(
        "Reading a resistor's value and tolerance from its bands: the four-band order, the colour "
        "key, gold and silver, which end to start from, five-band precision parts and the E12 series."
    ),
    status="published",
)

COLOURS = ("Black", "Brown", "Red", "Orange", "Yellow", "Green", "Blue", "Violet", "Grey", "White")
TOLERANCE = {"Brown": 1, "Red": 2, "Gold": 5, "Silver": 10}
E12 = ("10", "12", "15", "18", "22", "27", "33", "39", "47", "56", "68", "82")


def concept_cards():
    yield Card(
        "why-bands",
        "Why do resistors carry coloured bands instead of printed numbers?",
        "The parts are only a few millimetres long, and a number on one side of a cylinder vanishes when it "
        "rolls. A band wrapped all the way round <b>reads from any angle</b>. The code is standardized as "
        "IEC 60062.",
    )
    yield Card(
        "four-bands",
        "What do the four bands of a common resistor mean, in order?",
        "<b>First digit, second digit, multiplier, tolerance.</b> The multiplier is ×10 to that colour's "
        "digit: Red-Red-Brown is 22 × 10 = 220 Ω.",
    )
    yield Card(
        "key",
        "Give the ten digit colours, 0 to 9, and a way to remember them.",
        "<b>Black 0, Brown 1, Red 2, Orange 3, Yellow 4, Green 5, Blue 6, Violet 7, Grey 8, White 9.</b> "
        "<i>Better Be Right Or Your Great Big Venture Goes West</i>; the two B-words go black (darkest) "
        "then brown.",
    )
    yield Card(
        "gold-silver",
        "What can gold and silver mean on a resistor?",
        "<b>Never a digit.</b> As a tolerance they're <b>±5%</b> and <b>±10%</b>. As a multiplier, for "
        "values under 10 Ω, gold is <b>×0.1</b> and silver <b>×0.01</b>: Yellow-Violet-Gold-Gold is 4.7 Ω ±5%.",
    )
    yield Card(
        "tolerance-colours",
        "Which colours mark tolerance, and what does each mean?",
        "<b>Brown ±1%, Red ±2%, Gold ±5%, Silver ±10%</b>, and <b>no band ±20%</b>.",
    )
    yield Card(
        "which-end",
        "How do you know which end of a resistor to start reading from?",
        "Start at the end where the bands are <b>bunched together</b>; the band set apart is the tolerance. "
        "A gold or silver band at one end confirms it, since neither can be a first digit.",
    )
    yield Card(
        "five-bands",
        "How does a five-band resistor differ from a four-band one?",
        "It's a <b>precision</b> part (±1% or ±2%): <b>three digits</b>, then the multiplier and tolerance. "
        "Brown-Black-Black-Brown-Brown is 100 × 10 = 1 kΩ ±1%. The bodies are often blue.",
    )
    yield Card(
        "e12",
        "Why do resistors come in 220 Ω and 470 Ω but never 250 Ω?",
        "They're made in <b>E-series</b> steps, spaced so each value's tolerance reaches roughly the next. "
        "<b>E12</b>: 10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82, then the same ×10.",
    )
    yield Card(
        "not-power",
        "Two resistors have identical bands. Can you swap one for the other in any circuit?",
        "Not necessarily: the bands give the <b>resistance, not the power rating</b>. That's set by physical "
        "size or the datasheet, and an undersized part overheats at the right resistance.",
    )


# ------------------------------------------------------------------ problem makers


def value_of(digits, power):
    return F(int(digits)) * F(10) ** power


def bands_text(bands):
    return "-".join(bands)


def make_decode(rng):
    digits = rng.choice(E12)
    power = rng.choice((0, 1, 2, 3, 4))
    tol = rng.choice(("Gold", "Gold", "Silver"))
    bands = (COLOURS[int(digits[0])], COLOURS[int(digits[1])], COLOURS[power], tol)
    value = value_of(digits, power)
    assert value == int(digits + "0" * power)
    return (
        f"A resistor reads <b>{bands_text(bands)}</b>. What is its value and tolerance?",
        f"{bands[0]} = {digits[0]}, {bands[1]} = {digits[1]} → {digits}. {bands[2]} = ×{10 ** power:,} → "
        f"{int(value):,} Ω. {tol} = ±{TOLERANCE[tol]}%. <b>{si(value, 'Ω')} ±{TOLERANCE[tol]}%</b>",
    )


def make_encode(rng):
    digits = rng.choice(E12)
    power = rng.choice((1, 2, 3, 4))
    value = value_of(digits, power)
    bands = (COLOURS[int(digits[0])], COLOURS[int(digits[1])], COLOURS[power], "Gold")
    assert value_of(str(COLOURS.index(bands[0])) + str(COLOURS.index(bands[1])), COLOURS.index(bands[2])) == value
    return (
        f"You need a {si(value, 'Ω')} ±5% resistor. What four bands do you look for?",
        f"{int(value):,} = {digits} × {10 ** power:,}: digits {digits[0]} and {digits[1]}, multiplier "
        f"×{10 ** power:,}, tolerance gold. <b>{bands_text(bands)}</b>",
    )


def make_five(rng):
    digits = rng.choice(("100", "121", "150", "200", "249", "330", "470", "499", "604", "750"))
    power = rng.choice((0, 1, 2))
    tol = rng.choice(("Brown", "Red"))
    bands = tuple(COLOURS[int(d)] for d in digits) + (COLOURS[power], tol)
    value = value_of(digits, power)
    assert close(value, int(digits) * 10 ** power)
    return (
        f"A blue-bodied resistor reads <b>{bands_text(bands)}</b>. What is its value and tolerance?",
        f"Five bands: three digits, {digits}; {bands[3]} = ×{10 ** power:,} → {int(value):,} Ω; {tol} = "
        f"±{TOLERANCE[tol]}%. <b>{si(value, 'Ω')} ±{TOLERANCE[tol]}%</b>",
    )


def make_range(rng):
    digits = rng.choice(E12)
    power = rng.choice((1, 2, 3))
    tol = rng.choice(("Gold", "Silver"))
    value = value_of(digits, power)
    pct = F(TOLERANCE[tol], 100)
    lo, hi = value * (1 - pct), value * (1 + pct)
    assert close(hi - lo, 2 * value * pct)
    return (
        f"A resistor is marked {si(value, 'Ω')} with a {tol.lower()} tolerance band. What range can its real "
        f"value fall in?",
        f"{tol} = ±{TOLERANCE[tol]}%, which is {si(value * pct, 'Ω')} either way: <b>{si(lo, 'Ω', 4)} to "
        f"{si(hi, 'Ω', 4)}</b>.",
    )


# 9 concept cards + 4 problems = 13 cards.
PROBLEMS = (
    ("decode-four-bands", 1, make_decode),
    ("choose-bands", 1, make_encode),
    ("decode-five-bands", 1, make_five),
    ("tolerance-range", 1, make_range),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
