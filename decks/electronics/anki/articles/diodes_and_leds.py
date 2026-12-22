"""Flashcards for diodes_and_leds.md (Diodes and LEDs).

Concept cards follow the article's two ideas (a diode is a one-way valve with a nearly
fixed forward voltage; an LED's colour sets that voltage), then markings, reverse
breakdown, why an LED needs a resistor, the diode family, the jobs diodes do and the
diode test. Problem cards are generated and exact: sizing an LED resistor (rounded up
to E12), the current through a given resistor, a bridge rectifier's output, a Zener's
current, and the power a protection diode wastes.
"""

import math
from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, sig, variants

ARTICLE = Article(
    slug="diodes_and_leds",
    title="Diodes and LEDs",
    topic="Components",
    summary=(
        "The PN junction as a one-way valve, forward voltage and why colour sets it, sizing an LED "
        "resistor, the diode family, and the jobs diodes do: protection, rectification, Zeners, flyback."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "junction",
        "What happens at a PN junction when it is forward and reverse biased?",
        "<b>Forward</b> (positive on P): carriers are pushed toward the junction, the depletion zone shrinks, "
        "and current flows once the push is strong enough. <b>Reverse</b>: they're pulled away, the zone "
        "widens, and only a tiny leakage flows.",
    )
    yield Card(
        "markings",
        "How are a diode's and an LED's cathodes marked?",
        "On a diode, a <b>painted band</b>, matching the <b>bar</b> of the symbol. On an LED, the "
        "<b>shorter leg</b> and the <b>flat edge</b> of the rim; the longer leg is the anode. Current flows "
        "anode to cathode, the way the triangle points.",
    )
    yield Card(
        "forward-voltages",
        "Give typical forward voltages for silicon, Schottky and LED diodes.",
        "<b>Silicon</b> about 0.7 V. <b>Schottky</b> (metal to silicon) about 0.3 to 0.45 V. <b>LEDs</b> from "
        "under 2 V (red) to over 3 V (blue and white).",
    )
    yield Card(
        "steep",
        "Once a diode conducts, what does it behave like?",
        "Less like a resistor, more like a <b>small, fixed voltage drop</b>: its voltage changes by a fraction "
        "of a volt while the current changes many times over.",
    )
    yield Card(
        "led-reverse",
        "How much reverse voltage can a common 5 mm LED take, against a 1N4007 rectifier?",
        "An LED: only <b>5 V</b> (Kingbright). The 1N4001 to 1N4007 family blocks <b>50 V to 1,000 V</b>.",
    )
    yield Card(
        "colour",
        "Why does a blue LED need more voltage than a red one?",
        "Each electron crossing the junction gives up its energy as one photon, and a photon's energy is its "
        "colour: <b>bluer light carries more energy</b>, so each electron must be pushed through more volts.",
    )
    yield Card(
        "white",
        "What is a white LED, and why does it struggle on a 3.3 V supply?",
        "A <b>blue LED with a phosphor</b> that turns some of the blue to yellow, so it shares blue's forward "
        "voltage, about 3.2 to 3.3 V. On 3.3 V that leaves almost nothing for the resistor.",
    )
    yield Card(
        "why-resistor",
        "Why not feed an LED exactly its forward voltage and skip the resistor?",
        "The wall is too steep to stand on, and the forward voltage <b>falls as the LED warms</b>; a fixed "
        "voltage lets the current run away. The resistor turns the wall into a gentle slope.",
    )
    yield Card(
        "shared-resistor",
        "Why does each LED in parallel need its own resistor?",
        "Forward voltages differ slightly, and the one with the <b>lowest takes most of the current</b>, heats, "
        "and fails; then the next. One resistor per LED, or put the LEDs in series.",
    )
    yield Card(
        "family",
        "What is each member of the diode family built for?",
        "<b>Rectifier</b>: current and reverse voltage. <b>Small-signal</b>: speed. <b>Schottky</b>: low drop. "
        "<b>Zener</b>: a survivable reverse breakdown, used in reverse. <b>LED</b>: light. <b>Photodiode</b>: "
        "catching light. <b>Varactor</b>: a voltage-set capacitor.",
    )
    yield Card(
        "protection",
        "What are the two ways a diode protects a radio from reversed power leads?",
        "A diode <b>in series</b> with the positive lead blocks reverse current, at the cost of its forward "
        "drop. Or a fuse with a diode <b>across</b> the supply, cathode to positive: reversed, it shorts the "
        "supply and blows the fuse.",
    )
    yield Card(
        "rectification",
        "What is the difference between half-wave and full-wave rectification?",
        "<b>Half-wave</b>: one diode passes only the positive half-cycles, leaving pulsating DC. "
        "<b>Full-wave</b>: four diodes in a <b>bridge</b> steer both halves the same way, two forward drops "
        "below the peak.",
    )
    yield Card(
        "flyback",
        "What does a flyback diode do, and how is it connected?",
        "Connected across a relay or motor coil, <b>cathode to the positive side</b>, it does nothing in "
        "normal use and gives the coil's switch-off spike a harmless path, saving the transistor.",
    )
    yield Card(
        "diode-test",
        "What does a multimeter's diode test show for a good, shorted and open diode?",
        "Good: about <b>0.5 to 0.7 V</b> forward (Schottky 0.2 to 0.3, red LED about 1.7) and <b>OL</b> reversed. "
        "<b>Low both ways</b>: shorted. <b>OL both ways</b>: open.",
    )


# ------------------------------------------------------------------ problem makers

E12 = (10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82)
LEDS = (("red", F(185, 100)), ("green", F(22, 10)), ("blue", F(33, 10)))


def next_e12(r):
    """The smallest E12 value at or above r."""
    decade = 1
    while True:
        for base in E12:
            if base * decade >= r:
                return F(base * decade)
        decade *= 10


def make_size(rng):
    colour, vf = rng.choice(LEDS)
    v = F(rng.choice((5, 9, 12)))
    i = F(rng.choice((10, 15, 20)), 1000)
    exact = (v - vf) / i
    r = next_e12(exact)
    actual = (v - vf) / r
    assert r >= exact and actual <= i
    return (
        f"A {colour} LED ({sig(vf)} V forward) should run at {si(i, 'A')} from {si(v, 'V')}. What E12 resistor "
        f"do you choose, and what current does it give?",
        f"R = ({sig(v)} − {sig(vf)}) ÷ {si(i, 'A')} = {si(exact, 'Ω')}. Round <b>up</b> to <b>{si(r, 'Ω')}</b>, "
        f"giving ({sig(v)} − {sig(vf)}) ÷ {si(r, 'Ω')} = <b>{si(actual, 'A')}</b>.",
    )


def make_current(rng):
    colour, vf = rng.choice(LEDS)
    v = F(rng.choice((5, 9))) if colour == "blue" else F(rng.choice((F(33, 10), 5, 9)))
    r = F(rng.choice((150, 220, 330, 470)))
    i = (v - vf) / r
    assert close(i * r + vf, v)
    return (
        f"A {colour} LED ({sig(vf)} V forward) is fed from {si(v, 'V')} through {si(r, 'Ω')}. What current flows?",
        f"The resistor gets what the LED doesn't take: I = ({sig(v)} − {sig(vf)}) ÷ {si(r, 'Ω')} = "
        f"<b>{si(i, 'A')}</b>.",
    )


def make_bridge(rng):
    rms = rng.choice((6, 9, 12, 18, 24))
    peak = rms * math.sqrt(2)
    out = peak - 2 * 0.7
    assert abs((out + 1.4) / math.sqrt(2) - rms) < 1e-9
    return (
        f"A bridge rectifier of silicon diodes (0.7 V each) is fed {rms} V AC RMS. Roughly what is the peak DC "
        f"output?",
        f"The AC peaks at {rms} × √2 ≈ {sig(peak)} V. Current passes through <b>two</b> diodes each half-cycle: "
        f"{sig(peak)} − 1.4 ≈ <b>{sig(out)} V</b>.",
    )


def make_zener(rng):
    v = F(rng.choice((9, 12)))
    r = F(rng.choice((390, 470, 680, 1000)))
    vz = F(51, 10)
    i = (v - vz) / r
    assert close(i * r, v - vz)
    return (
        f"A 5.1 V Zener (1N4733A) is fed from {si(v, 'V')} through {si(r, 'Ω')}. What current flows in the "
        f"resistor, to be shared by the Zener and its load?",
        f"The resistor drops {sig(v)} − 5.1 = {si(v - vz, 'V')}, so it passes {si(v - vz, 'V')} ÷ {si(r, 'Ω')} = "
        f"<b>{si(i, 'A')}</b>.",
    )


def make_loss(rng):
    i = F(rng.choice((5, 8, 10, 15, 20)))
    vd, kind = rng.choice(((F(9, 10), "silicon"), (F(45, 100), "Schottky")))
    p = vd * i
    assert close(p / i, vd)
    return (
        f"A mobile radio draws {si(i, 'A')} through a series {kind} protection diode with a {sig(vd)} V drop. "
        f"How much power does the diode waste?",
        f"P = V × I = {sig(vd)} V × {si(i, 'A')} = <b>{si(p, 'W')}</b>, as heat"
        + (", and the radio gets that much less supply." if kind == "silicon" else ": half a silicon diode's.")
        ,
    )


# 14 concept cards + 5 problems = 19 cards.
PROBLEMS = (
    ("led-resistor", 1, make_size),
    ("led-current", 1, make_current),
    ("bridge-output", 1, make_bridge),
    ("zener-current", 1, make_zener),
    ("protection-loss", 1, make_loss),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
