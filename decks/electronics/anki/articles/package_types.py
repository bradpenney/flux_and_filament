"""Flashcards for package_types.md (Package Types).

Concept cards only: the article teaches recognition and trade-offs, not a calculation.
They follow it: package is separate from function, the two families, the through-hole
and surface-mount packages met first, chip-size codes, ESD, why packages differ, and
checking the package before ordering.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="package_types",
    title="Package Types",
    topic="Components",
    summary=(
        "Through-hole and surface-mount: TO-92, TO-220 and DIP, SOT-23, SOIC, QFN, TQFP and chip "
        "components, why packages differ, and why only through-hole fits a breadboard."
    ),
    status="published",
)


def cards():
    yield Card(
        "package-not-function",
        "A small transistor and an MCP9700A look identical. Why?",
        "A part's <b>package</b> (how it's built and attaches to a board) is a separate decision from what it "
        "<b>does</b>, and packages are standardized across thousands of unrelated parts. Both are TO-92.",
    )
    yield Card(
        "families",
        "What are the two package families, and which one fits a breadboard?",
        "<b>Through-hole</b>: long legs through the board, the only family a <b>breadboard</b> can hold. "
        "<b>Surface-mount (SMD)</b>: short legs or flat pads soldered on top, in almost all modern products.",
    )
    yield Card(
        "to92",
        "Describe a TO-92 package and what it's used for.",
        "A small <b>half-cylinder</b> with a flat face and <b>three legs in a row</b>: small transistors and "
        "simple analog ICs like the MCP9700A.",
    )
    yield Card(
        "to220",
        "What is a TO-220's metal tab for?",
        "<b>Bolting to a heatsink.</b> It's the package for parts that make real heat: voltage regulators like "
        "the 7805 and LM317, and power transistors.",
    )
    yield Card(
        "dip",
        "What is a DIP package?",
        "<b>Dual in-line</b>: a rectangular body with <b>two parallel rows of legs</b>, the classic hobby IC shape. "
        "The Uno's ATmega328P is one.",
    )
    yield Card(
        "sot23",
        "What is SOT-23 the surface-mount equivalent of?",
        "<b>TO-92</b>: a body a few millimetres long with 3 to 6 short legs, for small transistors and tiny "
        "regulators.",
    )
    yield Card(
        "ic-smd",
        "Tell SOIC, TQFP and QFN apart.",
        "<b>SOIC</b>: legs down both long sides. <b>TQFP</b>: a flat square with legs on <b>all four</b> edges. "
        "<b>QFN</b>: <b>no visible legs</b>, pads underneath.",
    )
    yield Card(
        "chip-codes",
        "What do 0805 and 0603 mean on a chip resistor or capacitor?",
        "Its <b>size in hundredths of an inch</b>: 0805 is 0.08″ × 0.05″. A legless block with two metal end-caps.",
    )
    yield Card(
        "one-chip-two-packages",
        "How do you know package and function are independent choices?",
        "The <b>same chip</b> ships in both families: the ATmega328P is a DIP on the Uno and a surface-mount "
        "<b>TQFP</b> on the Nano, running the same code.",
    )
    yield Card(
        "tradeoffs",
        "Why do manufacturers choose one package over another?",
        "<b>SMD</b>: less board space, cheaper at volume, built for pick-and-place machines. <b>Through-hole</b>: "
        "survives mechanical stress, so connectors stay through-hole. <b>Heat</b>: TO-220 tabs and QFN thermal "
        "pads move it out.",
    )
    yield Card(
        "smd-on-breadboard",
        "How do you prototype with a chip that only comes in SOIC?",
        "Solder it directly to a board, or use a <b>breakout board</b>: a small adapter PCB that brings its pads "
        "out to breadboard-friendly pins.",
    )
    yield Card(
        "esd",
        "How do you protect bare ICs from electrostatic discharge?",
        "Static from your body can silently damage any IC. Use an <b>anti-static wrist strap or mat</b>, and "
        "store spare chips in <b>anti-static foam</b> or their packaging, not a loose bin.",
    )
    yield Card(
        "check-before-ordering",
        "What's the most common mistake when ordering a part, and how do you avoid it?",
        "A part that <b>arrives too small to plug into anything</b>: an SMD version with the same electrical "
        "specs. Check the <b>Package</b> field on the datasheet or the distributor's listing first.",
    )
