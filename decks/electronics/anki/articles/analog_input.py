"""Flashcards for analog_input.md (Reading an Analog Sensor).

Concept cards follow the article: from two states to 1,024, the ADC and why 1,024,
analogRead() and its int, the two conversions, why no resistor, the 5 V reference error,
and troubleshooting. Problem cards are generated and exact: temperature from a raw
reading, and the raw reading to expect at a temperature (the ADC reports the step the
voltage falls in).
"""

import math
from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, sig, variants

ARTICLE = Article(
    slug="analog_input",
    title="Reading an Analog Sensor",
    topic="Microcontrollers",
    summary=(
        "Analog pins and the Uno's 10-bit ADC, analogRead() and its 1,024 steps, converting a raw reading to "
        "volts and then to °C for the MCP9700A, resolution, and why the 5 V rail matters."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "analog-pin",
        "What does an analog pin report that a digital pin can't?",
        "<b>Where the voltage falls</b> between 0 V and the supply, as a number, instead of only HIGH or LOW. On an "
        "Uno these are pins <b>A0 to A5</b>.",
    )
    yield Card(
        "adc",
        "What is the Uno's ADC, and what does analogRead() return?",
        "The <b>analog-to-digital converter</b>, 10 bits: it splits 0 to 5 V into <b>1,024 steps</b> of about "
        "4.9 mV and analogRead() returns the step, <b>0 to 1023</b>. A position on the scale, not yet a voltage.",
    )
    yield Card(
        "why-1024",
        "Why does the Uno's ADC have 1,024 steps?",
        "<b>1,024 = 2¹⁰</b>: every value a 10-bit binary number can hold.",
    )
    yield Card(
        "int",
        "Why is analogRead()'s result an int, but the voltage a float?",
        "The ADC has only <b>whole steps</b>: there's no step 147.3. Once the arithmetic starts, a fraction of a "
        "volt or degree is a real answer, so voltage and temperature are <b>float</b>.",
    )
    yield Card(
        "conversions",
        "What two conversions turn a raw reading into °C for the MCP9700A?",
        "<b>Steps to volts</b>: (raw ÷ 1024.0) × 5.0. <b>Volts to °C</b>: (V − 0.5) × 100, the 500 mV offset "
        "removed and 10 mV per °C undone.",
    )
    yield Card(
        "no-resistor",
        "Why does the sensor circuit need no resistor, unlike every LED circuit?",
        "The pin is only <b>listening to a voltage</b> the sensor already makes and draws essentially no current, "
        "so there's nothing to limit.",
    )
    yield Card(
        "resolution",
        "What is the finest temperature change the Uno and MCP9700A can see?",
        "One step: 5 ÷ 1024 ≈ <b>4.9 mV</b>, and at 10 mV per °C about <b>0.49 °C</b>.",
    )
    yield Card(
        "rail",
        "Why can a temperature reading be off when the board runs from USB?",
        "The ADC measures against the <b>5 V rail</b>, and USB only promises 4.75 to 5.25 V. Measure the rail and "
        "use it in place of 5.0, or switch to the internal 1.1 V reference with <b>analogReference(INTERNAL)</b>.",
    )
    yield Card(
        "troubleshooting",
        "A sensor reading is stuck at 0, stuck at 1023, or jumping wildly. Likely causes?",
        "<b>0</b>: VOUT doesn't reach A0, or grounds aren't shared. <b>1023</b>: VDD and VOUT swapped. "
        "<b>Jumping</b>: a loose breadboard leg; reseat the sensor.",
    )


# ------------------------------------------------------------------ problem makers


def make_from_raw(rng):
    raw = rng.choice((92, 113, 128, 140, 148, 155, 164, 180, 205))
    v = F(raw, 1024) * 5
    t = (v - F(1, 2)) * 100
    assert close(t / 100 + F(1, 2), v)
    return (
        f"The Serial Monitor shows Raw: {raw} from an MCP9700A on a 5 V Uno. What voltage and temperature is that?",
        f"Volts: ({raw} ÷ 1024) × 5 = <b>{sig(v, 4)} V</b>. Temperature: ({sig(v, 4)} − 0.5) × 100 = "
        f"<b>{sig(t).replace('-', '−')} °C</b>",
    )


def make_to_raw(rng):
    t = F(rng.choice((-5, 0, 10, 18, 22, 25, 30, 40, 50)))
    v = F(1, 2) + t / 100
    exact = v / 5 * 1024
    raw = math.floor(exact)
    assert raw <= exact < raw + 1
    return (
        f"Roughly what raw analogRead() value should an MCP9700A give at {sig(t).replace('-', '−')} °C on a 5 V Uno?",
        f"V = 0.5 + 0.01 × {sig(t) if t >= 0 else '(' + sig(t).replace('-', '−') + ')'} = {sig(v)} V. As steps: "
        f"{sig(v)} ÷ 5 × 1024 = {sig(exact, 4)}, so the ADC reports step <b>{raw}</b>.",
    )


# 9 concept cards + 2 problems = 11 cards.
PROBLEMS = (
    ("temperature-from-raw", 1, make_from_raw),
    ("raw-from-temperature", 1, make_to_raw),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
