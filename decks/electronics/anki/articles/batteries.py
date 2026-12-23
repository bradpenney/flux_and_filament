"""Flashcards for batteries.md (Cells and Batteries).

Concept cards follow the article's two ideas (a cell is described by voltage, capacity
and internal resistance; every chemistry is a trade-off), then EMF, primary and
secondary cells, capacity falling at high current, combining cells, the camera puzzle,
energy per kilogram, care, and lithium-ion and lead-acid safety. Problem cards are
generated and exact: combining batteries, run time, and terminal voltage under load.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, sig, variants

ARTICLE = Article(
    slug="batteries",
    title="Cells and Batteries",
    topic="Power",
    summary=(
        "EMF, capacity and internal resistance, primary and secondary cells, series and parallel batteries, "
        "the chemistries and their trade-offs, why NiMH beats alkaline in a flash, and lithium-ion safety."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "cell-battery",
        "What is the difference between a cell and a battery?",
        "A <b>cell</b> is one electrochemical unit: two materials and an electrolyte. A <b>battery</b>, strictly, is "
        "<b>several cells</b> connected together.",
    )
    yield Card(
        "emf",
        "What are a cell's EMF and terminal voltage?",
        "<b>EMF</b> (electromotive force) is its voltage with <b>nothing connected</b>. Under load the <b>terminal "
        "voltage</b> is lower: EMF − I × r, the internal resistance taking its share.",
    )
    yield Card(
        "chemistry-voltage",
        "Why is every alkaline cell about 1.5 V, from AAA to D?",
        "The voltage is set by the <b>pair of materials</b> (zinc and manganese dioxide), not the size. A bigger cell "
        "holds more material: it lasts longer, but pushes no harder.",
    )
    yield Card(
        "primary-secondary",
        "What are primary and secondary cells? Give examples.",
        "<b>Primary</b>: single-use, the reaction can't be reversed (zinc-carbon, alkaline, lithium primary). "
        "<b>Secondary</b> or <b>storage</b> cells: rechargeable (lead-acid, NiCd, NiMH, lithium-ion).",
    )
    yield Card(
        "capacity-rate",
        "Why does a battery deliver less than its rating at a high current?",
        "Two reasons: more charge leaves per second, and the <b>usable capacity shrinks</b> as the current rises "
        "(Energizer's alkaline AA chart falls steeply with load).",
    )
    yield Card(
        "meter-reading",
        "Why can a tired battery read nearly full on a meter, then sag under load?",
        "A meter draws <b>almost no current</b>, so internal resistance hides. Resistance <b>rises as a cell "
        "discharges</b> and in the cold, so a real load pulls the terminal voltage down.",
    )
    yield Card(
        "combining",
        "What do series and parallel do to a battery, and what is the rule for mixing cells?",
        "<b>Series</b> adds voltage, same capacity; <b>parallel</b> adds capacity, same voltage. Combine only "
        "<b>identical cells at the same charge</b>: the stronger forces current into the weaker.",
    )
    yield Card(
        "camera",
        "Why does a 1.2 V NiMH AA outlast a 1.5 V alkaline in a camera flash?",
        "<b>Internal resistance.</b> At about an amp the alkaline's 150 to 300 mΩ loses 0.15 to 0.30 V, rising as it "
        "drains, and its capacity shrinks; NiMH's 30 mΩ loses 0.03 V and stays above the 1.05 V cutoff far longer.",
    )
    yield Card(
        "cold",
        "Which AA chemistry do you take to a station at −25 °C, and why?",
        "<b>Lithium primary</b>: Energizer rates it down to <b>−40 °C</b>, it's lighter (15 g against 23 g), and "
        "alkaline and NiMH lose much of their capacity in the cold.",
    )
    yield Card(
        "energy-density",
        "Why did portable gear move from lead-acid to lithium?",
        "<b>Energy per kilogram</b>: lithium-ion stores about <b>195 Wh/kg</b>, lead-acid 30 to 50, so four to six "
        "times the energy for the weight. Cars keep lead-acid for cheap surge current.",
    )
    yield Card(
        "lead-acid",
        "What are a lead-acid battery's hazards?",
        "<b>Sulphuric acid</b>, which burns skin and eyes, and <b>hydrogen</b> given off while charging, which can "
        "explode with a spark. Charge ventilated, switch the charger off to connect, wear eye protection.",
    )
    yield Card(
        "thermal-runaway",
        "What is thermal runaway, and how do you avoid it with lithium-ion?",
        "Heat inside the cell drives a reaction that makes <b>more heat</b>, until it vents flame. Use only the "
        "matched charger, never short, puncture or overcharge, and don't charge damaged or swollen packs.",
    )
    yield Card(
        "lithium-signs",
        "What are the warning signs of a failing lithium-ion battery, and what do you do?",
        "It <b>smells strange, feels hot, swells, or pops or hisses</b>. Move it away from anything that can burn and "
        "call the fire department; if it's burning, get everyone out, close the door, call 9-1-1.",
    )


# ------------------------------------------------------------------ problem makers


def make_combine(rng):
    v = rng.choice((6, 12))
    ah = rng.choice((7, 20, 35, 100))
    n = rng.choice((2, 3, 4))
    assert n * v > v and n * ah > ah
    return (
        f"What voltage and capacity do you get from {n} identical {v} V, {ah} Ah batteries in series? In parallel?",
        f"Series adds the voltages: <b>{n * v} V, {ah} Ah</b>. Parallel adds the capacities: <b>{v} V, {n * ah} Ah</b>.",
    )


def make_runtime(rng):
    cap = F(rng.choice((1000, 1500, 2000, 2500, 3000)))
    i = F(rng.choice((50, 100, 200, 250, 400, 500)))
    t = cap / i
    assert close(t * i, cap)
    return (
        f"A device draws an average of {sig(i)} mA from a {int(cap):,} mAh battery. Roughly how long will it run, and "
        f"why might it run for less?",
        f"{int(cap):,} mAh ÷ {sig(i)} mA = <b>{sig(t)} hours</b>. Less in practice: capacity shrinks at higher "
        f"current and in the cold, and peaks in demand drain it faster.",
    )


def make_terminal(rng):
    emf = rng.choice((F(15, 10), F(12, 10), F(126, 10), F(9)))
    r = {F(15, 10): F(2, 10), F(12, 10): F(3, 100), F(126, 10): F(1, 100), F(9): F(15, 10)}[emf]
    i = {F(15, 10): F(1, 2), F(12, 10): F(1), F(126, 10): F(50), F(9): F(1, 10)}[emf]
    v = emf - i * r
    assert close(v + i * r, emf)
    return (
        f"{'A cell' if emf < 2 else 'A battery'} has an EMF of {sig(emf)} V and an internal resistance of {sig(r)} Ω. "
        f"What is its "
        f"terminal voltage while supplying {si(i, 'A')}?",
        f"V = EMF − I × r = {sig(emf)} − {sig(i)} × {sig(r)} = <b>{sig(v, 4)} V</b>. The missing "
        f"{sig(i * r)} V is lost inside {'the cell' if emf < 2 else 'the battery'}, as heat.",
    )


# 13 concept cards + 3 problems = 16 cards.
PROBLEMS = (
    ("combine-batteries", 1, make_combine),
    ("run-time", 1, make_runtime),
    ("terminal-voltage", 1, make_terminal),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
