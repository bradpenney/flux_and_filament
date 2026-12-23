"""Flashcards for digital_io.md (Digital Pins).

Concept cards follow the article: two states, the input thresholds, 3.3 V boards, the
two jobs and pinMode(), driving an LED, why the resistor, floating inputs and the
pull-down, the read-decide-drive loop, and the pin's current and voltage limits. One
problem card is generated and exact: whether a voltage reads HIGH, LOW, or neither on an
Uno's input (thresholds 60% and 30% of 5 V).
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, sig, variants

ARTICLE = Article(
    slug="digital_io",
    title="Digital Pins",
    topic="Microcontrollers",
    summary=(
        "HIGH and LOW, the input thresholds, OUTPUT and INPUT with pinMode(), digitalWrite() and "
        "digitalRead(), why an LED needs a resistor, floating inputs, and a pin's limits."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "two-states",
        "What are HIGH and LOW on an Arduino Uno?",
        "<b>HIGH</b>: the supply voltage, <b>5 V</b>. <b>LOW</b>: <b>0 V</b>, the same as ground. A digital pin is "
        "only ever one or the other.",
    )
    yield Card(
        "thresholds",
        "What voltages does an Uno read as HIGH and as LOW, and why does that make digital reliable?",
        "Above <b>3 V</b> is HIGH, below <b>1.5 V</b> is LOW (60% and 30% of the supply). A signal that sags or "
        "picks up noise still reads the same; between them nothing is guaranteed.",
    )
    yield Card(
        "three-volt",
        "What changes on a 3.3 V board like the ESP32 or Pico, and when does it matter?",
        "Only the <b>voltage of HIGH</b>. It matters when two boards are connected: an Uno's 5 V can damage a "
        "3.3 V pin. Match voltages or use a <b>level shifter</b>.",
    )
    yield Card(
        "two-jobs",
        "What are a pin's two jobs, and how do you choose one?",
        "<b>OUTPUT</b> provides voltage, to switch something like an LED. <b>INPUT</b> senses voltage, like a "
        "button. Choose once, in setup(), with <b>pinMode(pin, OUTPUT)</b> or <b>INPUT</b>.",
    )
    yield Card(
        "digitalwrite",
        "What does digitalWrite(3, HIGH) do, and how does it light an LED?",
        "It puts <b>5 V on pin 3</b>. With the LED's far end at ground, that difference pushes current through "
        "the resistor and LED; LOW puts both ends at 0 V and it goes dark.",
    )
    yield Card(
        "led-resistor",
        "Why must an LED on a pin always have a resistor in series?",
        "Above its forward voltage an LED's current <b>climbs steeply</b>; straight from 5 V it draws far more than "
        "it or the pin can survive. The resistor takes up the extra voltage: <b>220 Ω</b> (about 14 mA) on 5 V.",
    )
    yield Card(
        "floating",
        "Why does an input pin wired only to a button read randomly when the button is open?",
        "It <b>floats</b>: nothing holds it at a definite voltage, so it picks up stray noise like a tiny "
        "antenna. A button only connects it while pressed.",
    )
    yield Card(
        "pull-down",
        "How does a pull-down resistor fix a floating button input?",
        "It ties the pin to <b>ground</b> (around 10 kΩ), so it rests at a steady <b>LOW</b> and reads "
        "<b>HIGH</b> while the button connects it to 5 V. digitalRead() then returns a reliable state.",
    )
    yield Card(
        "heartbeat",
        "What is the basic pattern of nearly every microcontroller program?",
        "<b>Read the inputs, decide, drive the outputs</b>, thousands of times a second, inside loop().",
    )
    yield Card(
        "pin-current",
        "How much current can an Uno pin supply, and what do you do for a bigger load?",
        "About <b>20 mA</b>, with <b>40 mA</b> the absolute maximum. For a motor, relay or LED strip, the pin "
        "switches a <b>transistor</b> and the transistor switches the load.",
    )


# ------------------------------------------------------------------ problem makers


def make_level(rng):
    v = F(rng.choice((F(46, 10), F(42, 10), F(35, 10), F(28, 10), F(22, 10), F(12, 10), F(8, 10), F(3, 10))))
    high, low = F(3), F(3, 2)
    assert high == F(5) * 6 / 10 and low == F(5) * 3 / 10
    if v > high:
        verdict = "it reads <b>HIGH</b>, being above 3 V."
    elif v < low:
        verdict = "it reads <b>LOW</b>, being below 1.5 V."
    else:
        verdict = "<b>neither reading is guaranteed</b>: it's in the band between them."
    return (
        f"An Uno input pin sits at {sig(v)} V. How does it read?",
        f"The thresholds are 60% and 30% of 5 V, 3 V and 1.5 V. At {sig(v)} V, {verdict}",
    )


# 10 concept cards + 1 problem = 11 cards.
PROBLEMS = (("logic-level", 1, make_level),)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
