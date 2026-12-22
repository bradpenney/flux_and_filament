"""Flashcards for resistor_types.md (Resistor Types).

Concept cards follow the article's two ideas (what a fixed resistor is made of matters;
a third terminal makes it adjustable), then temperature coefficient, wire-wound
inductance, potentiometers, rheostats, trimmers and tapers. Problem cards are generated
and exact: drift from a temperature coefficient, and the current range a rheostat with
its fixed resistor allows.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, variants

ARTICLE = Article(
    slug="resistor_types",
    title="Resistor Types",
    topic="Components",
    summary=(
        "Carbon composition, carbon film, metal film, wire-wound and chip resistors, temperature "
        "coefficients, then potentiometers, rheostats, trimmers, tapers and tapped resistors."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "fixed-types",
        "Name the common kinds of fixed resistor and the strength of each.",
        "<b>Carbon composition</b>: shrugs off pulses. <b>Carbon film</b>: cheap, the everyday part. "
        "<b>Metal film</b>: tight tolerance, low noise, small temperature coefficient. <b>Wire-wound</b>: "
        "high power and precision. <b>Surface-mount chip</b>: tiny, on nearly every board.",
    )
    yield Card(
        "metal-film-default",
        "Which fixed resistor is the sensible default for a circuit that measures something, and why?",
        "<b>Metal film</b>: ±1% is routine, it's quiet, and its temperature coefficient is small (±50 or "
        "±100 ppm/°C against carbon film's hundreds), so the value doesn't wander with the weather.",
    )
    yield Card(
        "tcr",
        "What is a temperature coefficient of resistance, and what do PTC and NTC mean?",
        "How much the value changes per degree, in <b>parts per million per °C</b>. <b>Positive</b> (PTC): "
        "resistance rises with heat, as in most metals. <b>Negative</b> (NTC): it falls, as in many carbon "
        "resistors and semiconductors.",
    )
    yield Card(
        "wirewound-rf",
        "Why are radio test loads never built from wire-wound resistors?",
        "The winding is a <b>coil</b>, so it adds <b>inductance</b>; at radio frequencies the part stops "
        "behaving like a plain resistor. Test loads use non-inductive film or composition parts.",
    )
    yield Card(
        "pot",
        "How does a potentiometer work, and what is it with all three terminals connected?",
        "A <b>wiper</b> slides along a resistive track between two end terminals. The end-to-end resistance "
        "never changes, only how it splits, so across a supply it's an <b>adjustable voltage divider</b>.",
    )
    yield Card(
        "rheostat",
        "What is a rheostat, and why does it need a fixed resistor in series?",
        "A pot used on <b>two terminals</b> (one end and the wiper) as a variable resistance. Turned all the "
        "way down it's <b>close to zero ohms</b>, so a fixed resistor keeps the current safe at the minimum.",
    )
    yield Card(
        "trimmer",
        "What is a trimmer for, and what is it not built for?",
        "<b>Calibration</b>: set once with a screwdriver to absorb the circuit's tolerances, then left alone. "
        "It's rated for only <b>a few hundred adjustments</b>, against tens of thousands for a panel pot.",
    )
    yield Card(
        "multi-turn",
        "When do you choose a multi-turn trimmer over a single-turn one?",
        "When the setting must be <b>fine</b>. A single-turn part covers its range in about three-quarters "
        "of a turn; a multi-turn part spreads it over about <b>25 turns</b> with a lead screw.",
    )
    yield Card(
        "trimmer-code",
        "A trimmer is marked 502. What is its value?",
        "The three-digit code: 50 followed by two zeros, <b>5 kΩ</b>. (103 is 10 kΩ.)",
    )
    yield Card(
        "taper",
        "Why does a volume control use a logarithmic (audio) taper pot rather than a linear one?",
        "Ears judge loudness on a roughly <b>logarithmic</b> scale. A linear pot crowds the audible change "
        "into the first part of its travel; an audio taper spreads it so each part of the turn sounds like an "
        "even step.",
    )
    yield Card(
        "pot-power",
        "Why check a small panel pot's power rating before using it as a rheostat?",
        "All the current flows through a <b>short section of track and the wiper contact</b>, and a small "
        "pot is often rated for only a fraction of a watt.",
    )


# ------------------------------------------------------------------ problem makers


def make_drift(rng):
    r = F(rng.choice((1000, 4700, 10_000, 22_000, 100_000)))
    ppm = rng.choice((50, 100, 350, 500))
    dt = rng.choice((20, 30, 40, 50))
    shift = r * ppm * dt / 10 ** 6
    assert close(shift / r, F(ppm * dt, 10 ** 6))
    return (
        f"A {si(r, 'Ω')} resistor is rated ±{ppm} ppm/°C. How far can its value move if it warms by {dt} °C?",
        f"{si(r, 'Ω')} × {ppm} × 10⁻⁶ × {dt} = <b>{si(shift, 'Ω')}</b>, so between {si(r - shift, 'Ω', 4)} and "
        f"{si(r + shift, 'Ω', 4)}.",
    )


LEDS = (("red", F(2)), ("green", F(22, 10)))


def make_rheostat(rng):
    v = F(rng.choice((9, 12)))
    colour, vf = rng.choice(LEDS)
    fixed = F(rng.choice((330, 470, 560)))
    pot = F(rng.choice((1000, 2200, 4700)))
    hi = (v - vf) / fixed
    lo = (v - vf) / (fixed + pot)
    assert hi > lo and close(lo * (fixed + pot), v - vf)
    return (
        f"A {si(v, 'V')} battery drives a {colour} LED (about {si(vf, 'V')}) through a fixed {si(fixed, 'Ω')} "
        f"resistor and a {si(pot, 'Ω')} rheostat. What is the LED current at each end of the rheostat's range?",
        f"The resistors share {si(v - vf, 'V')}. Rheostat at zero: {si(v - vf, 'V')} ÷ {si(fixed, 'Ω')} = "
        f"<b>{si(hi, 'A')}</b>. At {si(pot, 'Ω')}: {si(v - vf, 'V')} ÷ {si(fixed + pot, 'Ω')} = "
        f"<b>{si(lo, 'A')}</b>.",
    )


# 11 concept cards + 2 problems = 13 cards.
PROBLEMS = (
    ("temperature-drift", 1, make_drift),
    ("rheostat-range", 1, make_rheostat),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
