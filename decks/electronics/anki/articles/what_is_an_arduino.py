"""Flashcards for what_is_an_arduino.md (What Is an Arduino?).

Concept cards only: the article introduces the board, the microcontroller and the shape
of a sketch, with no calculation. They follow its order: the board's parts, finding a
pin, what a microcontroller is, the sketch and its language, the skeleton's punctuation,
setup() and loop(), and comments.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="what_is_an_arduino",
    title="What Is an Arduino?",
    topic="Microcontrollers",
    summary=(
        "The Arduino Uno board and its parts, what a microcontroller is, sketches in C++, and the "
        "punctuation and pattern of setup() and loop()."
    ),
    status="published",
)


def cards():
    yield Card(
        "usb",
        "What two jobs does the Uno's USB port do?",
        "It <b>powers the board</b>, and it's the path your <b>code travels to the chip</b>. The power jack runs "
        "the board away from a computer.",
    )
    yield Card(
        "onboard-led",
        "What is the Uno's LED marked L, and why is it useful?",
        "A small LED wired to <b>pin 13</b>. It needs no wiring, so blinking it is the first test that a program "
        "has reached the board at all.",
    )
    yield Card(
        "finding-pins",
        "An article says \"pin 3\". How do you find it on the board?",
        "Read the tiny printed label (the <b>silkscreen</b>) beside the socket, not by counting. Digital pins are "
        "<b>0 to 13</b> along one edge, analog pins <b>A0 to A5</b> on another, and any GND is as good as another.",
    )
    yield Card(
        "microcontroller",
        "What is a microcontroller?",
        "A <b>tiny, self-contained computer on one chip</b>: a processor, a little memory and pins to the outside "
        "world, with no screen or operating system, running <b>one program</b> from power-on. The Uno's is the "
        "ATmega328P.",
    )
    yield Card(
        "memory",
        "How much memory does the Uno's ATmega328P have?",
        "<b>32 KB</b> for programs and <b>2 KB</b> for working data.",
    )
    yield Card(
        "sketch",
        "What is a sketch, and what language is it written in?",
        "Arduino's name for the <b>program</b> you load onto the board: a text file of <b>C++</b>, with Arduino's "
        "ready-made functions (pinMode, digitalWrite and others) added on top.",
    )
    yield Card(
        "skeleton",
        "What two functions does every sketch have, and why must they be spelled exactly?",
        "<b>void setup()</b> and <b>void loop()</b>. The board calls them for you, looking them up <b>by name</b>; "
        "you never call them yourself.",
    )
    yield Card(
        "setup-loop",
        "When do setup() and loop() run, and what belongs in each?",
        "<b>setup()</b> runs <b>once</b> at power-on or reset: one-time jobs like pinMode(). <b>loop()</b> then runs "
        "<b>again and again</b> while the board has power: anything the program keeps doing.",
    )
    yield Card(
        "punctuation",
        "In a sketch, what do the parentheses, the curly braces and void mean?",
        "<b>( )</b> hold what a function needs (empty for setup and loop). <b>{ }</b> hold what it does. "
        "<b>void</b> means it hands back no answer.",
    )
    yield Card(
        "semicolon",
        "Why won't a sketch build if an instruction is missing its ;?",
        "The semicolon is a <b>full stop</b>: it tells the tools where an instruction ends. Without it, they can't "
        "tell.",
    )
    yield Card(
        "comments",
        "What does // mean in a sketch?",
        "The rest of the line is a <b>comment</b>: a note for a human reader that the board <b>ignores</b> completely.",
    )
