"""Flashcards for gcode_arcs_and_offsets.md (Arcs, Modes and Offsets).

Cards from GRBL v1.1's Commands wiki ($G, $#, modal groups and defaults, persistence), its README (supported
codes), its gcode.c (the arc radius check, the work-position formula), and LinuxCNC's G-code reference (G2/G3
formats, G10 L2 and L20, G92).
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="gcode_arcs_and_offsets",
    title="Arcs, Modes and Offsets",
    topic="Reading G-code",
    summary="How a G2 or G3 arc is defined and checked, the modes a controller keeps, and the offsets that set zero.",
    status="published",
)


def cards():
    yield Card("g2g3", "G2 vs G3, and seen from where?",
               "<b>G2</b> clockwise, <b>G3</b> counterclockwise, seen from the positive end of the arc's axis: from "
               "above in G17.")
    yield Card("ij", "In centre format, what are I and J?",
               "The X and Y distances from the arc's <b>start</b> to its <b>centre</b>.")
    yield Card("err33", "When does GRBL reject an arc with error 33?",
               "When the start and end radii differ by over <b>0.5 mm</b>, or over both <b>0.005 mm</b> and "
               "<b>0.1%</b> of the radius.")
    yield Card("r-format", "Radius format: what does a negative R mean, and where is it a poor choice?",
               "An arc of <b>more than 180°</b>. Poor near 180° and 360°; it can't draw a full circle.")
    yield Card("helix", "What does adding a Z word to a G2 or G3 do?",
               "Z moves during the arc: a <b>helix</b>, as in a helical ramp entry.")
    yield Card("modal", "What is a modal command?",
               "One that <b>stays in force</b> for every following line until another from its group replaces it.")
    yield Card("defaults", "GRBL's power-up modes for units, distance and plane?",
               "<b>G21</b> millimetres, <b>G90</b> absolute, <b>G17</b> XY plane (with G54 and G0).")
    yield Card("g91", "G1 X10 with the bit at X30: where does it go in G90, and in G91?",
               "G90: <b>to X10</b>. G91: <b>10 mm further, to X40</b>.")
    yield Card("wpos", "GRBL's formula for work position?",
               "Machine position − work offset (G54…G59) − <b>G92</b> − tool length offset.")
    yield Card("l2-l20", "G10 L2 vs G10 L20?",
               "<b>L2</b> sets the offset to a machine coordinate; <b>L20</b> makes the current position a given work "
               "value.")
    yield Card("g92", "What does G92 do, and what happens to it at a GRBL reset?",
               "Shifts <b>every</b> coordinate system so the current point reads the given value; GRBL <b>clears it</b> "
               "at reset. G92.1 clears it too.")
    yield Card("dollar", "Which GRBL commands show the modes, and the offsets?",
               "<b>$G</b> for the parser's modes; <b>$#</b> for G54–G59, G28/G30, G92, TLO and the last probe.")
