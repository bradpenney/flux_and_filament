"""Flashcards for arduino_cli.md (arduino-cli).

Cards from the article's own body and Quick Recap.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="arduino_cli",
    title="arduino-cli",
    topic="Practical Tools",
    summary="Installing arduino-cli and the AVR core, finding the port and FQBN, the one compile-and-upload command, and serial output.",
    status="published",
)


def cards():
    yield Card('core', 'What must you install before arduino-cli can build for an Uno?',
               'A <b>core</b>: <code>core update-index</code>, then <code>core install arduino:avr</code>.')
    yield Card('command', 'The one command that builds and uploads a sketch?',
               '<code>arduino-cli compile --upload -p PORT --fqbn BOARD .</code>, run from inside the sketch folder.')
    yield Card('dot', 'In the compile command, what is the final <code>.</code>?',
               'The <b>sketch</b>: the current folder.')
    yield Card('two-facts', 'Which two facts does the upload need, and where do they come from?',
               'The <b>port</b> (where the board is) and the <b>FQBN</b> (what it is), both from <code>arduino-cli board list</code>.')
    yield Card('folder', 'What is a sketch, on disk?',
               'A <b>folder</b> containing a <code>.ino</code> file of the same name.')
    yield Card('language', 'What language are Arduino sketches?',
               '<b>C++</b>. The core calls <code>setup()</code> once and <code>loop()</code> forever.')
