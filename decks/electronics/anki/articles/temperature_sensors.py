"""Flashcards for temperature_sensors.md (Temperature Sensors).

Concept cards follow the article: a pin measures only voltage, the three sensor types
and where each does its conversion, the MCP9700A's line and offset, accuracy, and its
three pins. Problem cards are generated and exact: temperature from the MCP9700A's
output voltage, and the voltage expected at a temperature.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, sig, variants

ARTICLE = Article(
    slug="temperature_sensors",
    title="Temperature Sensors",
    topic="Components",
    summary=(
        "How a sensor turns heat into something a pin can read: thermistors, analog ICs and digital ICs, "
        "the MCP9700A's 10 mV per °C line with its 500 mV offset, and its three pins."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "voltage-only",
        "What does a microcontroller's analog pin actually measure, and so what must a temperature sensor do?",
        "<b>Only voltage.</b> A sensor relies on a material property that changes predictably with heat, and its "
        "job is turning that change into a voltage, or a number, a circuit can read.",
    )
    yield Card(
        "thermistor",
        "How does a thermistor sense temperature, and what work does it leave to you?",
        "Its <b>resistance</b> changes sharply and <b>nonlinearly</b>. You pair it with a known resistor as a "
        "voltage divider, then convert the voltage to a resistance and the resistance to a temperature yourself.",
    )
    yield Card(
        "analog-ic",
        "What does an analog temperature IC give you?",
        "A <b>linear output voltage</b> that rises a fixed amount per degree, made from the shift in its "
        "transistor junctions. One analogRead() and one small formula.",
    )
    yield Card(
        "digital-ic",
        "What does a digital temperature IC do differently, and name two.",
        "It does the conversion itself and <b>reports a ready-made number</b> over a digital bus: the "
        "<b>DS18B20</b> over 1-Wire (±0.5 °C), the <b>MCP9808</b> over I²C.",
    )
    yield Card(
        "where-conversion",
        "What really separates the three kinds of temperature sensor?",
        "<b>Where the conversion work happens</b>: in your code (thermistor), mostly in the sensor (analog IC), "
        "or entirely in the sensor (digital IC).",
    )
    yield Card(
        "mcp9700a-line",
        "What is the MCP9700A's output, as a formula?",
        "<b>10 mV per °C</b> with a <b>500 mV offset</b> at 0 °C: V<sub>out</sub> = 0.5 + 0.01 × T, so "
        "T = (V<sub>out</sub> − 0.5) ÷ 0.01. At 22 °C, 0.72 V.",
    )
    yield Card(
        "offset",
        "Why does the MCP9700A add a 500 mV offset?",
        "It runs on a single positive supply and <b>can't output a negative voltage</b>, but temperatures can be "
        "negative. The offset lets it reach −40 °C at 0.1 V.",
    )
    yield Card(
        "accuracy",
        "How accurate is the MCP9700A?",
        "<b>±2 °C maximum</b> from 0 to 70 °C, typically nearer ±1 °C: fine for \"is it getting warmer?\", not "
        "for lab or medical use.",
    )
    yield Card(
        "pins",
        "What are the MCP9700A's three pins, and what goes wrong if two are swapped?",
        "<b>VDD</b> (positive supply), <b>GND</b> and <b>VOUT</b>. Swap VDD and GND and the part can be "
        "<b>destroyed in seconds</b>; check the pinout against the datasheet, not memory.",
    )
    yield Card(
        "vdd-vcc",
        "Why is a power pin labelled VDD on some parts and VCC on others?",
        "From the transistor family inside: <b>VDD</b> from a MOSFET's <b>drain</b>, <b>VCC</b> from a bipolar "
        "transistor's <b>collector</b>. Both mean the positive supply.",
    )


# ------------------------------------------------------------------ problem makers


def deg(t):
    """A temperature with a true minus sign."""
    return sig(t).replace("-", "−")


def make_temp(rng):
    t = F(rng.choice((-25, -18, -5, 4, 12, 19, 23, 31, 37, 45)))
    v = F(1, 2) + t / 100
    assert close((v - F(1, 2)) / F(1, 100), t)
    return (
        f"An MCP9700A outputs {sig(v)} V. What temperature does that represent?",
        f"T = (V<sub>out</sub> − 0.5) ÷ 0.01 = ({sig(v)} − 0.5) ÷ 0.01 = <b>{deg(t)} °C</b>",
    )


def make_volts(rng):
    t = F(rng.choice((-30, -18, -10, 0, 8, 15, 22, 28, 40, 60)))
    v = F(1, 2) + t / 100
    assert close(v * 100 - 50, t)
    return (
        f"What voltage should an MCP9700A output at {deg(t)} °C?",
        f"V<sub>out</sub> = 0.5 + 0.01 × {deg(t) if t >= 0 else "(" + deg(t) + ")"} = <b>{sig(v)} V</b>",
    )


# 10 concept cards + 2 problems = 12 cards.
PROBLEMS = (
    ("temperature-from-voltage", 1, make_temp),
    ("voltage-from-temperature", 1, make_volts),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
