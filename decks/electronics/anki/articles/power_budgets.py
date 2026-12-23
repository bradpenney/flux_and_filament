"""Flashcards for power_budgets.md (Power Budgets).

Cards from Arduino's Uno Rev3 page (polyfuse 500 mA, 3V3 50 mA, 7-12 V) and tech specs (20 mA per pin), the
ATmega328P datasheet (40 mA per pin, 200 mA VCC/GND, power-down current), the SPX1117 datasheet (800 mA, 125 C
junction, 46-72 C/W by copper area), and the USB 2.0 power rules via Wikipedia's USB hardware article.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="power_budgets",
    title="Power Budgets",
    topic="Power",
    summary="Adding up every load's current, checking it against each limit on its path, and estimating run time.",
    status="published",
)


def cards():
    yield Card("budget", "What is a power budget?",
               "Every load's current, per rail, checked against every limit on its path. The <b>lowest</b> limit wins.")
    yield Card("peak", "Typical or peak current: which sizes the wires, supply and fuse?",
               "The <b>peak</b>, such as a motor's stall current. The typical current sets heat and run time.")
    yield Card("chip-rail", "A relay coil fed through a transistor: does it count against the chip's budget?",
               "<b>No</b>, only the rail's. Pin-fed loads count against both.")
    yield Card("pin", "ATmega328P: current per pin, and through the whole chip?",
               "<b>20 mA</b> recommended, <b>40 mA</b> absolute maximum per pin; <b>200 mA</b> through VCC and GND.")
    yield Card("usb", "How much may a USB 2.0 device draw, before and after it's configured?",
               "<b>100 mA</b> (one unit load) before; up to <b>500 mA</b> after.")
    yield Card("polyfuse", "What does the Uno's polyfuse do?",
               "Breaks the USB connection above <b>500 mA</b>, and reconnects once the overload is removed.")
    yield Card("3v3", "Maximum current from the Uno's 3V3 pin?", "<b>50 mA</b>.")
    yield Card("reg-heat", "Heat in a linear regulator?", "P = (V<sub>in</sub> − V<sub>out</sub>) × I.")
    yield Card("reg-12v", "Why does a 12 V adapter give less 5 V current on an Uno than a 9 V one?",
               "The regulator drops 7 V instead of 4 V, so the same heat limit allows less current: roughly 200–310 mA "
               "vs 350–540 mA in a 25 °C room.")
    yield Card("thetaja", "What sets a regulator's junction-to-air thermal resistance on a board?",
               "The <b>copper</b> around it: the SPX1117 measured 46 °C/W with lots, 72 °C/W with little.")
    yield Card("runtime", "Battery run time?",
               "Capacity ÷ <b>average</b> current: an upper bound, since capacity falls at higher currents.")
    yield Card("sleep", "Awake 1 s in 60 at 20 mA: why does the sleep current matter so much?",
               "It flows <b>59 s</b> of every 60. At 0.1 mA the average is 0.43 mA; at 10 mA it's 10.2 mA.")
