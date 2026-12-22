"""Flashcards for metric_prefixes.md (Metric Prefixes and Units).

Concept cards follow the article's two ideas (a prefix is a multiplier; converting
slides the decimal point three places per step), then case, engineering notation and
the markings on real parts. Problem cards are generated and computed exactly: a
one-step conversion, a two-step conversion, an IEC 60062 resistor marking, and the
three-digit capacitor code.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, si, sig, variants

ARTICLE = Article(
    slug="metric_prefixes",
    title="Metric Prefixes and Units",
    topic="Circuit Foundations",
    summary=(
        "The prefixes from giga to pico in steps of 1,000, converting by sliding the decimal "
        "point, why case matters, engineering notation, and part markings like 4K7 and 104."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "multiplier",
        "What does a metric prefix do to a unit? Give kilo and milli.",
        "It <b>multiplies</b> the unit by a fixed amount. <b>Kilo (k) = 1,000</b>, so 4.7 kΩ is "
        "4,700 Ω; <b>milli (m) = a thousandth</b>, so 20 mA is 0.020 A. The same prefixes work on "
        "every unit.",
    )
    yield Card(
        "ladder",
        "List the prefixes electronics uses, largest to smallest.",
        "<b>G, M, k</b>, (the unit), <b>m, µ, n, p</b>: giga, mega, kilo, milli, micro, nano, pico. "
        "Each step is a factor of <b>1,000</b>. Centi, a hundredth, is the odd one out and almost "
        "never appears in electronics.",
    )
    yield Card(
        "direction",
        "Converting to a smaller unit, does the number get bigger or smaller?",
        "<b>Bigger.</b> The amount never changes, and a smaller unit needs more of itself to "
        "describe it: 0.25 A = 250 mA. Each step is three decimal places.",
    )
    yield Card(
        "case",
        "How far apart are 1 mΩ and 1 MΩ?",
        "<b>A billion times.</b> Lowercase m is milli (a thousandth); capital M is mega (a million). "
        "Prefix symbols are case-sensitive.",
    )
    yield Card(
        "k-and-u",
        "Why might a part say 10uF, or 4K7 with a capital K?",
        "µ (the Greek mu) isn't on most keyboards, so it's typed as <b>u</b>: 10uF = 10 µF. Kilo is "
        "officially lowercase k (capital K is the kelvin), but <b>part markings often use K "
        "anyway</b>.",
    )
    yield Card(
        "engineering",
        "What is engineering notation, and why do engineers like it?",
        "Powers of ten written only in <b>multiples of three</b> (10³, 10⁻⁶, …), so every exponent "
        "lines up with a prefix: 4.7 × 10³ Ω <b>is</b> 4.7 kΩ. A calculator shows it as 4.7E3.",
    )
    yield Card(
        "letter-decimal",
        "Why does IEC 60062 print 4K7 instead of 4.7k, and what is 1R0?",
        "The prefix letter <b>stands where the decimal point would be</b>, because a decimal point "
        "is easy to lose under a smudge. 4K7 = 4.7 kΩ; <b>1R0 = 1.0 Ω</b> (R means ohms, no prefix).",
    )
    yield Card(
        "cap-code",
        "How do you read a three-digit code like 104 on a ceramic capacitor?",
        "First two digits are the value, the third is <b>how many zeros follow</b>, all in "
        "<b>picofarads</b>: 104 = 10 followed by four zeros = 100,000 pF = 100 nF = 0.1 µF.",
    )
    yield Card(
        "slip",
        "Why is a slipped prefix a real fault, not just a wrong answer?",
        "It puts the wrong part in the circuit. A 0.22 Ω resistor fitted where an LED needs 220 Ω "
        "<b>limits nothing</b>: the LED sits almost directly across the supply and fails. Read every "
        "value with its prefix, and measure when in doubt.",
    )


# ------------------------------------------------------------------ problem makers

STEPS = [(F(10) ** 9, "G"), (F(10) ** 6, "M"), (F(10) ** 3, "k"), (F(1), ""),
         (F(1, 10 ** 3), "m"), (F(1, 10 ** 6), "µ"), (F(1, 10 ** 9), "n"), (F(1, 10 ** 12), "p")]

# (unit, realistic amounts in base units) from the article's examples
QUANTITIES = (
    ("A", (F(25, 1000), F(250, 1000), F(3), F(15, 10 ** 6), F(2, 1000))),
    ("V", (F(2), F(33, 10), F(15, 1000), F(12))),
    ("Hz", (F(7040) * 10 ** 3, F(146520) * 10 ** 3, F(24, 10) * 10 ** 9, F(455) * 10 ** 3)),
    ("F", (F(10, 10 ** 6), F(100, 10 ** 9), F(47, 10 ** 12), F(47, 10 ** 9), F(4700, 10 ** 12))),
)


def num(x):
    """An exact decimal with thousands separators: 25000, 0.025, 7.04."""
    x = F(x)
    s = sig(x, 12)
    whole, _, frac = s.partition(".")
    whole = f"{int(whole):,}" if whole.lstrip("-").isdigit() else whole
    return whole + ("." + frac if frac else "")


def make_convert(rng, steps_apart):
    unit, amounts = rng.choice(QUANTITIES)
    amount = rng.choice(amounts)
    usable = [i for i in range(len(STEPS)) if F(1, 100) <= amount / STEPS[i][0] < 10 ** 6]
    pairs = [(a, b) for a in usable for b in usable if abs(a - b) == steps_apart]
    a, b = rng.choice(pairs)
    (fa, pa), (fb, pb) = STEPS[a], STEPS[b]
    x, y = amount / fa, amount / fb
    assert x * fa == y * fb  # the same amount either way
    factor = F(1000) ** steps_apart
    smaller = b > a
    rule = (f"{pb}{unit} is a smaller unit, so multiply by {num(factor)}" if smaller
            else f"{pb}{unit} is a bigger unit, so divide by {num(factor)}")
    return (
        f"Write {num(x)} {pa}{unit} in {pb}{unit}.",
        f"{rule}: {num(x)} {pa}{unit} = <b>{num(y)} {pb}{unit}</b>",
    )


def make_one_step(rng):
    return make_convert(rng, 1)


def make_two_step(rng):
    return make_convert(rng, 2)


def make_resistor_marking(rng):
    digits = rng.choice(("47", "22", "33", "10", "68", "15", "56", "82"))
    letter, factor = rng.choice((("R", F(1)), ("K", F(1000)), ("M", F(10) ** 6)))
    code = digits[0] + letter + digits[1]
    value = F(int(digits), 10) * factor
    assert value == F(digits[0] + "." + digits[1]) * factor
    return (
        f"A resistor is printed <b>{code}</b>. What is its value?",
        f"The letter stands where the decimal point goes, and gives the prefix "
        f"({'R = ohms, no prefix' if letter == 'R' else letter + ' = ' + ('kilo' if letter == 'K' else 'mega')}): "
        f"{digits[0]}.{digits[1]} → <b>{si(value, 'Ω')}</b>",
    )


def make_cap_code(rng):
    first = rng.choice((10, 22, 47, 33, 68, 15))
    zeros = rng.choice((1, 2, 3, 4, 5))
    pf = F(first) * 10 ** zeros
    farads = pf / 10 ** 12
    assert farads == F(f"{first}e{zeros - 12}")
    return (
        f"A ceramic capacitor is marked <b>{first}{zeros}</b>. What is its value?",
        f"{first} followed by {zeros} zero{'s' if zeros > 1 else ''}, in picofarads: "
        f"{num(pf)} pF = <b>{si(farads, 'F')}</b>",
    )


# 9 concept cards + 4 problems = 13 cards.
PROBLEMS = (
    ("convert-one-step", 1, make_one_step),
    ("convert-two-steps", 1, make_two_step),
    ("resistor-marking", 1, make_resistor_marking),
    ("capacitor-code", 1, make_cap_code),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
