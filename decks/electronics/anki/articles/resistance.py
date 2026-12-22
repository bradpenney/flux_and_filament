"""Flashcards for resistance.md (Resistance and Conductance).

Concept cards follow the article's two ideas (four things set a wire's resistance;
conductance is the same property flipped), then gauge, tolerance, the E-series and
measuring. Problem cards are generated and exact: scaling a wire's length and area,
resistors side by side through their conductances, and checking a tolerance.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, sig, variants

ARTICLE = Article(
    slug="resistance",
    title="Resistance and Conductance",
    topic="Circuit Foundations",
    summary=(
        "The four things that set a wire's resistance, R = ρL/A, wire gauge and the warm "
        "extension cord, conductance in siemens, tolerance and the E-series, and measuring unpowered."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "ohm",
        "What is one ohm?",
        "The resistance that lets <b>1 V push 1 A</b>. Twice the resistance means half the current "
        "for the same voltage.",
    )
    yield Card(
        "four-levers",
        "What four things set a wire's resistance?",
        "<b>Material</b> (its resistivity, ρ), <b>length</b> (double it, double R), "
        "<b>thickness</b> (double the area, half R) and <b>temperature</b> (hotter, more "
        "collisions). Together: R = ρL ÷ A, with ρ rising as it heats.",
    )
    yield Card(
        "nichrome",
        "Why do toaster elements use nichrome instead of copper?",
        "Its resistivity is about <b>65 times copper's</b>, so its resistance turns current into heat, "
        "which is the job.",
    )
    yield Card(
        "superconductor",
        "What is a superconductor?",
        "A material with <b>no resistance at all</b> below a critical temperature. Mercury's "
        "vanished at 4.2 K in 1911; MRI scanners' strong magnets are superconducting coils.",
    )
    yield Card(
        "awg",
        "Why does the AWG scale run backwards, and how fast does it change?",
        "It began as the <b>number of times the wire was drawn through a die</b>: more draws, thinner "
        "wire. Every <b>three gauge numbers</b> roughly doubles the area and halves the resistance "
        "per metre.",
    )
    yield Card(
        "extension-cord",
        "Why does a long, thin extension cord get warm under a 1,500 W heater?",
        "Copper's resistance is tiny per metre but never zero. 30 m of 16 AWG (60 m of wire, out and "
        "back) is about 0.77 Ω; at 12.5 A it drops about 9.6 V and turns <b>about 120 W into heat</b> "
        "along its length.",
    )
    yield Card(
        "conductance",
        "What is conductance, and what is its unit?",
        "The reciprocal of resistance, <b>G = 1 ÷ R</b>, measured in <b>siemens</b> (S), once called "
        "the mho. A 100 Ω resistor conducts 0.01 S, or 10 mS.",
    )
    yield Card(
        "parallel-adds",
        "Why is a pair of resistors side by side lower than either one alone?",
        "Current has two paths, so it gets through more easily: their <b>conductances add</b>. "
        "100 Ω and 220 Ω conduct 10 mS + 4.5 mS = 14.5 mS, which is about 68.8 Ω.",
    )
    yield Card(
        "tolerance",
        "What does a resistor's tolerance promise?",
        "That its real value lies <b>within a stated percentage of the marking</b>: a 220 Ω ±5% part "
        "can be anywhere from 209 Ω to 231 Ω and still be perfect.",
    )
    yield Card(
        "e-series",
        "Why do resistors come in odd values like 22, 27, 33 and 47?",
        "The <b>E-series</b> (IEC 60063) space values geometrically so each one's tolerance band "
        "reaches roughly to the next. E12, for ±10% parts, steps by about 1.21×, the twelfth root "
        "of 10.",
    )
    yield Card(
        "measure",
        "Why measure a resistor unpowered and out of the circuit?",
        "The meter supplies its own small test current, so a <b>powered</b> circuit spoils the reading "
        "and can damage the meter. Any <b>other path</b> between the probes adds its conductance, so "
        "an in-circuit reading is always low.",
    )


# ------------------------------------------------------------------ problem makers


def make_scale(rng):
    r = F(rng.choice((1, 2, 3, 4, 5)))
    length = rng.choice(((2, "twice as long"), (3, "three times as long"), (F(1, 2), "half as long")))
    area = rng.choice(((2, "twice the cross-sectional area"), (F(1, 2), "half the cross-sectional area"),
                       (1, "the same cross-sectional area")))
    new = r * F(length[0]) / F(area[0])
    assert close(new * F(area[0]), r * F(length[0]))
    return (
        f"A wire has a resistance of {si(r, 'Ω')}. A wire of the same material is {length[1]}, with "
        f"{area[1]}. What is its resistance?",
        f"R = ρL ÷ A: resistance scales with length and inversely with area, so "
        f"{si(r, 'Ω')} × {sig(F(length[0]))} ÷ {sig(F(area[0]))} = <b>{si(new, 'Ω')}</b>",
    )


def an(value):
    """'A 470 Ω' or 'An 820 Ω': the article that goes before a spoken number."""
    return ("An " if value[0] == "8" or value[:2] in ("11", "18") and not value[:3].isdigit() else "A ") + value


E12 = (100, 120, 150, 180, 220, 270, 330, 390, 470, 560, 680, 820)


def make_parallel(rng):
    r1 = F(rng.choice(E12) * rng.choice((1, 10)))
    r2 = F(rng.choice(E12) * rng.choice((1, 10)))
    if r1 == r2:
        return make_parallel(rng)
    g = 1 / r1 + 1 / r2
    r = 1 / g
    assert close(r, r1 * r2 / (r1 + r2))  # product over sum, a second way
    return (
        f"{an(si(r1, 'Ω'))} and {an(si(r2, 'Ω'))[0].lower()}{an(si(r2, 'Ω'))[1:]} resistor are connected side by side. Using conductance, "
        f"what is their combined resistance?",
        f"Conductances add: {si(1 / r1, 'S')} + {si(1 / r2, 'S')} = {si(g, 'S')}. "
        f"Flip it back: R = 1 ÷ {si(g, 'S')} = <b>{si(r, 'Ω')}</b>, lower than either alone.",
    )


def make_tolerance(rng):
    nominal = F(rng.choice(E12) * rng.choice((1, 10)))
    tol = F(rng.choice((1, 5, 10)), 100)
    band = nominal * tol
    offset = rng.choice((F(-12, 10), F(-7, 10), F(-3, 10), F(4, 10), F(8, 10), F(13, 10)))
    measured = (nominal + offset * band).limit_denominator(1)
    inside = abs(measured - nominal) <= band
    lo, hi = nominal - band, nominal + band
    verdict = "<b>Within tolerance</b>: it's working as promised." if inside else \
        "<b>Out of tolerance</b>: it doesn't meet its marking."
    return (
        f"A resistor marked {si(nominal, 'Ω')} ±{sig(tol * 100)}% measures {si(measured, 'Ω', 4)}. "
        f"Is it within tolerance?",
        f"±{sig(tol * 100)}% of {si(nominal, 'Ω')} is {si(band, 'Ω')}, so anything from "
        f"{si(lo, 'Ω', 4)} to {si(hi, 'Ω', 4)} meets the marking. {verdict}",
    )


# 11 concept cards + 3 problems = 14 cards.
PROBLEMS = (
    ("scale-wire", 1, make_scale),
    ("parallel-conductance", 1, make_parallel),
    ("tolerance", 1, make_tolerance),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
