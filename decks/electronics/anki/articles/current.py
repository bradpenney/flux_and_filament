"""Flashcards for current.md (Current).

Concept cards follow the article's two ideas (current is a rate; current is never used
up), then junctions, direction, AC and DC, measuring in series, and the body's
thresholds. Problem cards are generated and exact: charge from current and time,
battery life from capacity, and Kirchhoff's current law at a junction.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, sig, variants

ARTICLE = Article(
    slug="current",
    title="Current",
    topic="Circuit Foundations",
    summary=(
        "Current as coulombs per second, never used up around a loop; junctions, conventional "
        "direction, capacity as current × time, measuring in series, and the currents that hurt."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "ampere",
        "What is an ampere?",
        "A current of <b>one coulomb of charge passing a point every second</b>. Hobby circuits "
        "work in milliamps: 20 mA is 0.020 coulombs per second.",
    )
    yield Card(
        "never-used-up",
        "A meter before an LED and one after it read the same current. What is the LED taking?",
        "<b>Energy, not charge.</b> Every coulomb that enters a component leaves it, so the current "
        "is the same everywhere in a single loop; each coulomb just carries less energy after the LED.",
    )
    yield Card(
        "kirchhoff",
        "What does Kirchhoff's current law say?",
        "<b>Whatever flows into a junction must flow out of it.</b> A current splits between "
        "branches and adds back up where they rejoin.",
    )
    yield Card(
        "conventional",
        "Which way does conventional current flow, and which way do the electrons go?",
        "Conventional current flows from <b>+ to −</b>, a convention from the 1700s. Electrons, "
        "which are negative, actually drift from <b>− to +</b>. Both give the same answers; every "
        "schematic uses the convention.",
    )
    yield Card(
        "ac-dc",
        "What is the difference between DC and AC?",
        "<b>Direct current</b> flows steadily one way, as from a battery. <b>Alternating current</b> "
        "reverses direction many times a second: 60 cycles a second from a Canadian outlet.",
    )
    yield Card(
        "capacity-rate",
        "Why does a battery deliver less of its rated capacity when it's drained hard?",
        "Capacity depends on the drain. Energizer's AA gives about 2,500 mAh at 100 mA but only "
        "about <b>1,500 mAh at 500 mA</b>: batteries deliver less of their charge when drained fast.",
    )
    yield Card(
        "measure-series",
        "How is a multimeter connected to measure current?",
        "<b>In series</b>: break the circuit and let the meter close the gap, so all the current "
        "flows through it, with the red lead moved to the current jack (mA or A).",
    )
    yield Card(
        "blown-meter",
        "Why does putting a meter's probes across a battery while the lead is in the current jack "
        "blow its fuse?",
        "On current, the meter has a <b>very low resistance</b>, close to a plain wire. Across a "
        "battery it becomes a near-short, a large current rushes through it, and the fuse blows. "
        "Move the lead back to the voltage jack straight away.",
    )
    yield Card(
        "body",
        "Give NIOSH's body-current thresholds for 1 mA, 16 mA, 20 mA and 100 mA (60 Hz AC).",
        "<b>1 mA</b> barely perceptible; <b>16 mA</b> the most an average man can grip and still "
        "let go; <b>20 mA</b> paralysis of the breathing muscles; <b>100 mA</b> ventricular "
        "fibrillation.",
    )
    yield Card(
        "pin-limit",
        "What are the Arduino Uno's current limits, per pin and for the chip?",
        "<b>40 mA</b> absolute maximum from one pin, and <b>200 mA</b> through the whole chip. "
        "A motor or a long LED strip on a pin destroys it.",
    )


# ------------------------------------------------------------------ problem makers


def make_charge(rng):
    i = F(rng.choice((F(1, 2), 1, 2, 3, 5)))
    seconds, label = rng.choice(((30, "30 seconds"), (60, "one minute"), (120, "two minutes"),
                                 (600, "ten minutes")))
    q = i * seconds
    assert close(q / seconds, i)
    return (
        f"A motor draws {si(i, 'A')} for {label}. How many coulombs pass through it?",
        f"{si(i, 'A')} means {sig(i)} coulombs per second, so Q = I × t = {si(i, 'A')} × "
        f"{seconds} s = <b>{q:,} C</b>",
    )


def make_battery_life(rng):
    hours = rng.choice((10, 12, 20, 24, 40, 50))
    ma = rng.choice((20, 25, 40, 50, 100))
    cap = hours * ma
    if cap > 3000 or cap < 200:
        return make_battery_life(rng)
    assert F(cap, ma) == hours
    return (
        f"A project draws a steady {ma} mA from a battery rated at {cap:,} mAh. Roughly how long will "
        f"it last?",
        f"Capacity is current × time, so t = {cap:,} mAh ÷ {ma} mA = <b>about {hours} hours</b>. "
        f"A light, steady load comes close; a heavy one gets less.",
    )


def make_junction(rng):
    a = rng.choice((5, 10, 15, 20, 25))
    b = rng.choice((5, 10, 15, 20, 30))
    c = rng.choice((5, 10, 20, 25))
    total = a + b + c
    assert total - a - b == c
    return (
        f"A wire carrying {total} mA splits into three branches. Two carry {a} mA and {b} mA. What "
        f"does the third carry?",
        f"Current in = current out: {total} − {a} − {b} = <b>{c} mA</b>",
    )


# 10 concept cards + 3 problems = 13 cards.
PROBLEMS = (
    ("charge-from-current", 1, make_charge),
    ("battery-life", 1, make_battery_life),
    ("junction", 1, make_junction),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
