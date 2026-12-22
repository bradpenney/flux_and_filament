"""Flashcards for voltage_divider.md (Voltage Dividers).

Concept cards follow the article's two ideas (series resistors share the supply in
proportion; from its output a divider is a smaller battery behind R1 ∥ R2), then the
10× rule, why dividers don't supply power, meter loading and the Arduino's 10 kΩ
limit. Problem cards are generated and exact: the unloaded output, the output resistance
and a loaded output through it, and reading a battery monitor's analogRead() value.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, sig, variants

ARTICLE = Article(
    slug="voltage_divider",
    title="Voltage Dividers",
    topic="Circuit Foundations",
    summary=(
        "Vout = Vin × R2 ÷ (R1 + R2), choosing values, why a load drags the output down, the "
        "Thévenin equivalent and the 10× rule, and why dividers are for signals, not power."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "formula",
        "What is the voltage divider formula, and why does the bigger resistor take the bigger share?",
        "<b>V<sub>out</sub> = V<sub>in</sub> × R2 ÷ (R1 + R2)</b>, with R2 the bottom resistor. The same "
        "current flows through both, so by V = I × R the larger resistance drops more of the supply.",
    )
    yield Card(
        "ratio",
        "A 1 kΩ pair, a 10 kΩ pair and a 100 kΩ pair all divide 9 V to 4.5 V. What do the values change?",
        "Only the ratio sets the voltage. The values set the <b>current that flows all the time</b>: "
        "large values waste less, small values hold up better under a load.",
    )
    yield Card(
        "load-parallel",
        "Why does connecting a load to a divider's output pull the voltage down?",
        "The load sits <b>in parallel with R2</b>, and two resistors in parallel are less than either, so "
        "the bottom of the divider shrinks.",
    )
    yield Card(
        "thevenin",
        "Seen from its output, what does a divider look like?",
        "A <b>smaller battery behind one resistor</b>: the battery is the unloaded output, and the "
        "resistor is <b>R1 ∥ R2</b>, the output resistance. This is the Thévenin equivalent.",
    )
    yield Card(
        "ten-times",
        "How big must a load be to keep a divider's output close to its unloaded value?",
        "<b>At least 10 times the output resistance</b> keeps it within about 10%; <b>100 times</b> keeps "
        "it within about 1%.",
    )
    yield Card(
        "not-power",
        "Why not power a 5 V board from 9 V through a divider?",
        "A board drawing 50 mA looks like about 100 Ω, so the divider would need an output resistance of "
        "about 11 Ω: it would <b>waste more power than the board uses</b> and still wander with the load. "
        "A voltage regulator is the right part; dividers are for signals.",
    )
    yield Card(
        "meter-loading",
        "A meter reads a 1 MΩ + 1 MΩ divider on 9 V at 4.29 V instead of 4.5 V. Why?",
        "The meter is a load too: about <b>10 MΩ</b>, only 20 times the divider's 500 kΩ output "
        "resistance, so it pulls the reading down almost 5%. The error is the meter's.",
    )
    yield Card(
        "arduino-10k",
        "What source resistance does the Arduino Uno's analog input want, and why?",
        "<b>10 kΩ or less</b> (ATmega328P datasheet). Above that the chip needs longer to charge its "
        "internal sampling capacitor, and readings lose accuracy. 10 kΩ pots peak at 2.5 kΩ.",
    )
    yield Card(
        "top-resistor",
        "In a battery monitor, why is the top resistor a safety part?",
        "It's the only thing between the battery and the pin. Short or skip it and the pin sees the "
        "<b>full battery voltage</b>, against an absolute maximum of 5.5 V on an Uno.",
    )


# ------------------------------------------------------------------ problem makers

PAIRS = ((F(10_000), F(10_000)), (F(20_000), F(10_000)), (F(3300), F(1000)), (F(4700), F(10_000)),
         (F(10_000), F(4700)), (F(22_000), F(10_000)), (F(1000), F(2200)))


def make_unloaded(rng):
    v = F(rng.choice((5, 9, 12)))
    r1, r2 = rng.choice(PAIRS)
    out = v * r2 / (r1 + r2)
    assert close(out, (v / (r1 + r2)) * r2)  # current first, then V = I × R2
    return (
        f"A {si(v, 'V')} supply feeds R1 = {si(r1, 'Ω')} over R2 = {si(r2, 'Ω')}. What's the output "
        f"with nothing attached?",
        f"V<sub>out</sub> = {si(v, 'V')} × {si(r2, 'Ω')} ÷ ({si(r1, 'Ω')} + {si(r2, 'Ω')}) = "
        f"<b>{si(out, 'V')}</b>",
    )


def make_loaded(rng):
    v = F(rng.choice((5, 9, 12)))
    r1, r2 = rng.choice(PAIRS)
    load = F(rng.choice((1000, 4700, 10_000, 20_000, 47_000, 100_000)))
    vth = v * r2 / (r1 + r2)
    rth = r1 * r2 / (r1 + r2)
    out = vth * load / (rth + load)
    rp = r2 * load / (r2 + load)
    assert close(out, v * rp / (r1 + rp))  # the same from R2 ∥ load in the full divider
    return (
        f"A {si(v, 'V')} supply feeds R1 = {si(r1, 'Ω')} over R2 = {si(r2, 'Ω')}, and a {si(load, 'Ω')} "
        f"load is connected to the output. What does the output read?",
        f"Unloaded it's {si(vth, 'V')}, behind R1 ∥ R2 = {si(rth, 'Ω')}. The load forms a new divider "
        f"with that: {si(vth, 'V')} × {si(load, 'Ω')} ÷ ({si(rth, 'Ω')} + {si(load, 'Ω')}) = "
        f"<b>{si(out, 'V')}</b>",
    )


def make_monitor(rng):
    raw = rng.choice((620, 700, 760, 820, 860, 900))
    pin = F(raw, 1024) * 5
    battery = pin * 3
    assert close(battery / 3 * F(1024, 5), raw)
    return (
        f"A battery monitor (20 kΩ over 10 kΩ, a 3 : 1 divider) on an Uno returns analogRead() = {raw}. "
        f"What is the battery voltage?",
        f"Steps to pin volts: {raw} ÷ 1024 × 5 V = {si(pin, 'V')}. Undo the divider: × 3 = "
        f"<b>{si(battery, 'V')}</b>",
    )


# 9 concept cards + 3 problems = 12 cards.
PROBLEMS = (
    ("unloaded-output", 1, make_unloaded),
    ("loaded-output", 1, make_loaded),
    ("battery-monitor", 1, make_monitor),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
