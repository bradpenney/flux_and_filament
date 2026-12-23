"""Flashcards for i2c.md (I²C).

Concept cards follow the article's two ideas (open drain: pull down, never push up;
a clock wire and an address on every message), then SDA and SCL, the pull-ups and why
they're needed, START and STOP, ACK, 7- and 8-bit addresses, registers and voltage.
Problem cards are generated and exact: an MCP9808's address from its pins, the
allowed pull-up range for a bus capacitance, and decoding a positive MCP9808 reading.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, sig, variants

ARTICLE = Article(
    slug="i2c",
    title="I²C",
    topic="Communication",
    summary=(
        "SDA and SCL, open-drain outputs and pull-up resistors, choosing their value, the clock, START, STOP "
        "and ACK, 7-bit addresses, scanning a bus, and reading an MCP9808's temperature register."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "wires",
        "What are I²C's two wires, and where are they on an Uno?",
        "<b>SDA</b> (serial data, both directions) and <b>SCL</b> (serial clock), plus ground. On an Uno, <b>A4</b> "
        "(SDA) and <b>A5</b> (SCL), also brought out as SDA and SCL pins on the R3.",
    )
    yield Card(
        "open-drain",
        "What is an open-drain output, and why does I²C use it?",
        "One that can only <b>pull its pin LOW or let go</b>, never drive it HIGH; a pull-up resistor makes the HIGH. "
        "Two devices pulling LOW at once is harmless, so <b>nothing ever fights</b> on a shared wire.",
    )
    yield Card(
        "no-pullups",
        "An I²C sensor wired straight to A4 and A5 answers nothing. Why, most likely?",
        "<b>No pull-up resistors</b>: nothing lifts the lines HIGH, so there's no clean clock and no address. "
        "Breakout boards often include them; a bare chip never does. Next suspect: SDA and SCL swapped.",
    )
    yield Card(
        "pullup-range",
        "What limits an I²C pull-up's value at each end?",
        "<b>Too small</b>: a device can't hold the line below 0.4 V sinking 3 mA (at least 1.53 kΩ on 5 V). <b>Too "
        "large</b>: the bus capacitance charges too slowly (at most 1000 ns ÷ C at 100 kHz). 4.7 kΩ suits a short bus.",
    )
    yield Card(
        "clock",
        "How does I²C avoid serial's baud-rate agreement, and what speeds are common?",
        "The <b>controller drives SCL</b>, and the receiver reads SDA on each pulse whatever the speed: "
        "<b>100 kbit/s</b> standard mode, <b>400 kbit/s</b> fast mode.",
    )
    yield Card(
        "start-stop",
        "What are START and STOP on I²C?",
        "SDA may only change while SCL is LOW, so a change while SCL is <b>HIGH</b> is a marker: <b>SDA falling</b> is "
        "START, <b>SDA rising</b> is STOP.",
    )
    yield Card(
        "ack",
        "How does an I²C receiver acknowledge a byte?",
        "On a <b>ninth clock pulse</b> the sender lets go of SDA and the receiver <b>pulls it LOW</b>: ACK. SDA left "
        "HIGH is a NACK. Bytes travel most significant bit first.",
    )
    yield Card(
        "address",
        "What is in the first byte after every START?",
        "<b>Seven address bits</b> (128 addresses, 112 usable) and a <b>read/write bit</b>: 0 to write, 1 to read. "
        "Only the matching target ACKs.",
    )
    yield Card(
        "eight-bit",
        "A datasheet's I²C address doesn't work with Arduino's Wire library. Why might that be?",
        "It may be an <b>8-bit address</b> that includes the read/write bit, such as 0x30. Wire uses <b>7-bit</b> "
        "addresses: shift right by one (divide by 2), giving 0x18.",
    )
    yield Card(
        "registers",
        "How do you read a register from an I²C device like the MCP9808?",
        "<b>Write the register number</b>, end with no STOP (endTransmission(false)), then a <b>repeated START</b> and "
        "<b>requestFrom()</b> the bytes. The MCP9808's temperature is register 0x05, two bytes.",
    )
    yield Card(
        "voltage",
        "Why must I²C pull-ups go to the right voltage?",
        "They set the bus's <b>HIGH voltage</b>: 5 V pull-ups put 5 V on a 3.3 V-only sensor's pins. Pull up to the "
        "lower voltage, or use an I²C level shifter. Every device also needs its own address.",
    )


# ------------------------------------------------------------------ problem makers


def make_address(rng):
    pins = tuple(rng.choice((0, 1)) for _ in range(3))
    addr = 0b0011000 | (pins[0] << 2) | (pins[1] << 1) | pins[2]
    assert 0x18 <= addr <= 0x1F
    level = lambda b: "5 V" if b else "ground"
    return (
        f"An MCP9808 has A2 to {level(pins[0])}, A1 to {level(pins[1])} and A0 to {level(pins[2])}. What is its 7-bit "
        f"address?",
        f"<code>0011</code> then A2 A1 A0 = {pins[0]}{pins[1]}{pins[2]}: binary <code>0011{pins[0]}{pins[1]}{pins[2]}</code>, "
        f"<b>0x{addr:02X}</b> ({addr}).",
    )


def make_pullup(rng):
    c = F(rng.choice((50, 100, 150, 200, 300, 400)), 10 ** 12)
    rmin = (5 - F(4, 10)) / F(3, 1000)
    rmax = F(1000, 10 ** 9) / c
    ok = rmin <= 4700 <= rmax
    assert close(rmax * c, F(1, 10 ** 6))
    return (
        f"A 5 V I²C bus at 100 kHz has about {sig(c * 10 ** 12)} pF of capacitance. Using the ATmega328P's limits, what "
        f"pull-up range is allowed? Is 4.7 kΩ in it?",
        f"Minimum (5 − 0.4) ÷ 3 mA ≈ {si(rmin, 'Ω')}; maximum 1000 ns ÷ {sig(c * 10 ** 12)} pF = {si(rmax, 'Ω')}. "
        f"4.7 kΩ is <b>{'inside' if ok else 'outside'}</b> the range"
        + ("." if ok else ": use a smaller resistor, or shorten the bus."),
    )


def make_decode(rng):
    upper = rng.choice((0x01, 0x01, 0x00, 0x02))
    lower = rng.choice((0x58, 0x94, 0x40, 0xA8, 0x2C, 0xC0))
    t = F(upper * 16) + F(lower, 16)
    assert close(t * 16, upper * 256 + lower)
    return (
        f"An MCP9808 returns upper byte 0x{upper:02X} and lower byte 0x{lower:02X} (flags and sign clear). What is the "
        f"temperature?",
        f"Upper × 16 + lower ÷ 16 = {upper} × 16 + {lower} ÷ 16 = <b>{sig(t, 6)} °C</b>, in steps of 0.0625 °C.",
    )


# 11 concept cards + 3 problems = 14 cards.
PROBLEMS = (
    ("mcp9808-address", 1, make_address),
    ("pullup-range", 1, make_pullup),
    ("decode-mcp9808", 1, make_decode),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
