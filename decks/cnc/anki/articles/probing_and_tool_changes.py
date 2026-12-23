"""Flashcards for probing_and_tool_changes.md (Probing and Tool Changes).

Concept cards: why Z zero belongs to the bit, why X and Y survive a bit change, the touch plate circuit and
how to test it, G38.2 and its two alarms, G10 L20, UGS's two settings, GRBL and M6, one file per bit, and the
clip safety rule. Problem cards are generated: the G10 L20 line for a plate, and the depth error from a
wrong plate thickness.
"""

from fractions import Fraction

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="probing_and_tool_changes",
    title="Probing and Tool Changes",
    topic="Machine Control",
    summary=(
        "Why Z zero belongs to the bit, touch plates and G38.2, setting Z with G10 L20, and running a "
        "multi-bit job on GRBL as one file per bit."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "z-belongs",
        "Why must Z zero be found again after a bit change, but not X and Y?",
        "Z zero records where <b>one tip</b> was, clamped one way; a new bit's tip sits at another height. "
        "<b>Every bit turns on the spindle's centre line</b>, so X and Y zero stay true.",
    )
    yield Card(
        "touch-plate",
        "How does a touch plate tell GRBL the bit has arrived?",
        "The plate is wired to the probe input and a <b>clip goes on the bit</b>. When the tip touches the plate "
        "the circuit closes, pulling the probe pin low, and GRBL reads the probe as <b>triggered</b>.",
    )
    yield Card(
        "test-plate",
        "How do you test a touch plate before trusting it?",
        "With the clip on the bit, <b>touch the plate to the clip</b> by hand and watch the status report: "
        "<code>Pn:P</code> means the probe input is triggered.",
    )
    yield Card(
        "g38-2",
        "What does <code>G38.2</code> do?",
        "Moves toward a target at the current feed and <b>stops when the probe trips</b>. It raises an alarm if "
        "the probe is already tripped (<b>alarm 4</b>) or if it reaches the target without contact (<b>alarm 5</b>).",
    )
    yield Card(
        "g10-l20",
        "What does <code>G10 L20 P1 Z15</code> do?",
        "Sets the <code>G54</code> work offset (<code>P1</code>) so that the bit's <b>current position becomes "
        "Z 15</b>. After a touch on a 15 mm plate, that puts Z 0 on the stock's top.",
    )
    yield Card(
        "ugs-two-touches",
        "How does UGS Platform's Z probe touch the plate?",
        "Fast touch, <b>back off</b>, then a <b>slow second touch</b>; it sets Z from the second contact and the "
        "plate thickness.",
    )
    yield Card(
        "two-settings",
        "What do a Z probe's plate thickness and probe distance each protect?",
        "<b>Thickness is the zero</b>: measure it with calipers, since any error lands in every depth. "
        "<b>Distance is the safety margin</b>: keep it short, because a bit that misses the plate keeps going "
        "into wood.",
    )
    yield Card(
        "m6",
        "What does GRBL do with <code>M6</code>, and what does FreeCAD's GRBL post-processor write instead?",
        "GRBL doesn't support tool changes: <code>M6</code> returns <b>error 20</b>, an unsupported command. "
        "FreeCAD's GRBL post writes the tool change <b>as a comment</b> by default.",
    )
    yield Card(
        "one-file-per-bit",
        "How do you run a two-bit job on GRBL?",
        "<b>One file per bit</b> (FreeCAD: Order Output By Tool, Split Output). Run the first, raise Z, stop the "
        "spindle, change the bit, <b>probe Z only</b>, run the second. Never re-zero X and Y between files.",
    )
    yield Card(
        "clip-safety",
        "What has to come off before the next file starts after probing?",
        "The <b>clip</b> from the bit and the <b>plate</b> from the stock. A clip still attached when the "
        "spindle starts gets wound up and thrown. Probe only with the spindle switched off at the router.",
    )


def make_g10(rng):
    plate = rng.choice((Fraction(15), Fraction(1905, 100), Fraction(127, 10), Fraction(20), Fraction(254, 10)))
    shown = f"{float(plate):g}"
    return (
        f"A touch plate measures {shown} mm. After a <code>G38.2</code> touch, what line puts Z 0 on the top of "
        f"the stock in <code>G54</code>?",
        f"<code>G10 L20 P1 Z{shown}</code>. At contact the tip is one plate thickness above the stock.",
    )


def make_wrong_thickness(rng):
    real = Fraction(rng.choice((127, 150, 154, 190, 200)), 10)
    told = real + Fraction(rng.choice((-7, -4, -3, 3, 4, 7)), 10)
    depth = Fraction(rng.choice((3, 5, 6, 10)))
    actual = depth + told - real
    assert actual > 0
    shallow = told < real
    return (
        f"A plate is really {float(real):g} mm thick, but the sender is told {float(told):g} mm. A pocket is "
        f"meant to be {depth} mm deep. How deep does it come out?",
        f"Z 0 lands {float(abs(told - real)):g} mm {'above' if shallow else 'below'} the stock's top, so the "
        f"pocket is <b>{float(actual):g} mm</b> deep ({depth} {'−' if shallow else '+'} "
        f"{float(abs(told - real)):g}). Telling the sender a {'thinner' if shallow else 'thicker'} plate than the real "
        f"one makes every cut {'shallow' if shallow else 'deep'}.",
    )


# 10 concept cards + 2 problems = 12 cards.
PROBLEMS = (
    ("g10-from-plate", 1, make_g10),
    ("wrong-thickness", 1, make_wrong_thickness),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
