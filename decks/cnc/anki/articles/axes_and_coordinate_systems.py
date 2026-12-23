"""Flashcards for axes_and_coordinate_systems.md (Axes and Coordinate Systems).

Concept cards: the three axes and the right-hand rule, machine zero and homing, work
zero and G54, setting Z, and why a stale work zero ruins a cut. Problem cards are
generated: reading a coordinate, and what to redo after a change on the machine.
"""

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="axes_and_coordinate_systems",
    title="Axes and Coordinate Systems",
    topic="Machine Foundations",
    summary=(
        "X, Y and Z and the right-hand rule, machine zero and homing, work zero and G54, setting Z with paper or a "
        "touch plate, and why a stale work zero ruins a cut."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "axes",
        "What do a CNC router's X, Y and Z axes mean?",
        "<b>X</b> side to side, <b>Y</b> front to back, <b>Z</b> up and down, the direction the spindle plunges. "
        "Every position is one value on each: a <b>coordinate</b> such as <code>X10 Y25 Z-3</code>.",
    )
    yield Card(
        "right-hand",
        "Which way is positive Z, and what does a negative Z mean?",
        "By the <b>right-hand rule</b> (thumb +X, index +Y, middle finger +Z), <b>up is positive</b>. A negative Z is "
        "a depth: <code>Z-3</code> is 3 mm below work zero, usually the top of the stock.",
    )
    yield Card(
        "steppers",
        "Why doesn't a hobby router know where it is when it powers up?",
        "Its <b>stepper motors report nothing back</b>: the controller knows position only by <b>counting the steps "
        "it sent</b>, and that count is lost at power-off.",
    )
    yield Card(
        "homing",
        "What does homing do?",
        "Drives each axis to its <b>limit switch</b>; where it triggers becomes <b>machine zero</b> (the machine "
        "coordinate system), fixed to the frame. Home at the start of every session.",
    )
    yield Card(
        "no-home",
        "What can go wrong if you run a job without homing?",
        "The controller trusts wherever it powered on, so a job or long jog can drive an axis <b>past its physical "
        "limit</b>: stripping a belt, skipping steps, or running the spindle into the frame.",
    )
    yield Card(
        "work-zero",
        "What is work zero, and where is it stored?",
        "A point <b>you set on the workpiece</b>, usually a top corner, as X0 Y0 Z0. In GRBL it's a work coordinate "
        "system offset, most often <b>G54</b> (slots G54 to G59).",
    )
    yield Card(
        "why-work-zero",
        "Why are G-code coordinates measured from work zero, not machine zero?",
        "The stock <b>moves every time you clamp a new piece</b>. Measured from work zero, the same file cuts correctly "
        "wherever the stock sits, as long as you set G54 for it.",
    )
    yield Card(
        "set-z",
        "What are the two common ways to set Z zero?",
        "The <b>paper method</b>: lower the bit until it just grips a sheet (about 0.1 mm off). A <b>touch plate</b>: "
        "the bit closes a circuit on a plate of known thickness, which the controller subtracts.",
    )
    yield Card(
        "z-surface",
        "Top of stock or spoilboard: which should be Z zero?",
        "The <b>top of the stock</b> is usual, since depths are measured from the carved surface. The <b>spoilboard</b> "
        "makes through-cuts reliable when stock thickness varies. Either way, it must match the G-code file's choice.",
    )
    yield Card(
        "stale-zero",
        "Why is a stale work zero dangerous, and what check prevents it?",
        "GRBL <b>keeps G54 through a power-off</b>, so new or moved stock runs against yesterday's zero: into a clamp, "
        "the spoilboard, or the wrong spot, at rapid speed. Jog to <b>X0 Y0</b> and check by eye first.",
    )
    yield Card(
        "g53",
        "What is G53 for, and what are its limits in GRBL?",
        "A move in <b>machine coordinates</b>, such as to a fixed tool-change or parking spot. In GRBL it applies only "
        "to its own line, with a G0 or G1 (<code>G53 G0 Z-5</code>).",
    )


# ------------------------------------------------------------------ problem makers


def make_coordinate(rng):
    x, y = rng.choice((10, 25, 40, 60)), rng.choice((5, 15, 30, 50))
    z = rng.choice((-1, -3, -6, 5, 10))
    zdesc = (f"<b>{-z} mm below</b> work zero, so cutting into the stock" if z < 0
             else f"<b>{z} mm above</b> work zero, clear of the stock")
    return (
        f"With work zero at the top front-left corner of the stock, where is <code>X{x} Y{y} Z{z}</code>?",
        f"{x} mm along X and {y} mm along Y from that corner, and {zdesc}. Up is positive Z.",
    )


SITUATIONS = (
    ("The machine was switched off overnight; the same stock is still clamped exactly where it was.",
     "<b>Home</b> it: the step count was lost at power-off. G54 is kept in GRBL's memory, but check it by jogging to "
     "X0 Y0 before running."),
    ("Mid-job, the workpiece shifts and you re-clamp it.",
     "<b>Set work zero (G54) again</b>: the stock moved relative to the frame. Homing doesn't need redoing; machine "
     "zero hasn't changed."),
    ("You clamp a new piece of stock for tomorrow's job, with the machine still on and homed.",
     "<b>Set work zero (G54)</b> on the new piece: GRBL still holds the old one, measured from where the last stock "
     "sat."),
)


def make_redo(rng):
    situation, answer = rng.choice(SITUATIONS)
    return (f"{situation} What do you need to redo before cutting?", answer)


# 11 concept cards + 2 problems = 13 cards.
PROBLEMS = (
    ("read-coordinate", 1, make_coordinate),
    ("what-to-redo", 1, make_redo),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
