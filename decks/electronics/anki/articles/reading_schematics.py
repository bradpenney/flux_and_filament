"""Flashcards for reading_schematics.md (How to Read a Schematic).

Concept cards only: the article teaches a reading skill, not a calculation. They follow
its order: what a schematic promises, the first symbols grouped by job, polarity, the
dot rule for crossing wires, tracing a loop, and why the page is not the breadboard.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="reading_schematics",
    title="How to Read a Schematic",
    topic="Reading Circuits",
    summary=(
        "What a schematic promises, the dozen symbols met first, polarity marks, the dot rule "
        "for crossing wires, and tracing current around a complete circuit."
    ),
    status="published",
)


def cards():
    yield Card(
        "promise",
        "What is the one thing a schematic promises?",
        "<b>If two things are joined by a line, they are electrically connected.</b> Like a subway map, it "
        "drops the physical layout and keeps only what connects to what.",
    )
    yield Card(
        "passives",
        "Name the symbols for a resistor, a capacitor, a potentiometer and an inductor.",
        "<b>Resistor</b>: a zig-zag (a plain rectangle in IEC drawings). <b>Capacitor</b>: two parallel "
        "lines, one curved if polarized. <b>Potentiometer</b>: a resistor with an arrow pointing at it. "
        "<b>Inductor</b>: a coil.",
    )
    yield Card(
        "battery",
        "On a battery symbol, which line is positive?",
        "The <b>longer line</b>. The symbol alternates long and short lines.",
    )
    yield Card(
        "ground",
        "What does the ground symbol look like, and what does it mean?",
        "A <b>stack of shrinking lines</b>: the <b>0 V reference</b> every other voltage in the circuit is "
        "measured against.",
    )
    yield Card(
        "switches",
        "How does a pushbutton differ from a switch on a schematic and on the bench?",
        "A <b>switch</b> is drawn as a line that lifts away to break the circuit, and stays where you put it. "
        "A <b>pushbutton</b> only closes <b>while you hold it down</b>.",
    )
    yield Card(
        "diode-led",
        "How do you tell a diode from an LED, and which way does current flow?",
        "Both are a <b>triangle pointing into a bar</b>; an LED adds <b>two arrows</b> pointing away for the "
        "light. Current flows <b>triangle to bar</b>, anode to cathode, and only that way.",
    )
    yield Card(
        "polarity",
        "Which symbols mark a part that must go in one way round?",
        "The <b>LED's arrows</b>, the <b>diode's bar</b>, the <b>battery's long line</b> and the "
        "<b>polarized capacitor's curved plate</b>. Backwards, the circuit fails, the part dies, or an "
        "electrolytic can vent or burst.",
    )
    yield Card(
        "dot",
        "Two wires cross on a schematic. How do you tell whether they are connected?",
        "<b>A filled dot</b> at the crossing means joined. <b>No dot</b> means they just pass over each other. "
        "Careful drafters stagger junctions into T-shapes so four wires never meet at one point.",
    )
    yield Card(
        "trace",
        "How do you read a complete circuit?",
        "Start at the source's <b>positive terminal</b>, <b>follow the connections</b>, and name each symbol "
        "as you pass it, back to the negative terminal. A dense schematic is many such loops sharing a "
        "source and ground.",
    )
    yield Card(
        "not-layout",
        "A resistor is drawn along the top of a schematic. Where does it go on the breadboard?",
        "<b>Anywhere</b>, as long as it sits electrically in the same place. A schematic shows connections, "
        "not physical positions; turning it into a layout is the breadboard's job.",
    )
