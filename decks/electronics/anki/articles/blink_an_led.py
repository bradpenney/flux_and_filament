"""Flashcards for blink_an_led.md (Blink an LED).

Concept cards follow the article's two stages (prove the toolchain on the built-in LED,
then wire your own), the code, the upload command, how to know it's working and the
troubleshooting symptoms. One problem card is generated and exact: the delay() for a
given blink rate with equal on and off times.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, sig, variants

ARTICLE = Article(
    slug="blink_an_led",
    title="Blink an LED",
    topic="Microcontrollers",
    summary=(
        "Proving the toolchain on the built-in LED, then wiring and blinking your own on pin 3: the "
        "circuit, delay(), uploading with arduino-cli, and what each failure looks like."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "why-blink",
        "Why is blinking an LED the first program on a new microcontroller?",
        "One blinking light proves the <b>whole chain</b> works: the circuit is wired right, the board is talking "
        "to the computer, and your compiled code is running on the chip.",
    )
    yield Card(
        "stage-one",
        "Why blink the built-in LED before wiring anything?",
        "It needs no wiring (it's <b>LED_BUILTIN</b>, on pin 13), so if it blinks the board and toolchain work, "
        "and <b>any later problem is in the wiring</b>.",
    )
    yield Card(
        "delay",
        "What does delay(1000) do in the blink sketch, and why is it needed?",
        "It pauses the program for <b>1000 milliseconds</b>, one second, so each state lasts long enough to see. "
        "Without it the LED switches far too fast to notice.",
    )
    yield Card(
        "circuit",
        "What is the external LED circuit, and which way round does the LED go?",
        "<b>Pin 3 → 220 Ω resistor → LED → GND.</b> The <b>longer leg (anode)</b> faces the pin; the cathode side "
        "has the flat edge on the rim. The resistor can sit on either side of the LED.",
    )
    yield Card(
        "folder",
        "What naming rule must a sketch's folder follow?",
        "The folder and the <b>.ino file must share a name</b>: Blink/Blink.ino.",
    )
    yield Card(
        "upload",
        "What arduino-cli command compiles and uploads a sketch to an Uno?",
        "From inside the sketch folder: <b>arduino-cli compile --upload -p PORT --fqbn arduino:avr:uno .</b>, "
        "with the port from <b>arduino-cli board list</b>.",
    )
    yield Card(
        "working",
        "What three things confirm the external blink is working?",
        "It blinks <b>evenly</b>, a second on and a second off; the brightness is <b>clear and steady</b> (about "
        "14 mA for red); and the on-board <b>L LED has stopped</b>, because the new code replaced the old.",
    )
    yield Card(
        "no-light",
        "The LED doesn't light at all, though the upload worked. What's the most likely cause?",
        "It's <b>in backwards</b>: it only conducts one way. Flip it so the longer leg faces the pin. At 5 V it "
        "survives being reversed, since a typical LED is rated for 5 V in reverse.",
    )
    yield Card(
        "flare",
        "The LED flares brightly, then dies. What happened?",
        "The <b>resistor is missing or bypassed</b>: too much current burned the LED out. Add the 220 Ω and "
        "replace the LED.",
    )
    yield Card(
        "stage-two-fails",
        "Stage 1 blinked, but your own LED does nothing. Where do you look?",
        "The <b>wiring and the code disagree about the pin</b>: the jumper must be in the same pin number the code "
        "drives. A failed upload, by contrast, is a toolchain problem: check the port and permissions.",
    )


# ------------------------------------------------------------------ problem makers


def make_rate(rng):
    rate = rng.choice((F(1, 2), F(1), F(2), F(4), F(5), F(10)))
    period_ms = 1000 / rate
    each = period_ms / 2
    assert close(2 * each * rate, 1000)
    when = {F(1, 2): "once every 2 seconds", F(1): "once a second", F(2): "twice a second"}.get(
        rate, f"{sig(rate)} times a second")
    return (
        f"You want the LED to blink {when}, with equal on and off times. "
        f"What value goes in each delay()?",
        f"One blink takes {sig(period_ms)} ms, half on and half off: <b>delay({sig(each)})</b> after each "
        f"digitalWrite().",
    )


# 10 concept cards + 1 problem = 11 cards.
PROBLEMS = (("blink-rate", 1, make_rate),)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
