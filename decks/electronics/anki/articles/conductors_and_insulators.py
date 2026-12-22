"""Flashcards for conductors_and_insulators.md (Conductors, Insulators, and Semiconductors).

Concept cards follow the article's two questions (how many electrons are free, how far
each gets between collisions), then temperature, drift, breakdown, semiconductors and
the choice of conductor. The one calculation the article teaches, copper's resistance
rising about 0.39% per degree Celsius, is a generated problem card with wire values in
the article's range.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, sig, variants

ARTICLE = Article(
    slug="conductors_and_insulators",
    title="Conductors, Insulators, and Semiconductors",
    topic="Circuit Foundations",
    summary=(
        "Valence electrons, the electron sea, the two questions that make a good conductor, "
        "why heat raises a metal's resistance and lowers silicon's, and why wire is copper "
        "and contacts are gold."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "valence",
        "What are valence electrons, and why do they matter electrically?",
        "The electrons in an atom's <b>outermost shell</b>, the most loosely held. They are the "
        "only ones that take part in electricity, so they decide whether a material conducts, "
        "insulates, or does something in between.",
    )
    yield Card(
        "electron-sea",
        "Why does a metal like copper conduct?",
        "Its atoms pack so closely that each one's loose outer electron leaves it and joins a "
        "<b>sea of free electrons</b> shared by the whole piece. A voltage shifts that whole sea "
        "along, and that shift is current.",
    )
    yield Card(
        "insulator",
        "Why does glass, rubber or plastic insulate?",
        "Every outer electron is <b>locked into a chemical bond</b> holding two atoms together. "
        "With no free electrons, a voltage has almost nothing to push.",
    )
    yield Card(
        "two-questions",
        "What two questions decide how well a material conducts?",
        "<b>How many electrons are free to move</b>, and <b>how far each one gets before it "
        "collides</b> with a vibrating atom or an impurity. A good conductor wins on both.",
    )
    yield Card(
        "aluminum",
        "Aluminum has more than twice copper's free electrons. Why does it conduct only 60% as well?",
        "Its electrons <b>collide almost four times as often</b>. Counting valence electrons "
        "answers only the first of the two questions.",
    )
    yield Card(
        "silver",
        "Silver has fewer free electrons per cubic metre than copper. How does it still conduct better?",
        "Each electron travels about <b>half again as long between collisions</b> (1.53× "
        "copper's), which outweighs the smaller count: silver conducts about 6% better.",
    )
    yield Card(
        "metal-heat",
        "Why does a metal's resistance rise as it heats, and what loop does that start?",
        "Hotter atoms vibrate harder, so <b>collisions get more frequent</b> (copper: about "
        "0.39% per °C). An overloaded wire heats, its resistance rises, and more current turns "
        "into heat: the reason every wire size has a current rating.",
    )
    yield Card(
        "semiconductor-heat",
        "Why does silicon's resistance <i>fall</i> as it warms, the opposite of a metal?",
        "Heat <b>breaks some of its weak bonds and frees more electrons</b>, and the extra free "
        "electrons far outweigh the extra collisions. Thermistors use this to measure temperature.",
    )
    yield Card(
        "drift",
        "Electrons in a wire drift at a fraction of a millimetre per second. Why does a lamp light "
        "the instant the switch closes?",
        "The wire is <b>already full of electrons</b>, so the push reaches all of them at once, "
        "like a tube packed with marbles. The push travels at a large fraction of the speed of "
        "light; the electrons barely move.",
    )
    yield Card(
        "breakdown",
        "What happens when an insulator meets too high a voltage? Give air's figure.",
        "The electric force <b>tears electrons out of their bonds</b>, the material suddenly "
        "conducts, and current arcs through. Dry air gives way at roughly <b>3,000 V per "
        "millimetre</b>: a doorknob spark, or lightning.",
    )
    yield Card(
        "doping",
        "What is doping, and what do phosphorus and boron each add to silicon?",
        "Adding a pinch of another element on purpose. <b>Phosphorus</b> (five valence electrons) "
        "adds spare free electrons; <b>boron</b> (three) leaves gaps where an electron is missing. "
        "Joining the two kinds makes diodes and transistors.",
    )
    yield Card(
        "gold-contacts",
        "Gold conducts worse than copper. Why are so many contacts gold-plated?",
        "At a contact the <b>surface</b> matters more than the bulk. Copper oxidizes and silver "
        "tarnishes; gold <b>doesn't corrode at all</b>, so a thin plating keeps the connection "
        "clean for decades.",
    )
    yield Card(
        "aluminum-lines",
        "Why are long overhead power lines aluminum rather than copper?",
        "Copper is more than three times as heavy. <b>For the same weight of metal, aluminum "
        "carries about twice the current</b>, and on a line hung between towers, weight is "
        "everything.",
    )
    yield Card(
        "ions",
        "The body has no electron sea. How does it conduct, and why is wet skin more dangerous?",
        "It's mostly salt water, and dissolved salt splits into charged <b>ions</b> that carry "
        "current. Pure water conducts poorly; the salts in sweat and tap water are what make "
        "wet skin conduct so much better than dry.",
    )


# ------------------------------------------------------------------ problem makers

ALPHA = F(39, 10000)  # copper: about 0.39% per degree Celsius


def make_warm_wire(rng):
    r0 = F(rng.choice((25, 40, 50, 80, 120, 200)), 100)  # ohms at 20 °C: a wire run, 0.25 to 2 Ω
    t = rng.choice((40, 50, 60, 70, 80))
    rise = t - 20
    r = r0 * (1 + rise * ALPHA)
    assert close(r - r0, r0 * ALPHA * rise)  # the increase, computed separately
    pct = rise * ALPHA * 100
    return (
        f"A copper wire measures {sig(r0)} Ω at 20 °C. Copper's resistance rises about 0.39% "
        f"per °C. What does it measure at {t} °C?",
        f"The rise is {rise} °C, so the resistance goes up {rise} × 0.39% = {sig(pct)}%:<br>"
        f"R = {sig(r0)} Ω × (1 + {rise} × 0.0039) = <b>{sig(r)} Ω</b>",
    )


# 14 concept cards + 1 problem = 15 cards.
PROBLEMS = (("warm-wire", 1, make_warm_wire),)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
