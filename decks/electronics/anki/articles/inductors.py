"""Flashcards for inductors.md (Inductors).

Concept cards follow the article's two ideas (an inductor resists change in its
current; the faster the change, the harder it pushes back), then the flyback diode and
the ignition coil, AC, what sets inductance, cores and saturation, and combining.
Problem cards are generated and exact: V = L × ΔI ÷ Δt, the L ÷ R time constant with
the final current, stored energy, and series and parallel.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, variants

ARTICLE = Article(
    slug="inductors",
    title="Inductors",
    topic="Circuit Foundations",
    summary=(
        "Self-induction and back-EMF, the henry, the L/R time constant and energy ½LI², why "
        "stopping a current bites (flyback diodes, ignition coils), AC, cores and saturation."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "self-induction",
        "What is self-induction?",
        "Change a coil's current and its field changes; the changing field induces a voltage in the "
        "<b>same coil</b>, always <b>pushing against the change</b>. That voltage is often called back-EMF.",
    )
    yield Card(
        "henry",
        "What is a henry, and what voltage does a steady current produce?",
        "One henry produces <b>one volt when the current changes by one ampere per second</b>: "
        "V = L × ΔI ÷ Δt. A steady current, however large, produces <b>none</b>: on DC a coil is just wire.",
    )
    yield Card(
        "tau",
        "What is an inductor's time constant, and what does the current do over it?",
        "<b>τ = L ÷ R</b>. Switched on, the current climbs to 63% of its final value (V ÷ R) after one "
        "time constant and over 99% after five.",
    )
    yield Card(
        "energy",
        "Where does an inductor store energy, and how much?",
        "In its <b>magnetic field</b>, as long as the current flows: <b>E = ½ L I²</b>, the same shape as a "
        "capacitor's ½CV² with current in place of voltage.",
    )
    yield Card(
        "kick",
        "Why does switching off a coil's current destroy a transistor, and what prevents it?",
        "The coil raises whatever voltage it takes to keep the current flowing; a fast stop demands a "
        "huge spike, which arcs the contacts or breaks down the transistor. A <b>flyback diode</b> across "
        "the coil gives the current a loop to die away in at under a volt.",
    )
    yield Card(
        "ignition",
        "How does a car's 12 V battery fire a spark plug at 15 to 40 kV?",
        "The ignition coil's primary current is <b>switched off abruptly</b>, so its self-induced voltage "
        "jumps far above 12 V, and its <b>secondary of thousands of turns</b> steps that up again, like a "
        "transformer. It does on purpose what a flyback diode prevents.",
    )
    yield Card(
        "ac",
        "How does an inductor treat AC, and what is a choke for?",
        "Its opposition, <b>inductive reactance</b>, <b>rises with frequency</b>, the opposite of a "
        "capacitor's. A choke passes DC freely and resists high frequencies, such as radio-frequency noise "
        "on a power lead.",
    )
    yield Card(
        "what-sets-l",
        "What sets an air-core coil's inductance?",
        "The <b>turns</b> (inductance goes with their <b>square</b>), the <b>diameter</b> (wider, more) "
        "and the <b>length</b> (the same turns spread longer, less).",
    )
    yield Card(
        "saturation",
        "What does a magnetic core do for an inductor, and what is saturation?",
        "It <b>concentrates the field</b>, multiplying the inductance by up to hundreds of times. Past a "
        "certain current the core <b>saturates</b>: it can't concentrate any more, the inductance collapses "
        "and the current shoots up.",
    )
    yield Card(
        "combining",
        "How do inductors combine in series and parallel, and when do the rules fail?",
        "<b>Like resistors</b>: series adds, parallel by the reciprocal rule. Only if their fields "
        "<b>don't couple</b>; coils mounted close and side by side induce voltages in each other.",
    )
    yield Card(
        "measuring",
        "Why can't a multimeter's ohms range measure inductance?",
        "It reads only the <b>winding's resistance</b>: a 100 mH coil of 20 Ω reads the same as a 20 Ω "
        "resistor. Inductance needs an <b>LCR meter</b> or a component tester.",
    )


# ------------------------------------------------------------------ problem makers

MH = F(1, 1000)


def make_volts(rng):
    l = F(rng.choice((10, 20, 50, 100, 200))) * MH
    di = F(rng.choice((1, 2, 3)))
    dt = F(rng.choice((1, 2, 5, 10)), 100)
    v = l * di / dt
    assert close(v * dt / l, di)
    return (
        f"The current through a {si(l, 'H')} coil rises steadily from 0 to {si(di, 'A')} in {si(dt, 's')}. "
        f"What voltage does the coil produce while it does?",
        f"V = L × ΔI ÷ Δt = {si(l, 'H')} × {si(di, 'A')} ÷ {si(dt, 's')} = <b>{si(v, 'V')}</b>, pushing "
        f"against the rise for as long as it lasts.",
    )


def make_tau(rng):
    l = F(rng.choice((50, 100, 200, 500))) * MH
    r = F(rng.choice((10, 20, 40, 50)))
    v = F(rng.choice((5, 12)))
    i = v / r
    tau = l / r
    assert close(tau * r, l)
    return (
        f"A {si(l, 'H')} coil with {si(r, 'Ω')} of winding resistance is connected to {si(v, 'V')}. What is "
        f"the final current, and roughly how long until it gets there?",
        f"Final current: {si(v, 'V')} ÷ {si(r, 'Ω')} = <b>{si(i, 'A')}</b>. τ = L ÷ R = {si(l, 'H')} ÷ "
        f"{si(r, 'Ω')} = {si(tau, 's')}, so effectively there after five: <b>about {si(5 * tau, 's')}</b>.",
    )


def make_energy(rng):
    l = F(rng.choice((10, 50, 100, 200))) * MH
    i = F(rng.choice((1, 2, 3, 5, 6)), 10) * rng.choice((1, 10))
    e = l * i * i / 2
    assert close(2 * e / (i * i), l)
    return (
        f"How much energy does a {si(l, 'H')} coil store when {si(i, 'A')} flows through it?",
        f"E = ½ L I² = ½ × {si(l, 'H')} × ({si(i, 'A')})² = <b>{si(e, 'J')}</b>",
    )


def make_combine(rng):
    a = F(rng.choice((5, 10, 12, 20, 47)))
    b = F(rng.choice((5, 10, 12, 20, 47)))
    ser = a + b
    par = a * b / (a + b)
    assert close(1 / par, 1 / a + 1 / b)
    return (
        f"What is the total of a {si(a * MH, 'H')} and a {si(b * MH, 'H')} inductor in series? In parallel, "
        f"with their fields not coupled?",
        f"Like resistors. Series adds: <b>{si(ser * MH, 'H')}</b>. Parallel, product over sum: "
        f"<b>{si(par * MH, 'H')}</b>.",
    )


# 11 concept cards + 4 problems = 15 cards.
PROBLEMS = (
    ("induced-voltage", 1, make_volts),
    ("time-constant", 1, make_tau),
    ("energy-stored", 1, make_energy),
    ("combine", 1, make_combine),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
