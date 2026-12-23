"""Flashcards for voltage_regulators.md (Voltage Regulators).

Concept cards follow the article's two ideas (a linear regulator's transistor soaks up
the difference as heat; a switching regulator chops and smooths), then why regulate,
thermal resistance and heat sinks, dropout and LDOs, the buck converter's parts, what
switching costs, the linear supply's stages and the crowbar. Problem cards are
generated and exact: a linear regulator's heat and efficiency, its temperature without
a heat sink, dropout, and a switcher's input current against a linear one's.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, sig, variants

ARTICLE = Article(
    slug="voltage_regulators",
    title="Voltage Regulators",
    topic="Power",
    summary=(
        "Linear regulators and their heat, thermal resistance and heat sinks, dropout and LDOs, buck converters "
        "and what switching costs, and the stages of a linear power supply."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "why",
        "What does a voltage regulator do, and why are they needed?",
        "It turns a <b>varying, too-high input</b> into a <b>fixed output</b> that holds as the input and load change. "
        "Batteries sag, rectified AC comes in humps, and microcontrollers want 5 V or 3.3 V within a few percent.",
    )
    yield Card(
        "linear",
        "How does a linear regulator work?",
        "A <b>pass transistor</b> in series, continuously adjusted against an internal reference so the output stays "
        "put. It behaves like a self-resetting resistor, and its <b>input current equals its output current</b>.",
    )
    yield Card(
        "linear-heat",
        "How much heat does a linear regulator make, and what is its efficiency?",
        "<b>(V<sub>in</sub> − V<sub>out</sub>) × I</b>, and efficiency ≈ <b>V<sub>out</sub> ÷ V<sub>in</sub></b>: from "
        "12 V to 5 V, about 42%, whatever the load.",
    )
    yield Card(
        "thermal",
        "What is thermal resistance, and what does it say about a free-standing TO-220 7805?",
        "Degrees of rise per watt, in <b>°C/W</b>; lower is better. A bare TO-220 7805 is <b>54 °C/W</b>, so with a "
        "125 °C limit in a 25 °C room it can shed about 1.9 W. A heat sink lowers the figure.",
    )
    yield Card(
        "shutdown",
        "What does a 7805 do if it gets too hot?",
        "Above <b>150 °C</b> it shuts itself down, cools and restarts, so the output keeps dropping out. Its maximum "
        "operating temperature is 125 °C.",
    )
    yield Card(
        "dropout",
        "What is dropout voltage, and why does an LDO matter?",
        "The <b>minimum headroom</b> the pass transistor needs: 2 V for a 7805, so 7 V in for 5 V out. A low-dropout "
        "regulator like the LM1117 needs about 1.2 V, so 5 V USB can feed 3.3 V. Below dropout, no regulation.",
    )
    yield Card(
        "switching-why",
        "Why does a switching regulator waste so little?",
        "Its transistor is only ever <b>fully on</b> (almost no voltage across it) or <b>fully off</b> (no current), "
        "never in between where the waste happens.",
    )
    yield Card(
        "buck",
        "How does a buck converter make 5 V from 12 V?",
        "It switches 12 V on about <b>42%</b> of the time. While on, current builds in an <b>inductor</b>; while off, "
        "the inductor keeps it flowing through a <b>diode</b>; a <b>capacitor</b> smooths the ripple.",
    )
    yield Card(
        "switch-current",
        "What can a step-down switcher do that no linear regulator can?",
        "Draw <b>less current from its input than it delivers</b>: power in ≈ power out, so a lower output voltage "
        "comes with a higher current. A linear regulator's input current always equals its output.",
    )
    yield Card(
        "tradeoff",
        "When do you choose a linear regulator over a switcher?",
        "When <b>noise matters</b>: sensitive analog circuits and radio receivers. Switchers win on efficiency, size "
        "and weight (and can step up), but their fast edges make switching noise.",
    )
    yield Card(
        "supply-stages",
        "Name the four stages of a linear mains power supply and each one's job.",
        "<b>Transformer</b> (steps down and isolates), <b>rectifier</b> (AC to one-way pulses), <b>filter</b> "
        "capacitor (smooths), <b>regulator</b> (holds the output steady; usually wears the heat sink).",
    )
    yield Card(
        "crowbar",
        "What does a crowbar circuit do?",
        "It watches the <b>regulator's output</b>, and if it climbs too high it <b>shorts the output deliberately</b>, "
        "blowing the fuse or tripping the current limit before the overvoltage reaches the equipment.",
    )


# ------------------------------------------------------------------ problem makers


def eq(exact, shown):
    """'=' when the shown figure is exact, '≈' when it's rounded."""
    return "=" if F(shown) == exact else "≈"


def make_heat(rng):
    vin = F(rng.choice((7, 9, 12, 15)))
    i = F(rng.choice((100, 200, 250, 400, 500)), 1000)
    p = (vin - 5) * i
    eff = F(5) / vin
    assert close(p + 5 * i, vin * i)
    return (
        f"A 7805 supplies {si(i, 'A')} at 5 V from {sig(vin)} V. How much power does it turn into heat, and what is "
        f"its efficiency?",
        f"P = ({sig(vin)} − 5) V × {si(i, 'A')} = <b>{si(p, 'W')}</b>. Efficiency = 5 ÷ {sig(vin)} {eq(eff * 100, sig(eff * 100, 2))} "
        f"<b>{sig(eff * 100, 2)}%</b>.",
    )


def make_heatsink(rng):
    vin = F(rng.choice((9, 12)))
    i = F(rng.choice((150, 250, 300, 400)), 1000)
    room = F(rng.choice((20, 25, 30)))
    p = (vin - 5) * i
    tj = room + p * 54
    ok = tj <= 125
    assert close(tj - room, p * 54)
    verdict = ("<b>within</b> the 125 °C limit" if ok else "<b>over</b> the 125 °C limit, so it needs a heat sink "
               "(past 150 °C it shuts itself down)")
    return (
        f"A TO-220 7805 (54 °C/W with no heat sink) drops {sig(vin)} V to 5 V for {si(i, 'A')} in a {sig(room)} °C "
        f"room. Is it within its limit without a heat sink?",
        f"P = ({sig(vin)} − 5) × {sig(i)} = {si(p, 'W')}; rise = {sig(p, 4)} × 54 {eq(p * 54, sig(p * 54))} {sig(p * 54)} °C, so the chip "
        f"reaches {'about ' if F(sig(tj)) != tj else ''}<b>{sig(tj)} °C</b>: {verdict}.",
    )


def make_input_current(rng):
    vin = F(rng.choice((12, 24)))
    i = F(rng.choice((1, 2, 3)))
    eff = F(rng.choice((80, 85, 90)), 100)
    pout = 5 * i
    iin = pout / eff / vin
    assert close(iin * vin * eff, pout)
    return (
        f"A buck converter delivers 5 V at {sig(i)} A with {sig(eff * 100)}% efficiency, from {sig(vin)} V. How much "
        f"current does it draw? How much would a linear regulator draw?",
        f"Output {sig(pout)} W, so input {sig(pout)} ÷ {sig(eff)} {eq(pout / eff, sig(pout / eff))} {sig(pout / eff)} W, and ÷ {sig(vin)} V {eq(iin, sig(iin))} "
        f"<b>{si(iin, 'A')}</b>. A linear regulator draws the full <b>{sig(i)} A</b>.",
    )


# 12 concept cards + 3 problems = 15 cards.
PROBLEMS = (
    ("linear-heat", 1, make_heat),
    ("heatsink-needed", 1, make_heatsink),
    ("switcher-input-current", 1, make_input_current),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
