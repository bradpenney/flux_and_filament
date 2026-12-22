"""Flashcards for voltage.md (Voltage).

Concept cards follow the article's two ideas (energy per charge; always between two
points), then capacity, cells in series, ground, the other names for voltage, the
sources of voltage, and measuring it. Problem cards are generated and exact: the
energy a source gives a charge (E = Q × V), and the number of cells a battery needs.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, sig, variants

ARTICLE = Article(
    slug="voltage",
    title="Voltage",
    topic="Circuit Foundations",
    summary=(
        "Voltage as energy per coulomb, measured between two points; why the bird on the wire "
        "is safe, capacity versus voltage, cells in series, ground, EMF, and measuring in parallel."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "volt",
        "What is a volt?",
        "<b>One joule of energy per coulomb of charge.</b> A 9 V battery gives every coulomb that "
        "passes through it 9 J, which the coulomb hands over to the components it passes through.",
    )
    yield Card(
        "coulomb",
        "What is a coulomb?",
        "The unit of electric charge: the charge of about <b>6.24 × 10¹⁸ electrons</b>. Charge is "
        "the stuff that flows; voltage is the push on it.",
    )
    yield Card(
        "two-points",
        "Why is a bird on a high-voltage line unharmed?",
        "Voltage only exists <b>between two points</b>. Both feet are on the same wire, so there is "
        "no difference between them and no current flows through the bird, however high the line "
        "is above ground.",
    )
    yield Card(
        "capacity",
        "An AA and a D cell are both 1.5 V. What's the same, and what's different?",
        "The <b>voltage</b> is the same, set by the chemistry: each coulomb gets 1.5 J. The "
        "<b>capacity</b> (mAh) differs: the D cell can push far more coulombs before it's flat.",
    )
    yield Card(
        "series-cells",
        "How do batteries reach voltages higher than one cell's?",
        "Cells stacked <b>in series</b> add their voltages, each lifting the coulomb further. A 9 V "
        "battery is six 1.5 V alkaline cells; a car battery is six lead-acid cells, about 12.6 V.",
    )
    yield Card(
        "ground",
        "What is ground in a circuit?",
        "A <b>chosen reference point defined as 0 V</b>, from which every other voltage is measured. "
        "Change the reference and every reading changes, but the differences between points never do.",
    )
    yield Card(
        "drops",
        "A 9 V battery drives a resistor and an LED. What must the voltage drops add up to?",
        "<b>9 V.</b> Each coulomb starts with 9 J and gives up all of it around the loop, so the "
        "drops across the components always add up to the source voltage.",
    )
    yield Card(
        "emf",
        "What is EMF, and how does it differ from a potential difference?",
        "<b>Electromotive force</b> is the voltage a <b>source</b> produces by separating charge "
        "(a battery, a generator). Every voltage is a potential difference; only a source's is also "
        "an EMF. It's written E, hence E = I × R.",
    )
    yield Card(
        "sources",
        "Name the ways of separating charge that produce a voltage.",
        "<b>Chemistry</b> (batteries), <b>light</b> (solar cells, about 0.6 V each), "
        "<b>magnetism</b> (generators), <b>heat</b> (thermocouples), <b>pressure</b> "
        "(piezoelectric crystals) and <b>friction</b> (static).",
    )
    yield Card(
        "measure",
        "How is a multimeter connected to measure voltage, and why does it barely disturb the circuit?",
        "<b>In parallel</b>: one probe on each side of the component. On its voltage setting the "
        "meter has a very high resistance, typically about 10 MΩ, so almost no current flows "
        "through it.",
    )
    yield Card(
        "static",
        "A doorknob spark is thousands of volts, yet harmless. A 120 V outlet can kill. Why?",
        "<b>Voltage pushes; current hurts.</b> The spark has so little charge behind it that the "
        "current lasts a tiny fraction of a second. The outlet is backed by the grid and keeps "
        "pushing current for as long as the contact lasts.",
    )


# ------------------------------------------------------------------ problem makers


def make_energy(rng):
    v = F(rng.choice((F(3, 2), 3, 5, 9, 12)))
    q = F(rng.choice((2, 3, 5, 10, 20, 50)))
    e = q * v
    assert close(e / q, v)
    return (
        f"A {si(v, 'V')} source pushes {sig(q)} coulombs of charge through a lamp. How much energy "
        f"does the lamp receive?",
        f"{si(v, 'V')} means {sig(v)} joules per coulomb, so E = Q × V = {sig(q)} C × {si(v, 'V')} "
        f"= <b>{sig(e)} J</b>",
    )


def make_cells(rng):
    kind, per = rng.choice((("alkaline", F(3, 2)), ("lead-acid", F(21, 10))))
    if kind == "alkaline":
        n = rng.choice((2, 3, 4, 6, 8))
    else:
        n = rng.choice((3, 6, 12))
    target = n * per
    assert target / per == n
    return (
        f"How many {kind} cells ({si(per, 'V')} each) in series make a {si(target, 'V')} battery?",
        f"Cells in series add their voltages: {si(target, 'V')} ÷ {si(per, 'V')} = <b>{n} cells</b>",
    )


# 11 concept cards + 2 problems = 13 cards.
PROBLEMS = (
    ("energy-per-charge", 1, make_energy),
    ("cells-in-series", 1, make_cells),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
