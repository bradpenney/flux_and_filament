"""Flashcards for running_a_job.md (Machine Control).

Concept cards: why GRBL powers up in Alarm, homing versus unlocking, its states, real-time commands, check
mode, Outline, feed hold and the spindle, resuming, soft reset and hard limits, overrides, starting partway,
and work zero after a reset. The problem card is generated: which state a command leads to, and whether the
position survives.
"""

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="running_a_job",
    title="Running a Job",
    topic="Machine Control",
    summary=(
        "GRBL's states and the sender controls that move between them: homing and zeroing, check mode and "
        "Outline, feed hold and resume, soft reset and alarms, overrides, and starting partway through a file."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "alarm-on-power-up",
        "Why does a GRBL machine with homing enabled power up in Alarm?",
        "Because it <b>doesn't know its position</b>: its stepper motors report nothing back. It refuses to move "
        "until it's homed.",
    )
    yield Card(
        "home-vs-unlock",
        "What is the difference between <code>$H</code> and <code>$X</code>?",
        "<b><code>$H</code></b> homes the machine and establishes machine zero. <b><code>$X</code></b> unlocks the "
        "alarm without homing: for emergencies, such as jogging off a limit switch. The position isn't trusted.",
    )
    yield Card(
        "states",
        "What states does GRBL move between during a job?",
        "<b>Alarm</b>, <b>Idle</b>, <b>Jog</b>, <b>Check</b>, <b>Run</b> and <b>Hold</b>. Every sender control "
        "moves it from one to another; the sender's read-out shows which.",
    )
    yield Card(
        "realtime",
        "What are GRBL's real-time commands for hold and resume, and what makes them different?",
        "<b><code>!</code></b> feed hold and <b><code>~</code></b> resume. GRBL acts on them <b>the instant they "
        "arrive</b>, even in the middle of a running file.",
    )
    yield Card(
        "check-mode",
        "What does GRBL's check mode (<code>$C</code>) do?",
        "It <b>parses every line</b> as for a real run but <b>moves nothing</b>, ignores pauses and keeps the "
        "spindle off, so bad lines show up as errors before cutting. Leaving it soft-resets GRBL.",
    )
    yield Card(
        "outline",
        "What does UGS's Outline action do, and what must you do first?",
        "It traces the job's edge in <b>X and Y only, at the current Z</b>, to show the job fits the stock and "
        "clears the clamps. <b>Raise Z above the clamps first</b>: it doesn't lift the bit.",
    )
    yield Card(
        "feed-hold",
        "What does a feed hold stop, and what does it keep?",
        "It decelerates the axes to a stop, so the <b>position is kept</b> and <code>~</code> resumes exactly. It "
        "does <b>not stop the spindle</b>: the bit keeps turning.",
    )
    yield Card(
        "soft-reset",
        "What happens after a soft reset (Ctrl-X) or a hard limit during motion?",
        "The axes stop instantly, steps may be lost, and GRBL goes to <b>Alarm</b>: position may be lost. "
        "<b>Home again</b> before anything else.",
    )
    yield Card(
        "hold-vs-reset",
        "When do you use feed hold, and when soft reset?",
        "<b>Hold to pause, reset to abort.</b> A hold keeps the job and the position; a reset during motion "
        "throws both away. The emergency stop is for when neither is fast enough.",
    )
    yield Card(
        "overrides",
        "What can UGS's overrides change during a running job?",
        "The <b>feed rate, live</b>, without regenerating the file: speed up a cut making dust, slow down one "
        "that chatters.",
    )
    yield Card(
        "run-from",
        "What is the risk in starting a file partway through, with Run From...?",
        "The skipped lines set the <b>modal state</b>: units, <code>G90</code>, <code>G54</code>, the feed rate, "
        "and <code>M3</code> with its speed. Re-establish them, spindle turning, before any cutting move.",
    )
    yield Card(
        "zero-after-reset",
        "After a reset mid-cut and re-homing, is work zero still good?",
        "Usually: GRBL keeps the <b><code>G54</code> offset in permanent memory</b>, measured from machine zero, so "
        "homing puts it back on the same spot. Check with Return to zero, in case the stock moved.",
    )


EVENTS = (
    ("<code>$H</code> from Alarm", "<b>Idle</b>, with machine zero found: position known."),
    ("<code>$X</code> from Alarm", "<b>Idle</b>, without homing: the position is <b>not trusted</b>."),
    ("<code>!</code> while running", "<b>Hold</b>: axes decelerate and stop, position kept, spindle still turning."),
    ("<code>~</code> while held", "<b>Run</b>: the job resumes exactly where it paused."),
    ("Ctrl-X while moving", "<b>Alarm</b>: the axes stopped instantly, position may be lost. Home again."),
    ("an axis hitting a limit switch mid-job", "<b>Alarm</b> (a hard limit): position likely lost. Home again."),
    ("<code>$C</code> from Idle", "<b>Check</b>: lines are parsed, nothing moves, spindle off."),
)


def make_event(rng):
    event, result = rng.choice(EVENTS)
    return (f"What state does GRBL end up in after {event}, and does it still know its position?", result)


# 12 concept cards + 1 problem = 13 cards.
PROBLEMS = (
    ("state-after", 1, make_event),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
