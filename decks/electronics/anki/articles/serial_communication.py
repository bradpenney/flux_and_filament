"""Flashcards for serial_communication.md (Serial Communication).

Concept cards follow the article's two ideas (one bit at a time in an 8N1 frame; no
clock, only an agreed baud rate), then ASCII, the UART, the 5% margin, wiring, voltage
levels, the Uno's pins 0 and 1, and reading serial. Problem cards are generated and
exact: a character's bits in the order they leave TX, bit time and characters per
second at a baud rate, and how long a line takes to send.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, variants

ARTICLE = Article(
    slug="serial_communication",
    title="Serial Communication",
    topic="Communication",
    summary=(
        "Characters as ASCII bytes, the UART's 8N1 frame, baud rate and what speed costs, why there's no "
        "clock and how much mismatch a link survives, wiring TX to RX, voltage levels, and reading serial."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "ascii",
        "How does text travel down a wire?",
        "Each character becomes a number from <b>ASCII</b> (A is 65, the digit 0 is 48, a space 32), and each "
        "number travels as one <b>byte</b> of eight bits, HIGH or LOW.",
    )
    yield Card(
        "frame",
        "What is an 8N1 frame?",
        "The line rests <b>HIGH</b>; a <b>start bit</b> (LOW), <b>eight data bits least significant first</b>, "
        "<b>no parity</b>, and <b>one stop bit</b> (HIGH). Ten bits per character; Serial.begin()'s default.",
    )
    yield Card(
        "baud",
        "What is the baud rate, and what does 9600 baud carry?",
        "<b>Bits per second</b> on the line. At 9600 baud a bit lasts about <b>104 µs</b>; with ten bits per 8N1 "
        "character, that's <b>960 characters a second</b>.",
    )
    yield Card(
        "no-clock",
        "With no clock wire, how does a serial receiver know when to read each bit?",
        "Both ends <b>agree the baud rate in advance</b>. The receiver times from the <b>start bit's falling edge</b>, "
        "samples each bit near its middle, and starts afresh on every character.",
    )
    yield Card(
        "garble",
        "Why does a serial monitor at the wrong speed show a screen of symbols?",
        "Its samples land in the <b>wrong bits</b>: at 19200 an A reads as byte 6 with a framing error, at 4800 as "
        "252 (ü). The data is fine; the receiver's timing isn't.",
    )
    yield Card(
        "margin",
        "How far can two serial clocks disagree, and why?",
        "About <b>5%</b>. The stop-bit sample comes 9.5 bit times after the start edge and must land within half a "
        "bit: half in 9.5. The Uno's 16 MHz clock makes 9600 within 0.2% but 115200 2.1% off.",
    )
    yield Card(
        "wiring",
        "How do you wire serial between two boards?",
        "<b>TX to RX, RX to TX</b>, and <b>ground to ground</b>. TX to TX joins two transmitters with nothing "
        "listening; without a shared ground the HIGHs have no common reference.",
    )
    yield Card(
        "pins-0-1",
        "Why leave an Uno's pins 0 and 1 free?",
        "They carry the <b>USB serial link</b> (0 RX, 1 TX) that the serial monitor and <b>uploads</b> use. Anything "
        "connected there can cause failed uploads.",
    )
    yield Card(
        "levels",
        "How do you connect a 5 V Uno's serial to a 3.3 V module, and what about RS-232?",
        "Uno TX to module RX through a <b>divider</b> (1 kΩ over 2 kΩ: 3.33 V); module TX straight to the Uno, "
        "since 3.3 V clears its 3 V threshold. <b>RS-232</b> runs at ±12 V: always through a converter.",
    )
    yield Card(
        "reading",
        "How does a sketch read what's typed into the serial monitor?",
        "Bytes wait in a <b>64-byte receive buffer</b>. <b>Serial.available()</b> says how many; <b>Serial.read()</b> "
        "takes the oldest. '1' in quotes is the character, ASCII 49, not the number 1.",
    )


# ------------------------------------------------------------------ problem makers


def make_bits(rng):
    ch = rng.choice("ABCHKMZaz0")
    code = ord(ch)
    bits = format(code, "08b")
    order = bits[::-1]
    assert int(order[::-1], 2) == code
    return (
        f"The character <b>{ch}</b> is ASCII {code}. What are its eight bits, and in what order do they leave the TX pin?",
        f"{code} is <b>{bits}</b>. Least significant bit first: <b>{', '.join(order)}</b>, between a LOW start bit "
        f"and a HIGH stop bit.",
    )


def make_rate(rng):
    baud = rng.choice((1200, 4800, 9600, 19200, 38400, 57600, 115200))
    t = F(1, baud)
    cps = F(baud, 10)
    assert close(cps * 10 * t, 1)
    return (
        f"At {baud:,} baud with 8N1, how long is one bit, and how many characters a second can the line carry?",
        f"1 ÷ {baud:,} ≈ <b>{si(t, 's')}</b> per bit. Ten bits a character: {baud:,} ÷ 10 = <b>{int(cps):,} characters "
        f"a second</b>.",
    )


def make_line(rng):
    baud = rng.choice((9600, 19200, 115200))
    chars = rng.choice((12, 25, 39, 64, 80))
    t = F(chars * 10, baud)
    assert close(t * baud / 10, chars)
    return (
        f"A sketch prints a {chars}-character line (line ending included) at {baud:,} baud, 8N1. How long does it take "
        f"to send?",
        f"{chars} characters × 10 bits = {chars * 10} bits, ÷ {baud:,} = <b>{si(t, 's')}</b>.",
    )


# 10 concept cards + 3 problems = 13 cards.
PROBLEMS = (
    ("character-bits", 1, make_bits),
    ("bit-time", 1, make_rate),
    ("line-time", 1, make_line),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
