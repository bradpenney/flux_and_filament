"""Flashcards for open_short_fuses.md (Open Circuits, Short Circuits, and Fuses).

Concept cards follow the article's two ideas (a circuit must be a complete loop; a
short skips the load and a fuse opens the loop before it does damage), then the
fuse's three ratings and the rules for replacing one. Problem cards are generated
and exact: the short-circuit current that a source's internal resistance allows, and
the 75% current guideline.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, sig, variants

ARTICLE = Article(
    slug="open_short_fuses",
    title="Open Circuits, Short Circuits, and Fuses",
    topic="Circuit Foundations",
    summary=(
        "Open circuits and continuity, what a short really is and what limits it, and a fuse's "
        "three ratings: current, voltage (why 32 V and 250 V fuses differ) and speed."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "open",
        "What is an open circuit, and how much of the loop stops when it opens?",
        "A loop with a <b>break</b> in it, deliberate (a switch) or a fault (a broken wire). Current "
        "stops <b>everywhere at once</b>, because a loop with a gap isn't a loop.",
    )
    yield Card(
        "continuity",
        "What does a multimeter's continuity test show, and what does OL mean?",
        "It beeps when the path between the probes has <b>very low resistance</b>: an unbroken path. "
        "<b>OL</b> (over limit) means the resistance is too high to measure: an open circuit, such "
        "as a blown fuse. Test with the power off.",
    )
    yield Card(
        "short",
        "What is a short circuit, and what actually limits the current through it?",
        "An unintended <b>low-resistance path that skips the load</b>. Its own resistance is close to "
        "zero, so only the <b>wires and the source's internal resistance</b> limit the current.",
    )
    yield Card(
        "fuse",
        "What is a fuse, and where does it go in a DC circuit?",
        "A planned weak link: a metal strip that <b>melts and opens the circuit</b> when the current "
        "is too high. It goes <b>close to the source, in the positive lead</b>, so a short to a "
        "grounded chassis still passes through it.",
    )
    yield Card(
        "voltage-rating",
        "Why does a fuse have a voltage rating, and which way can you substitute?",
        "As the element melts, an <b>arc</b> can keep current jumping the gap. The voltage rating is "
        "the highest circuit voltage at which the fuse is guaranteed to put that arc out. A "
        "<b>higher</b> voltage rating can replace a lower one, never the reverse.",
    )
    yield Card(
        "speed",
        "When do you use a slow-blow fuse instead of a fast-acting one?",
        "When the load draws a <b>brief start-up surge</b>, like a cold filament's inrush or "
        "capacitors charging. Its extra thermal mass rides through the surge but still blows on a "
        "sustained fault.",
    )
    yield Card(
        "up-rating",
        "Why is fitting a bigger fuse than specified dangerous?",
        "The fuse is chosen to blow <b>before the wiring overheats</b>. A larger one lets a fault draw "
        "far more current than the circuit was designed for, and the wiring can start a fire first.",
    )
    yield Card(
        "breaker",
        "What do fuses and circuit breakers protect, and what don't they?",
        "They protect the <b>wiring</b> from overheating; a breaker resets instead of melting. Neither "
        "trips fast enough, or at a low enough current, to <b>protect a person</b> touching a live wire.",
    )
    yield Card(
        "blows-at-once",
        "A new fuse blows the moment the power goes on. What does it point to?",
        "A <b>short circuit</b> somewhere across the supply. Find it before fitting another fuse. One "
        "thing to rule out: a fast fuse fitted where the manual calls for slow-blow, blowing on inrush.",
    )


# ------------------------------------------------------------------ problem makers


def make_short(rng):
    v, r_int = rng.choice((
        (F(3, 2), F(15, 100)), (F(3, 2), F(3, 10)), (F(9), F(3, 2)), (F(9), F(2)),
        (F(6), F(1, 2)), (F(12), F(1, 10)),
    ))
    i = v / r_int
    assert close(i * r_int, v)
    return (
        f"A {si(v, 'V')} battery has an internal resistance of {si(r_int, 'Ω')}. Roughly how much "
        f"current flows if its terminals are shorted?",
        f"Only the internal resistance limits it: I = V ÷ R = {si(v, 'V')} ÷ {si(r_int, 'Ω')} = "
        f"<b>{si(i, 'A')}</b>, far more than the battery is designed to deliver.",
    )


def make_75(rng):
    rating = F(rng.choice((1, 2, 3, 5, 10, 15, 20)))
    limit = rating * F(3, 4)
    assert close(limit * 4, rating * 3)
    return (
        f"A {sig(rating)} A fuse protects a project at room temperature. Using Littelfuse's 75% "
        f"guideline, what's the most current the project should normally draw?",
        f"{sig(rating)} A × 0.75 = <b>{si(limit, 'A')}</b>. Drawing more needs a larger fuse and wiring "
        f"to match, not a fuse run close to its limit.",
    )


# 9 concept cards + 2 problems = 11 cards.
PROBLEMS = (
    ("short-current", 1, make_short),
    ("fuse-75-percent", 1, make_75),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
