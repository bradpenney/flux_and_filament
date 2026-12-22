"""Flashcards for capacitors.md (Capacitors).

Concept cards follow the article's two ideas (charge in proportion to voltage; filling
takes time, set by R × C), then what sets capacitance, combining, blocking DC, the
kinds and their polarity, and stored charge. Problem cards are generated and exact:
Q = C × V, E = ½CV², the time constant, series and parallel, and riding through a dropout.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, sig, variants

ARTICLE = Article(
    slug="capacitors",
    title="Capacitors",
    topic="Circuit Foundations",
    summary=(
        "Two plates and a gap, Q = CV and the farad, what sets capacitance, energy ½CV², the RC "
        "time constant and the camera flash, blocking DC, the kinds, and charge that outlasts the power."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "inside",
        "What is inside a capacitor, and what crosses the gap?",
        "Two conducting plates separated by an insulator, the <b>dielectric</b>. No charge crosses it: "
        "charge parks on the plates, and an <b>electric field</b> crosses the gap, which is where the "
        "energy is stored.",
    )
    yield Card(
        "farad",
        "What is a farad?",
        "Capacitance is charge stored per volt: <b>Q = C × V</b>. One farad stores one coulomb at one volt. "
        "It's enormous, so real parts are in µF, nF and pF.",
    )
    yield Card(
        "vs-battery",
        "How does a capacitor's voltage behave differently from a battery's as it delivers charge?",
        "A battery's voltage is set by its chemistry and stays roughly constant. A capacitor's voltage "
        "<b>is its charge, scaled</b>: take half the charge out and the voltage halves.",
    )
    yield Card(
        "what-sets-c",
        "What three things set a capacitor's capacitance?",
        "<b>Plate area</b> (bigger, more), <b>the gap</b> (closer, more) and <b>the dielectric's relative "
        "permittivity</b> (higher, more): C = ε₀ ε<sub>r</sub> A ÷ d.",
    )
    yield Card(
        "electrolytic",
        "How does an electrolytic fit 100 µF into a thumb-sized can?",
        "The dielectric is an <b>aluminum oxide layer only nanometres thick</b> (about 1.4 nm per volt of "
        "rating), on foil <b>etched into a sponge-like surface</b> many times its flat area and rolled up tight.",
    )
    yield Card(
        "energy-square",
        "Why does a camera flash charger raise 3 V all the way to 300 V?",
        "Stored energy is <b>½CV²</b>: it goes with the <b>square</b> of the voltage. 330 µF at 300 V holds "
        "about 15 J.",
    )
    yield Card(
        "combining",
        "How do capacitors combine in parallel and in series?",
        "<b>Parallel adds</b> (the plates act as one bigger plate). <b>Series combines like resistors in "
        "parallel</b> (the gaps stack), always below the smallest. The reverse of resistors.",
    )
    yield Card(
        "tau",
        "What is an RC time constant, and how full is the capacitor after one and after five?",
        "<b>τ = R × C</b>, in seconds. After one, <b>63.2%</b> of the supply voltage; after five, over 99%, "
        "treated as full. Discharging falls to 36.8% after one.",
    )
    yield Card(
        "flash",
        "How does a flash turn two AA cells into a 15,000 W burst?",
        "It fills the capacitor <b>slowly</b> through a converter, about 3 W for 5 seconds, then empties it "
        "<b>fast</b> through a flash tube of about 1 Ω (τ = 330 µs). Slow in, fast out: the ratio of the "
        "time constants is the ratio of the powers.",
    )
    yield Card(
        "dc-ac",
        "Why does a capacitor block DC but pass AC?",
        "Once charged, <b>no steady current flows</b>. AC keeps reversing, charging it one way then the "
        "other, so current flows back and forth, more easily as the frequency rises: capacitive reactance.",
    )
    yield Card(
        "polarity",
        "Which capacitors are polarized, and how is each marked?",
        "<b>Electrolytics</b>: the stripe of minus signs and the shorter lead are <b>negative</b>. "
        "<b>Tantalums</b>: the stripe or + marks the <b>positive</b> lead. Backwards or over-voltage, "
        "they can vent or burst.",
    )
    yield Card(
        "decoupling",
        "Why does a 100 nF ceramic sit beside nearly every chip's power pin?",
        "<b>Decoupling.</b> Switching transistors draw current in sudden gulps, faster than the supply "
        "wiring can deliver; the capacitor millimetres away supplies each gulp and refills between them.",
    )
    yield Card(
        "safety",
        "How do you safely discharge a large capacitor?",
        "Through a <b>resistor rated for the job</b> (for a 330 µF flash capacitor at 300 V, 22 kΩ at 5 W, "
        "waiting at least five time constants), then <b>confirm 0 V with a meter</b>. Never short it with "
        "a screwdriver.",
    )


# ------------------------------------------------------------------ problem makers

UF = F(1, 10 ** 6)


def cap(c):
    """Capacitance as hobby parts are marked: µF from 1 µF up ("2,200 µF", not "2.2 mF")."""
    if c >= UF:
        n = c / UF
        return f"{int(n):,} µF" if n.denominator == 1 else f"{sig(n)} µF"
    return si(c, "F")


def make_charge(rng):
    c = F(rng.choice((10, 22, 47, 100, 220, 470))) * UF
    v = F(rng.choice((5, 9, 12, 16)))
    q = c * v
    assert close(q / v, c)
    return (
        f"A {cap(c)} capacitor is charged to {si(v, 'V')}. How much charge does it hold?",
        f"Q = C × V = {cap(c)} × {si(v, 'V')} = <b>{si(q, 'C')}</b>",
    )


def make_energy(rng):
    c = F(rng.choice((100, 330, 470, 1000, 2200))) * UF
    v = F(rng.choice((5, 12, 25, 50)))
    e = c * v * v / 2
    assert close(e, (c * v) * v / 2)  # ½QV, the other form
    return (
        f"A {cap(c)} capacitor sits at {si(v, 'V')}. How much energy does it hold?",
        f"E = ½ C V² = ½ × {cap(c)} × ({si(v, 'V')})² = <b>{si(e, 'J')}</b>. Twice the voltage would "
        f"hold four times as much.",
    )


def make_tau(rng):
    r = F(rng.choice((1000, 4700, 10_000, 100_000, 1_000_000)))
    c = F(rng.choice((1, 10, 47, 100))) * UF
    tau = r * c
    assert close(tau / c, r)
    return (
        f"A {cap(c)} capacitor charges through {si(r, 'Ω')}. What is the time constant, and how long "
        f"until it's considered full?",
        f"τ = R × C = {si(r, 'Ω')} × {cap(c)} = <b>{si(tau, 's')}</b>. Full after five time constants: "
        f"<b>about {si(5 * tau, 's')}</b>.",
    )


def make_combine(rng):
    a = F(rng.choice((10, 22, 47, 100)))
    b = F(rng.choice((10, 22, 47, 100, 220)))
    if a == b:
        return make_combine(rng)
    par = a + b
    ser = a * b / (a + b)
    assert close(1 / ser, 1 / a + 1 / b)
    return (
        f"What is the total of a {cap(a * UF)} and a {cap(b * UF)} capacitor in parallel? In series?",
        f"Parallel adds: <b>{cap(par * UF)}</b>. Series, product over sum: {cap(a * UF)} × "
        f"{cap(b * UF)} ÷ {cap(par * UF)} = <b>{cap(ser * UF)}</b>, below the smaller.",
    )


def make_ride_through(rng):
    c = F(rng.choice((470, 1000, 2200, 4700))) * UF
    v0, vmin = rng.choice(((F(5), F(3)), (F(12), F(9)), (F(5), F(4))))
    i = F(rng.choice((10, 20, 50)), 1000)
    q = c * (v0 - vmin)
    t = q / i
    assert close(t * i / c, v0 - vmin)
    return (
        f"A {cap(c)} capacitor charged to {si(v0, 'V')} supplies a circuit drawing a steady "
        f"{si(i, 'A')}, which keeps working down to {si(vmin, 'V')}. If the supply drops out, how long "
        f"does the capacitor keep it running?",
        f"Falling {si(v0 - vmin, 'V')}, it gives up Q = C × ΔV = {si(q, 'C')}. At {si(i, 'A')}, "
        f"t = {si(q, 'C')} ÷ {si(i, 'A')} = <b>{si(t, 's')}</b>: a glitch, not a battery.",
    )


# 13 concept cards + 5 problems = 18 cards.
PROBLEMS = (
    ("charge-stored", 1, make_charge),
    ("energy-stored", 1, make_energy),
    ("time-constant", 1, make_tau),
    ("combine", 1, make_combine),
    ("ride-through", 1, make_ride_through),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
