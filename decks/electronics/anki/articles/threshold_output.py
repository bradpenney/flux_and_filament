"""Flashcards for threshold_output.md (Building a Threshold Ladder).

Concept cards follow the article: staged output, a baseline rather than an absolute
threshold, the else-if ladder and why order matters, the for loop over pins, the
separate-ifs bug, hysteresis, and a self-measured baseline. One problem card is
generated and exact: how many LEDs the ladder lights for a reading and baseline.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, sig, variants

ARTICLE = Article(
    slug="threshold_output",
    title="Building a Threshold Ladder",
    topic="Microcontrollers",
    summary=(
        "Turning one temperature into staged LED output: a measured baseline, an else-if ladder whose order "
        "matters, a for loop over the pins, hysteresis, and a baseline the sketch measures itself."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "staged",
        "What does the threshold ladder show, and what everyday displays work the same way?",
        "One continuous reading as <b>staged severity</b>: no LEDs normal, one drifting, three go and check. Like a "
        "phone's battery icon, a car's temperature gauge, or a game's health bar.",
    )
    yield Card(
        "baseline",
        "Why stage the LEDs from a measured baseline rather than a fixed temperature?",
        "\"Normal\" <b>differs from place to place</b>: a closet with a charger may sit at 26 °C all day and be "
        "fine. Judge by how far it has climbed above its own normal, as a fever is judged.",
    )
    yield Card(
        "else-if",
        "In an if / else if ladder, when does each else if run?",
        "<b>Only when every test before it has failed.</b> So <code>else if (t &lt; base + 6)</code> already knows "
        "t is at least base + 4, and exactly one band ever wins.",
    )
    yield Card(
        "order",
        "Why must a ladder of \"less than\" tests check the lowest threshold first?",
        "Put a higher one first and <b>every cool reading matches it immediately</b>: at base + 2, a leading "
        "<code>t &lt; base + 8</code> lights stage 2 instead of nothing.",
    )
    yield Card(
        "separate-ifs",
        "What goes wrong if the ladder is rewritten as separate if statements?",
        "Several conditions can be <b>true at once</b>, so several blocks run and the <b>last one decides</b>. "
        "The result silently depends on the order the blocks are written in.",
    )
    yield Card(
        "for-pins",
        "Why configure pins 4, 5 and 6 with a for loop?",
        "They're <b>consecutive and doing the same job</b>, so one loop replaces three repeated pinMode() and "
        "digitalWrite() pairs: less to get wrong when it changes.",
    )
    yield Card(
        "hysteresis",
        "An LED flickers when the reading sits right on a band edge. What's the fix?",
        "<b>Hysteresis</b>: turn a stage on at one temperature and off only at a slightly lower one (on at +4, off "
        "below +3.5), as a thermostat does. The ADC's half-degree steps and noise make the reading hop otherwise.",
    )
    yield Card(
        "self-baseline",
        "How can the sketch set its own baseline, and what's the catch?",
        "<b>Average several readings in setup()</b>, at power-up. The catch: it assumes all is normal at that "
        "moment; reset it while overheating and it adopts that as normal.",
    )


# ------------------------------------------------------------------ problem makers


def make_stage(rng):
    base = F(rng.choice((18, 20, 21, 22, 24)))
    above = F(rng.choice((1, 3, 4, 5, F(55, 10), 6, 7, 8, 11)))
    t = base + above
    bands = (4, 6, 8)
    stage = sum(1 for b in bands if above >= b)
    reason = {
        0: "below base + 4, so the first test wins",
        1: "at or above base + 4 but below base + 6",
        2: "at or above base + 6 but below base + 8",
        3: "at or above base + 8, so every test fails and the final else runs",
    }[stage]
    assert stage == (0 if above < 4 else 1 if above < 6 else 2 if above < 8 else 3)
    n = {0: "No LEDs", 1: "One LED", 2: "Two LEDs", 3: "All three LEDs"}[stage]
    return (
        f"The ladder's baseline is {sig(base)} °C (bands at +4, +6 and +8, each test \"less than\"). The reading is "
        f"{sig(t)} °C. How many LEDs light?",
        f"{sig(t)} °C is {sig(above)} °C above the baseline: {reason}. <b>{n}</b> (stage {stage}).",
    )


# 8 concept cards + 1 problem = 9 cards.
PROBLEMS = (("which-stage", 1, make_stage),)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
