"""Flashcards for spi.md (SPI).

Concept cards follow the article's two ideas (every transfer is a swap between two
shift registers; a chip-select wire per device replaces the address), then the four
signals and Uno pins, why reading means sending, tristate CIPO, speed, the missing
acknowledgement, clock modes and choosing a bus. Problem cards are generated and exact:
pins needed for a number of devices, and decoding an MCP3008 reading.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, sig, variants

ARTICLE = Article(
    slug="spi",
    title="SPI",
    topic="Communication",
    summary=(
        "SCK, COPI, CIPO and chip select, every transfer a swap between shift registers, why reading means "
        "sending, speed without acknowledgement, clock modes, and reading an MCP3008 converter."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "signals",
        "Name SPI's four signals, and their Uno pins.",
        "<b>SCK</b> clock (13), <b>COPI</b> controller out (11), <b>CIPO</b> controller in (12), and an active-LOW "
        "<b>CS</b> per device (usually 10, any free pin). Older names: MOSI, MISO, SS.",
    )
    yield Card(
        "swap",
        "Why is every SPI transfer a swap?",
        "Controller and device each hold a byte in a <b>shift register</b>, wired in a ring. Every clock moves one "
        "bit each way, so after eight pulses they've <b>traded bytes</b>: full duplex.",
    )
    yield Card(
        "send-to-read",
        "Why must an SPI controller send a byte to read one?",
        "Bits only move when the controller <b>pulses the clock</b>, and every pulse also shifts one of its own bits "
        "out. So it sends zeros just to clock the answer back: <b>SPI.transfer()</b> sends and returns at once.",
    )
    yield Card(
        "chip-select",
        "How does SPI pick a device without addresses?",
        "Each device has its own <b>chip-select</b> wire. Pulling it <b>LOW</b> tells that device the clock pulses are "
        "for it; the rest ignore the clock.",
    )
    yield Card(
        "tristate",
        "What must deselected SPI devices do with CIPO, and why?",
        "<b>Let go of it</b>, leaving their output high-impedance (tristate). Otherwise several would drive the "
        "shared line at once and fight.",
    )
    yield Card(
        "speed",
        "Why can SPI run so much faster than I²C?",
        "Its outputs <b>drive actively both ways</b> instead of waiting for a pull-up to lift the line. The Uno runs "
        "SPI at up to <b>8 MHz</b>, half its 16 MHz clock, against I²C's 400 kbit/s.",
    )
    yield Card(
        "no-ack",
        "An SPI sensor returns all 1s (1023) even with 0 V on its input. What's likely?",
        "SPI has <b>no acknowledgement</b>, so a <b>disconnected or unpowered device</b> just returns whatever CIPO "
        "floats at. Also suspect the <b>wrong clock mode</b> or COPI and CIPO swapped.",
    )
    yield Card(
        "modes",
        "What are SPI's clock modes?",
        "<b>CPOL</b> (clock rests LOW or HIGH) and <b>CPHA</b> (read on the first or second edge) give <b>modes 0 to "
        "3</b>. Mode 0, resting LOW and read on rising edges, is most common. A wrong mode is SPI's wrong baud rate.",
    )
    yield Card(
        "unused-cs",
        "Why set every chip-select pin HIGH at the very start of a sketch?",
        "A <b>floating CS</b> can select a device by accident, and two selected devices fight over CIPO.",
    )
    yield Card(
        "choosing",
        "When do you choose serial, I²C or SPI?",
        "<b>Serial</b> to talk to a computer or a GPS or Bluetooth module. <b>I²C</b> saves pins: many sensors on two "
        "wires. <b>SPI</b> saves time: SD cards, colour displays, fast converters.",
    )


# ------------------------------------------------------------------ problem makers


def make_pins(rng):
    n = rng.choice((2, 3, 4, 5, 6))
    spi = 3 + n
    assert spi - n == 3
    return (
        f"How many Uno pins does SPI need for {n} devices? How many would I²C need?",
        f"SPI: 3 shared (SCK, COPI, CIPO) + {n} chip selects = <b>{spi} pins</b>. I²C: <b>2 pins</b>, as long as every "
        f"device has its own address.",
    )


def make_mcp3008(rng):
    high = rng.choice((0b10110001, 0b00000010, 0b11111100, 0b01000011, 0b10010000))
    low = rng.choice((0b01100100, 0b00000000, 0b11111111, 0b10000000, 0b00110010))
    code = ((high & 0x03) << 8) | low
    v = F(code * 5, 1024)
    assert 0 <= code <= 1023 and close(v * 1024 / 5, code)
    return (
        f"An MCP3008 returns second byte <code>0b{high:08b}</code> and third byte <code>0b{low:08b}</code>. What is the "
        f"10-bit result, and the voltage with a 5 V reference?",
        f"Only the second byte's bottom two bits count: <code>{high & 0x03:02b}</code>, then the third byte: "
        f"{(high & 0x03) * 256} + {low} = <b>{code}</b>. Volts: {code} × 5 ÷ 1024 ≈ <b>{sig(v, 4)} V</b>.",
    )


# 10 concept cards + 2 problems = 12 cards.
PROBLEMS = (
    ("count-pins", 1, make_pins),
    ("decode-mcp3008", 1, make_mcp3008),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
