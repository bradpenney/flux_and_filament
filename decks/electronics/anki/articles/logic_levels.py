"""Flashcards for logic_levels.md (3.3 V and 5 V).

Cards from the ATmega328P datasheet (VIH 0.6 VCC, VIL 0.3 VCC, VCC + 0.5 V maximum), the ESP32 datasheet (VOH 2.64 V
at 3.3 V), the RP2040 and RP2350 datasheets (fault-tolerant pins, 5.5 V with IOVDD powered), TI's 74LVC125A,
74AHCT125 and TXB0108 datasheets, Philips AN97055 (the one-MOSFET shifter), and Microchip's 3V Tips 'n Tricks
(clamp-diode current).
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="logic_levels",
    title="3.3 V and 5 V",
    topic="Communication",
    summary="Thresholds and noise margins, absolute maximums and clamp diodes, and which level translator suits which signal.",
    status="published",
)


def cards():
    yield Card("voh-vih", "V<sub>OH</sub> and V<sub>IH</sub>: which belongs to the driver and which to the receiver?",
               "V<sub>OH</sub> is the lowest HIGH a <b>driver</b> guarantees; V<sub>IH</sub> is the lowest voltage a "
               "<b>receiver</b> guarantees to read as HIGH.")
    yield Card("margin", "HIGH noise margin?", "V<sub>OH</sub> − V<sub>IH</sub>. It must be <b>positive</b> for a guaranteed connection.")
    yield Card("uno-thresholds", "ATmega328P at 5 V: reads HIGH from, and LOW below?",
               "HIGH from <b>3.0 V</b> (0.6 × V<sub>CC</sub>), LOW at or below <b>1.5 V</b> (0.3 × V<sub>CC</sub>).")
    yield Card("esp32-uno", "Is an ESP32's HIGH guaranteed to read as HIGH on an Uno?",
               "<b>No.</b> It guarantees 2.64 V; the Uno needs 3.0 V. Lightly loaded it sits near 3.3 V and usually works.")
    yield Card("abs-max", "Highest voltage on an ATmega328P or RP2040 pin?", "The supply <b>+ 0.5 V</b> (absolute maximum).")
    yield Card("clamp", "Where does the current go when 5 V drives a 3.3 V input?",
               "Through the pin's upper <b>clamp diode</b> into the 3.3 V rail, which it can lift above 3.3 V.")
    yield Card("unpowered", "Why power the 3.3 V side before driving its inputs?",
               "An unpowered chip's rail sits near 0 V, so its clamp diodes conduct and the signal <b>powers the chip</b> through them.")
    yield Card("rp2350", "When are the RP2350's fault-tolerant pins 5 V tolerant?",
               "Up to 5.5 V only while <b>IOVDD is powered</b> at 3.3 V; not the analog pins GPIO26 to 29.")
    yield Card("lvc", "Which buffer shifts 5 V down to 3.3 V, and how is it powered?",
               "<b>74LVC125A</b> at 3.3 V: inputs accept up to 5.5 V.")
    yield Card("ahct", "Which buffer shifts 3.3 V up to 5 V, and why does it work?",
               "<b>74AHCT125</b> at 5 V: TTL-compatible inputs read HIGH from 2.0 V.")
    yield Card("mosfet", "The one-MOSFET shifter: where do gate, source and drain go?",
               "Gate to the <b>low supply</b>, source to the low side, drain to the high side, a pull-up on each side.")
    yield Card("txb", "TXB0108 or TXS0108E for I²C?",
               "<b>TXS0108E.</b> TI says the TXB0108 shouldn't be used where an open-drain driver shares the line.")
