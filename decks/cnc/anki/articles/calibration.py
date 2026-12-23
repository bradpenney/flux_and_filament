"""Flashcards for calibration.md (Calibration).

Concept cards: where GRBL keeps its settings, backing up and soft-resetting, the steps-per-millimetre
formula and its three terms, microstepping, measure-and-correct, what different errors mean, maximum rate
and acceleration, soft and hard limits. Problem cards are generated: steps per millimetre from a drive,
and a corrected value from a measured move.
"""

from fractions import Fraction

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="calibration",
    title="Calibration",
    topic="Calibration",
    summary=(
        "GRBL's settings, steps per millimetre from the motor, driver and drive, checking it against a ruler, "
        "maximum rate and acceleration, and soft and hard limits."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "settings",
        "Where does GRBL keep its configuration, and how do you read and change it?",
        "In the controller's <b>permanent memory</b> (EEPROM), as numbered <code>$</code> settings. <code>$$</code> "
        "lists them; <code>$100=40</code> changes one. Copy the <code>$$</code> output somewhere safe first.",
    )
    yield Card(
        "reset-after",
        "What should you do after changing <code>$100</code> to <code>$102</code>, before any move?",
        "A <b>soft reset</b>. GRBL's documentation warns these settings need one to load properly, and a move "
        "sent before then could go to the wrong coordinates.",
    )
    yield Card(
        "formula",
        "How is steps per millimetre calculated?",
        "<b>(steps per revolution × microsteps) ÷ mm per revolution.</b> Steps per revolution is the motor's "
        "(often 200), microsteps the driver's, mm per revolution the drive's.",
    )
    yield Card(
        "mm-per-rev",
        "How far does one motor turn move a belt drive, and a lead screw?",
        "A belt: <b>pulley teeth × the belt's tooth spacing</b> (20 teeth 2 mm apart: 40 mm). A lead screw: "
        "its <b>lead</b>, the distance the nut moves in one turn.",
    )
    yield Card(
        "microstepping",
        "What is microstepping, and what does it cost?",
        "The driver <b>splits each full step into smaller ones</b> (1, 2, 4, 8, 16) for smoother motion. High "
        "values can <b>reduce torque</b>, so GRBL advises the lowest that gives the resolution you need.",
    )
    yield Card(
        "correct",
        "How do you correct steps per millimetre from a measurement?",
        "Command a <b>long</b> move, measure it, then <b>new = current × commanded ÷ measured</b>. Soft-reset "
        "and measure again.",
    )
    yield Card(
        "errors",
        "What do a small error, an error of exactly 2×, and an error that varies each time point to?",
        "<b>Small</b>: a fine calibration correction. <b>Exactly half or double</b>: the driver's microsteps "
        "don't match the formula. <b>Varies</b>: slipping or stalling, which no setting fixes.",
    )
    yield Card(
        "rate-accel",
        "How do you set maximum rate and acceleration?",
        "One axis at a time, <b>raise the value until the motor stalls</b>, then set it <b>10 to 20% below</b>. "
        "Dry-run real G-code afterwards. Maximum rate is also the <code>G0</code> rapid speed.",
    )
    yield Card(
        "soft-limits",
        "What does a soft limit do, and what does it need?",
        "It checks each move against the <b>maximum travel</b> (<code>$130</code> to <code>$132</code>) before it "
        "runs, refuses one that would leave the machine with an alarm, and <b>keeps the position</b>. It needs "
        "homing on.",
    )
    yield Card(
        "hard-limits",
        "What does a hard limit do, and what does it cost?",
        "A <b>limit switch closing</b> halts all motion at once and raises an alarm. The stop is so sudden that "
        "<b>steps are likely lost</b>: home again before anything else.",
    )


def make_steps(rng):
    micro = rng.choice((4, 8, 16))
    if rng.random() < 0.5:
        teeth, pitch = rng.choice(((20, 2), (16, 2), (20, 3)))
        per_rev = Fraction(teeth * pitch)
        drive = f"a {teeth}-tooth pulley on a belt with teeth {pitch} mm apart"
        how = f"{teeth} × {pitch} = {per_rev} mm a turn"
    else:
        per_rev = Fraction(rng.choice((2, 4, 8)))
        drive = f"a lead screw with a {per_rev} mm lead"
        how = f"{per_rev} mm a turn"
    spm = Fraction(200 * micro) / per_rev
    assert spm * per_rev == 200 * micro
    shown = f"{spm}" if spm.denominator == 1 else f"{float(spm):.3f}"
    return (
        f"A 200-step motor, a driver at {micro} microsteps, and {drive}. What steps per millimetre?",
        f"{how}; 200 × {micro} = {200 * micro:,} steps a turn; {200 * micro:,} ÷ {per_rev} = <b>{shown} steps/mm</b>.",
    )


def make_correct(rng):
    current = rng.choice((40, 80, 200))
    commanded = rng.choice((100, 200))
    measured = Fraction(commanded) + Fraction(rng.choice((-12, -8, -5, 5, 8, 10)), 10)
    new = current * commanded / measured
    assert new * measured == current * commanded
    return (
        f"An axis set to {current} steps/mm is told to move {commanded} mm and measures {float(measured):g} mm. "
        f"What is the corrected value?",
        f"new = {current} × {commanded} ÷ {float(measured):g} = <b>{float(new):.2f} steps/mm</b>. It went "
        f"{'too far, so fewer' if measured > commanded else 'short, so more'} steps per millimetre.",
    )


# 10 concept cards + 2 problems = 12 cards.
PROBLEMS = (
    ("steps-per-mm", 1, make_steps),
    ("correct-from-measure", 1, make_correct),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
