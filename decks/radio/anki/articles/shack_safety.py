"""Flashcards for docs/shack_safety.md.

Concept cards: station security (Regulations s. 46 via what_you_may_say), the 30 V
reasoning, the car battery's short-circuit hazard, interlocks and stored charge,
dead-first troubleshooting, and CCOHS's rescue order (cached
.cache/src/ccohs_welding_elec.html). The problem card is the article's one
calculation, I = V / R through NIOSH's wet-skin 1,000 ohms, computed exactly in mA
and checked against NIOSH's 20 mA breathing-paralysis figure.

Learning cards in the site's words, never ISED bank questions.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="shack_safety",
    title="Shack Safety",
    topic="Station & Safety",
    summary="Keeping others off your transmitter, why about 30 V is where shock danger starts, interlocks and stored charge, and rescuing someone safely.",
    status="published",
)


def concept_cards():
    yield Card(
        "security",
        "How do you keep others from using your station at home, and in the car?",
        "Home: a <b>key-operated switch in the main power line</b>. Car: <b>take the microphone</b> with you. Someone "
        "without a certificate may operate only with a qualified person present and supervising.",
    )
    yield Card(
        "thirty-volts",
        "Why is about 30 V treated as the lowest hazardous voltage?",
        "Through wet skin (about <b>1,000 Ω</b>), 30 V drives <b>30 mA</b>, past the <b>20 mA</b> at which NIOSH puts "
        "paralysis of the breathing muscles. Dry skin holds it to 0.3 mA; sweat or a wet hand removes that protection.",
    )
    yield Card(
        "heart",
        "What are the two ways a small current through the body kills, and why does its path matter?",
        "About <b>20 mA</b> paralyzes the breathing muscles; about <b>100 mA</b> throws <b>the heart</b> into fibrillation, "
        "because its rhythm runs on small electrical signals. Current <b>across the chest</b> reaches the heart most directly.",
    )
    yield Card(
        "battery",
        "What is the hazard of a 12 V car battery?",
        "Not shock: its <b>short-circuit current</b>, hundreds of amps through a dropped tool. Burns, fire, an "
        "exploding battery.",
    )
    yield Card(
        "interlock",
        "What does a high-voltage supply's cover interlock do, and what doesn't it do?",
        "It <b>cuts the power when the cabinet is opened</b>. It does nothing about the <b>filter capacitors</b>, which "
        "stay charged: discharge them through a resistor on an insulated shorting stick and measure 0 V.",
    )
    yield Card(
        "switching-supply",
        "Why is the inside of a 13.8 V switching power supply still dangerous?",
        "It rectifies mains straight into its input capacitors, which charge to at least the peak of 120 V AC: "
        "120 × √2 ≈ <b>170 V</b>.",
    )
    yield Card(
        "dead-first",
        "What do you do before troubleshooting a mains-powered supply, and why isn't the front-panel switch enough?",
        "<b>Turn it off and unplug it</b>, then discharge and measure. The switch may leave parts live, and does nothing "
        "about stored charge. Working live risks <b>electric shock</b>.",
    )
    yield Card(
        "rescue",
        "Someone is caught on a live circuit. What is the order, according to CCOHS?",
        "<b>Call for help; don't touch them; cut the power</b> at the panel or unplug (switching off isn't enough); "
        "<b>then first aid</b>, CPR only if trained. If the power can't be cut, insulate yourself and push them clear "
        "with something dry.",
    )


def make_current(rng):
    v = rng.choice((24, 30, 48, 60, 120))
    r = 1_000
    i_ma = F(v, r) * 1000
    assert i_ma == v  # second check: at 1,000 ohms, mA equals volts
    verdict = "more than" if i_ma > 20 else "below"
    return (
        f"Through wet skin of about 1,000 Ω, how much current would {v} V drive? Compare it with the 20 mA that can paralyze breathing.",
        f"I = V ÷ R = {v} V ÷ 1,000 Ω = {float(F(v, r)):.3f} A = <b>{i_ma} mA</b>, {verdict} 20 mA.",
    )


# 8 concept cards + 1 problem = 9 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("current", 1, make_current),)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
