"""Flashcards for pull_resistors.md (Pull-up and Pull-down Resistors).

Concept cards follow the article: why a bare input floats, pull-down and pull-up and
their logic, INPUT_PULLUP and the Uno's pull-ups-only chip, choosing the value,
debouncing, and where pull resistors appear again. One problem card is generated and
exact: the current and heat in a pull resistor while the button is held.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, sig, variants

ARTICLE = Article(
    slug="pull_resistors",
    title="Pull-up and Pull-down Resistors",
    topic="Microcontrollers",
    summary=(
        "Why a bare input floats, pull-down and pull-up resistors and their logic, INPUT_PULLUP, "
        "choosing 10 kΩ, and debouncing a button's contacts."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "floating",
        "Why does a bare input pin float?",
        "It draws almost no current and only <b>listens</b>, so with nothing holding it at a real voltage it "
        "reports stray fields picked up like an antenna: from mains wiring, nearby wires, even your hand.",
    )
    yield Card(
        "pull-down",
        "How does a pull-down resistor work, and what do the readings mean?",
        "It ties the pin to <b>ground</b>: open, it rests <b>LOW</b>; the button connects it to 5 V, so pressed "
        "reads <b>HIGH</b>. Pressed means HIGH.",
    )
    yield Card(
        "pull-up",
        "How does a pull-up resistor work, and what do the readings mean?",
        "It ties the pin to the <b>supply</b>: open, it rests <b>HIGH</b>; the button connects it to ground, so "
        "pressed reads <b>LOW</b>. The logic is inverted.",
    )
    yield Card(
        "who-decides",
        "With a pull resistor and a button, what decides each of the pin's two states?",
        "The <b>resistor sets the resting state</b>; the <b>button sets the other one</b>.",
    )
    yield Card(
        "input-pullup",
        "What does pinMode(2, INPUT_PULLUP) do?",
        "Switches on a pull-up <b>built into the chip</b>, 20 to 50 kΩ to 5 V on the ATmega328P, so a button to "
        "ground needs <b>no external resistor</b>. It's why pull-ups are the common choice.",
    )
    yield Card(
        "uno-no-pulldown",
        "Can an Uno use an internal pull-down?",
        "<b>No.</b> The ATmega328P has internal pull-<b>ups</b> only, so a pull-down is always external. The "
        "ESP32 and RP2040 offer both, with INPUT_PULLDOWN.",
    )
    yield Card(
        "value",
        "Why is 10 kΩ the everyday pull resistor, and what goes wrong either side of it?",
        "<b>Too small</b> wastes current while pressed (100 Ω on 5 V: 50 mA, a quarter watt). <b>Too large</b> "
        "(10 MΩ) is so weak that noise wins and the pin floats again. <b>10 kΩ</b> passes 0.5 mA and holds firm.",
    )
    yield Card(
        "bounce",
        "A pin with a pull resistor is steady, yet one press counts as several. Why, and what's the fix?",
        "The contacts <b>bounce</b>, touching and springing apart for a few milliseconds. <b>Debounce</b> in "
        "software: believe a change only after it holds, about 50 ms in Arduino's Debounce example.",
    )
    yield Card(
        "elsewhere",
        "Where else do pull resistors appear?",
        "<b>I²C lines</b>, which require pull-ups so every device sees a clean HIGH when no one talks, and "
        "<b>reset and enable pins</b> that must sit in a known state at power-on.",
    )


# ------------------------------------------------------------------ problem makers


def make_waste(rng):
    v = rng.choice((F(5), F(33, 10)))
    r = F(rng.choice((100, 220, 470, 1000, 4700, 10_000)))
    i = v / r
    p = v * v / r
    assert close(p, i * v)
    return (
        f"A {si(r, 'Ω')} pull-down sits on a {sig(v)} V input. While the button is held, how much current does it "
        f"pass, and how much heat does it make?",
        f"It has the full supply across it: I = {sig(v)} V ÷ {si(r, 'Ω')} = <b>{si(i, 'A')}</b>, and P = V² ÷ R "
        f"= <b>{si(p, 'W')}</b>.",
    )


# 9 concept cards + 1 problem = 10 cards.
PROBLEMS = (("pull-current", 1, make_waste),)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
