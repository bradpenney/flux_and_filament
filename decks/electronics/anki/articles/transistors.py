"""Flashcards for transistors.md (Transistors).

Concept cards follow the article's two ideas (a valve worked by a smaller valve; how
it's driven decides whether it switches or amplifies), then NPN and PNP, MOSFETs and
JFETs, the three regions, heat, logic-level MOSFETs, amplifier terms and testing.
Problem cards are generated and exact: collector current from gain, a base resistor for
a forced gain of 10 (rounded DOWN to E12), and a MOSFET's heat and temperature rise.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, sig, variants

ARTICLE = Article(
    slug="transistors",
    title="Transistors",
    topic="Components",
    summary=(
        "Bipolar and field-effect transistors, gain, cutoff, active and saturation, why a switch must "
        "be fully on or off, driving loads from a pin with a BJT or a logic-level MOSFET, and amplifiers."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "valve",
        "What does a transistor do, in one sentence?",
        "A <b>small current</b> (bipolar) or <b>voltage</b> (field-effect) on one terminal controls a "
        "<b>much larger current</b> between the other two.",
    )
    yield Card(
        "bjt-terminals",
        "Name a bipolar transistor's terminals, and how its collector current relates to its base current.",
        "<b>Emitter, base, collector.</b> In the active region I<sub>C</sub> = h<sub>FE</sub> × I<sub>B</sub>, "
        "with a gain typically 100 to 300 and a wide spread between parts.",
    )
    yield Card(
        "npn-pnp",
        "How does a PNP transistor differ from an NPN, and how do you tell their symbols apart?",
        "Every polarity is reversed: a PNP's emitter sits at the positive side and current flows <b>out</b> of "
        "its base. The arrow marks the emitter; <b>NPN: Not Pointing iN</b>.",
    )
    yield Card(
        "fet-terminals",
        "Name a field-effect transistor's terminals and their bipolar equivalents.",
        "<b>Source ↔ emitter, gate ↔ base, drain ↔ collector.</b> The main current flows through a channel "
        "between source and drain.",
    )
    yield Card(
        "mosfet-gate",
        "Why does a MOSFET's gate draw almost no current?",
        "The gate is a metal plate on <b>insulating oxide</b>, one plate of a tiny capacitor. Once charged, only "
        "leakage flows (at most 100 nA for the IRLZ44N): a high-impedance input.",
    )
    yield Card(
        "jfet",
        "How is a JFET switched, compared with a MOSFET?",
        "A JFET is <b>on at 0 V</b> on its gate; <b>more reverse bias</b> widens the depletion zone and "
        "squeezes the channel shut. An N-channel MOSFET is off until its gate passes the threshold voltage.",
    )
    yield Card(
        "regions",
        "Name a bipolar transistor's three regions and what each does.",
        "<b>Cutoff</b>: off, an open switch. <b>Active</b>: collector current is gain × base current, the "
        "amplifier region. <b>Saturation</b>: fully on, a few tenths of a volt across it, the current set by "
        "the load.",
    )
    yield Card(
        "half-on",
        "Why must a switching transistor be fully on or fully off?",
        "Its heat is <b>voltage across it × current through it</b>. Off, no current; fully on, almost no "
        "voltage. Halfway, both at once: the fan example goes from 44 mW to 450 mW.",
    )
    yield Card(
        "forced-gain",
        "What base current do you give a bipolar transistor to be sure it saturates as a switch?",
        "A <b>forced gain of 10</b>: a tenth of the collector current, whatever the typical gain. The P2N2222A "
        "guarantees 0.3 V at 150 mA with 15 mA of base current.",
    )
    yield Card(
        "logic-level",
        "What makes a MOSFET 'logic-level', and why does it matter on an Arduino?",
        "Its on-resistance is <b>specified at 5 V (or lower) on the gate</b>. The threshold is only where it "
        "starts to conduct; a part specified at 10 V runs half-on, and hot, from a 5 V pin.",
    )
    yield Card(
        "gate-parts",
        "What are the gate resistor and the pull-down for on a MOSFET switch?",
        "The <b>gate resistor</b> (220 Ω) limits the rush of current charging the gate's capacitance. The "
        "<b>10 kΩ pull-down</b> holds the gate at 0 V while the pin floats during reset and boot.",
    )
    yield Card(
        "amp-terms",
        "What are distortion, efficiency and positive feedback in an amplifier?",
        "<b>Distortion</b>: overdriven into saturation and cutoff, the peaks flatten. <b>Efficiency</b>: "
        "useful output ÷ DC power drawn. Enough <b>positive feedback</b> and it <b>oscillates</b>, which is how "
        "transmitters and clocks make their frequencies.",
    )
    yield Card(
        "testing",
        "What does a multimeter's diode test show on a good NPN transistor?",
        "About <b>0.6 to 0.7 V</b> from base to emitter and base to collector with the red probe on the base, "
        "OL reversed, and <b>OL both ways</b> collector to emitter. Low collector to emitter: failed short.",
    )


# ------------------------------------------------------------------ problem makers

E12 = (10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82)


def e12_down(r):
    """The largest E12 value at or below r."""
    best = F(10)
    decade = 1
    while 10 * decade <= r:
        for base in E12:
            if base * decade <= r:
                best = F(base * decade)
        decade *= 10
    return best


def make_gain(rng):
    hfe = rng.choice((100, 150, 200, 250, 300))
    ib = F(rng.choice((1, 2, 4, 5)), 10_000)
    ic = hfe * ib
    assert close(ic / ib, hfe)
    return (
        f"An NPN transistor with a gain of {hfe}, in its active region, has {si(ib, 'A')} flowing into its "
        f"base. What is the collector current?",
        f"I<sub>C</sub> = h<sub>FE</sub> × I<sub>B</sub> = {hfe} × {si(ib, 'A')} = <b>{si(ic, 'A')}</b>, as long "
        f"as the load allows that much.",
    )


def make_base(rng):
    ic = F(rng.choice((30, 50, 60, 80, 100, 120, 150)), 1000)
    ib = ic / 10
    exact = (5 - F(8, 10)) / ib
    r = e12_down(exact)
    actual = (5 - F(8, 10)) / r
    assert r <= exact and actual >= ib and actual <= F(20, 1000)
    return (
        f"A P2N2222A will switch a {si(ic, 'A')} load from a 5 V pin. Using a forced gain of 10 and 0.8 V for "
        f"the base, what base resistor do you choose?",
        f"The base needs {si(ic, 'A')} ÷ 10 = {si(ib, 'A')}. R<sub>B</sub> = (5 − 0.8) ÷ {si(ib, 'A')} = "
        f"{si(exact, 'Ω')}; round <b>down</b> to <b>{si(r, 'Ω')}</b>, giving {si(actual, 'A')} (rounding up "
        f"would starve the base).",
    )


def make_mosfet_heat(rng):
    i = F(rng.choice((1, 2, 3, 4, 5)))
    r = F(25, 1000)
    p = i * i * r
    rise = p * 62
    assert close(rise / p, 62)
    eq = "=" if F(sig(rise)) == rise else "≈"
    return (
        f"An IRLZ44N (0.025 Ω fully on, 62 °C/W junction to air) switches {si(i, 'A')} with no heatsink. How "
        f"much heat does it make, and how much does it warm?",
        f"P = I² R = ({sig(i)} A)² × 0.025 Ω = <b>{si(p, 'W')}</b>. Rise = {si(p, 'W')} × 62 °C/W {eq} "
        f"<b>{sig(rise)} °C</b>.",
    )


# 13 concept cards + 3 problems = 16 cards.
PROBLEMS = (
    ("collector-current", 1, make_gain),
    ("base-resistor", 1, make_base),
    ("mosfet-heat", 1, make_mosfet_heat),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
