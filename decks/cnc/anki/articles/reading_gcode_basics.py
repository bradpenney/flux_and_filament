"""Flashcards for reading_gcode_basics.md (Reading G-code).

Concept cards: words and comments, the setup lines, G0 and G1, modal commands, arcs
and planes, work offsets, spindle and end-of-program codes, why generated files are
long, how to read one, and running a file safely. Problem cards are generated: the
modal state a line inherits, and what a line does.
"""

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="reading_gcode_basics",
    title="Reading G-code",
    topic="Reading G-code",
    summary=(
        "Words, comments and modal state, the small vocabulary of G0, G1, G2, G3, G54, M3 and M5, why generated "
        "files run to thousands of lines, how to read the skeleton, and previewing before you cut."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "what",
        "What is G-code, and where does a file usually come from?",
        "The <b>plain-text language</b> a CNC controller reads, one instruction per line. A <b>CAM</b> program works "
        "out the paths and its <b>post-processor</b> writes them in the controller's dialect.",
    )
    yield Card(
        "words",
        "What is a G-code word, and how are comments written?",
        "A <b>letter followed by a number</b>, such as <code>X50</code> or <code>F300</code>. Anything after a "
        "<code>;</code> or between <code>( )</code> is a comment; GRBL accepts both.",
    )
    yield Card(
        "setup",
        "What do G21, G90 and G54 at the top of a file set?",
        "<b>G21</b>: millimetres (G20 is inches). <b>G90</b>: absolute positioning, measured from work zero. "
        "<b>G54</b>: use the work coordinate system you set.",
    )
    yield Card(
        "g0-g1",
        "What is the difference between G0 and G1?",
        "<b>G0</b> is a rapid at top speed, with nothing cut. <b>G1</b> is a straight move at the set <b>feed rate</b>, "
        "an actual cut. A G1 with a small Z move is almost always a plunge.",
    )
    yield Card(
        "modal",
        "What does modal mean in G-code?",
        "A command <b>stays in effect on every later line</b> until changed: feed rate, motion mode, units, work "
        "offset. A line without an F runs at the <b>last F set</b>, not \"no feed rate\".",
    )
    yield Card(
        "arcs",
        "What do G2 and G3 do, and what are I and J?",
        "<b>G2</b> cuts a clockwise arc and <b>G3</b> a counterclockwise one, in one line. <b>I</b> and <b>J</b> give "
        "the arc's centre as X and Y offsets from the start point, in the XY plane set by G17.",
    )
    yield Card(
        "spindle",
        "What do M3, M5, M2 and M30 do?",
        "<b>M3 S18000</b> starts the spindle at 18,000 RPM; <b>M5</b> stops it. <b>M2</b> and <b>M30</b> end the "
        "program. M3 near the top and M5 at the bottom are a job's skeleton.",
    )
    yield Card(
        "wall",
        "Why does a generated file run to thousands of lines?",
        "CAM often <b>flattens a curve into hundreds of tiny G1 segments</b>, each its own line, all inheriting one "
        "earlier F. The line count reflects how the shape was approximated, not how long it takes.",
    )
    yield Card(
        "how-to-read",
        "How do you read a generated G-code file without getting lost?",
        "<b>Scan for M codes</b> first (and M6 tool changes or G4 pauses), <b>treat a run of G1 lines as one cut</b>, "
        "and <b>watch for a new F or S</b>, where feed or spindle speed changes.",
    )
    yield Card(
        "no-g0-plunge",
        "Why is G0 never used to plunge into material?",
        "A rapid ignores cutting forces and the <b>chip load</b>, the thickness each cutting edge takes per revolution, "
        "so it can snap the bit or stall the spindle. Anything that removes material is G1, G2 or G3.",
    )
    yield Card(
        "sender",
        "What is a sender?",
        "A program that <b>streams the file to the controller line by line</b> and shows what's happening, such as "
        "Universal Gcode Sender (UGS), which includes a visualizer.",
    )
    yield Card(
        "air-run",
        "How do you test a new file before its first real cut?",
        "<b>Preview</b> it in the sender's visualizer, then <b>run it in the air</b>: set Z zero about 25 mm above the "
        "stock, spindle off, and watch it trace. Reset Z zero on the surface before cutting.",
    )
    yield Card(
        "stops",
        "What is the difference between feed hold and the emergency stop?",
        "<b>Feed hold</b> pauses motion and can be resumed. The <b>emergency stop</b> cuts power to the motors and "
        "spindle, for when something goes wrong faster than a pause can help.",
    )


# ------------------------------------------------------------------ problem makers


def make_modal(rng):
    f1, f2 = rng.sample((300, 500, 800, 1200), 2)
    change = rng.random() < 0.5
    lines = ["G21", "G90", "G0 X0 Y0", f"G1 Z-3 F{f1}", "G1 X40"]
    if change:
        lines.append(f"G1 Y20 F{f2}")
    lines.append("X60 Y30")
    feed = f2 if change else f1
    why = (f"F{f2} on the line before replaced F{f1}" if change else f"F{f1} was set on the plunge and never changed")
    program = "<br>".join(f"<code>{line}</code>" for line in lines)
    return (
        f"In this program, what does the last line do, and at what feed rate?<br>{program}",
        f"A <b>G1</b> straight cut to X60 Y30 at <b>{feed} mm/min</b>: the motion mode and the feed rate are modal, "
        f"and {why}. Units are millimetres (G21), absolute from work zero (G90).",
    )


LINES = (
    ("G0 Z5", "A <b>rapid</b> up to 5 mm above work zero, nothing cut: lifting clear before moving."),
    ("G1 Z-2 F250", "A <b>plunge</b>: a straight feed down to 2 mm below work zero at 250 mm/min."),
    ("M3 S16000", "<b>Start the spindle</b> at 16,000 RPM."),
    ("M5", "<b>Stop the spindle.</b>"),
    ("G20", "Switch to <b>inches</b>: every number after it is read in inches."),
    ("G2 X20 Y0 I10 J0", "A <b>clockwise arc</b> to X20 Y0, centred 10 mm along X from its start point."),
    ("G54", "Use the first <b>work coordinate system</b>, the work zero you set."),
    ("M30", "<b>End of program.</b>"),
)


def make_line(rng):
    line, meaning = rng.choice(LINES)
    return (f"What does <code>{line}</code> do (GRBL, currently in millimetres and absolute mode)?", meaning)


# 13 concept cards + 2 problems = 15 cards.
PROBLEMS = (
    ("modal-state", 1, make_modal),
    ("read-line", 1, make_line),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
