"""Flashcards for magnetism.md (Magnetism and Electromagnetism).

Concept cards follow the article's two ideas (magnets and their fields; electricity
and magnetism are one force), then transformers, their losses, isolation, and the road
to radio. Problem cards are generated and exact: a transformer's secondary voltage
from its turns, its current from power in = power out, and a load's impedance seen
through it (the turns ratio squared).
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, sig, variants

ARTICLE = Article(
    slug="magnetism",
    title="Magnetism and Electromagnetism",
    topic="Circuit Foundations",
    summary=(
        "Magnetic fields and poles, kinds of magnets, Ørsted's current-made field and the "
        "electromagnet, Faraday's induction, and transformers: turns, current, impedance and losses."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "field-lines",
        "What rules do magnetic field lines follow?",
        "Outside the magnet they <b>leave the north pole and enter the south</b>, closing through the "
        "magnet; they <b>never cross</b>; and they <b>crowd together where the field is strong</b>, "
        "at the poles.",
    )
    yield Card(
        "earth-pole",
        "A compass's N end points north. So what kind of magnetic pole is near the geographic North Pole?",
        "A magnetic <b>south</b> pole, because unlike poles attract. The names are older than the physics.",
    )
    yield Card(
        "pairs",
        "Cut a bar magnet in half. What do you get?",
        "<b>Two smaller magnets</b>, each with its own north and south pole. Poles always come in pairs.",
    )
    yield Card(
        "kinds",
        "What are the three kinds of magnet?",
        "<b>Permanent</b> (ferrite, alnico, neodymium: keep their magnetism for years), "
        "<b>temporary</b> (soft iron or steel, magnetic only while in a field) and "
        "<b>electromagnets</b> (a coil carrying current, switched with the current).",
    )
    yield Card(
        "oersted",
        "What did Ørsted find in 1820, and which way does the field circle a wire?",
        "<b>A current makes a magnetic field.</b> By the right-hand rule: thumb along the conventional "
        "current, and the fingers curl the way the field circles.",
    )
    yield Card(
        "electromagnet",
        "Why does a coil of wire around a nail pick up paper clips, and how do you make it stronger?",
        "Each turn's field adds, so the coil makes a field like a bar magnet's, and the iron core "
        "multiplies it. <b>More turns, more current, or a better iron core</b> make it stronger.",
    )
    yield Card(
        "faraday",
        "What did Faraday find in 1831?",
        "<b>Electromagnetic induction</b>: a magnetic field induces a voltage, but <b>only while it's "
        "changing</b>. A magnet held still inside a coil induces nothing.",
    )
    yield Card(
        "transformer-dc",
        "Why won't a transformer work on DC?",
        "Steady DC makes a <b>steady field</b> in the core, and a steady field induces no voltage in "
        "the secondary. A transformer needs a current that keeps changing.",
    )
    yield Card(
        "losses",
        "Name the four ways a transformer loses energy.",
        "<b>Copper loss</b> (resistance of the windings), <b>eddy currents</b> in the core (cut by "
        "laminations), <b>hysteresis</b> (energy lost each time the core's magnetism reverses) and "
        "<b>leakage flux</b> (field that misses the secondary).",
    )
    yield Card(
        "isolation",
        "Why is an isolation transformer safer than a variac?",
        "An isolation transformer's two windings share only the magnetic field: <b>no conductive path</b> "
        "from mains to load. A variac is an <b>autotransformer</b>, one winding, so its output is "
        "connected to the mains.",
    )
    yield Card(
        "radio",
        "How do Maxwell and Hertz connect magnetism to radio?",
        "Maxwell (1865) worked out that changing electric and magnetic fields can keep generating each "
        "other and <b>travel through space at the speed of light</b>. Hertz made and detected those "
        "waves in 1887: radio waves.",
    )


# ------------------------------------------------------------------ problem makers


def ratio(a, b):
    return f"{sig(a)} : {sig(b)}"


def make_turns(rng):
    vp = F(rng.choice((120, 240)))
    np_, ns = rng.choice(((600, 30), (1000, 100), (500, 50), (1200, 60), (400, 100), (2000, 50)))
    vs = vp * F(ns, np_)
    assert close(vs / vp, F(ns, np_))
    return (
        f"A transformer has {np_:,} turns on its primary and {ns} on its secondary. With {sig(vp)} V AC "
        f"on the primary, what is the secondary voltage?",
        f"The voltages are in the turns ratio: V<sub>s</sub> = {sig(vp)} V × {ns} ÷ {np_:,} = "
        f"<b>{si(vs, 'V')}</b> AC.",
    )


def make_current(rng):
    vp, vs = rng.choice(((F(120), F(12)), (F(120), F(24)), (F(120), F(6)), (F(240), F(12))))
    ip = F(rng.choice((1, 2, 5)), 10)
    p = vp * ip
    i_s = p / vs
    assert close(i_s / ip, vp / vs)  # the current ratio is the voltage ratio inverted
    return (
        f"A transformer steps {sig(vp)} V down to {sig(vs)} V and draws {si(ip, 'A')} from the wall. "
        f"Ignoring losses, how much current can its secondary deliver?",
        f"Power in = power out: {sig(vp)} V × {si(ip, 'A')} = {si(p, 'W')}, so the secondary delivers "
        f"{si(p, 'W')} ÷ {sig(vs)} V = <b>{si(i_s, 'A')}</b>. Voltage down {sig(vp / vs)} times, current up "
        f"{sig(vp / vs)} times.",
    )


def make_impedance(rng):
    n = rng.choice((2, 3, 4, 5, 10))
    load = F(rng.choice((F(24, 10), 4, 8, 16, 50)))
    seen = load * n * n
    assert close(seen / load, F(n) ** 2)
    return (
        f"A {ratio(n, 1)} step-down transformer has a {si(load, 'Ω')} load on its secondary. What "
        f"resistance does the primary side see?",
        f"A load seen through a transformer is multiplied by the <b>turns ratio squared</b>: "
        f"{si(load, 'Ω')} × {n}² = <b>{si(seen, 'Ω')}</b>.",
    )


# 11 concept cards + 3 problems = 14 cards.
PROBLEMS = (
    ("transformer-voltage", 1, make_turns),
    ("transformer-current", 1, make_current),
    ("transformer-impedance", 1, make_impedance),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
