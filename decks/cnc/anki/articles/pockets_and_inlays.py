"""Flashcards for pockets_and_inlays.md (Pockets and Inlays).

Cards from FreeCAD's CAM source (PocketBase.py and PocketShape.py: clearing patterns, Step Over and its default,
finishing passes, rest machining, Extra Offset) and Vectric's VCarve Inlay toolpath help (one V-bit, Pocket
Depth, Glue Gap, Surface Clearance, clearance tools).
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="pockets_and_inlays",
    title="Pockets and Inlays",
    topic="CAD/CAM Workflow",
    summary="Clearing a pocket, why a flat inlay's corners clash, and the V-carve inlay's walls and gaps.",
    status="published",
)


def cards():
    yield Card("pocket", "What is a pocket, and what is an inlay?",
               "A pocket: a boundary cleared down to a depth, with a floor. An inlay: a piece of another material glued "
               "into a pocket and cut flush.")
    yield Card("patterns", "FreeCAD Pocket Shape's clearing patterns, and its default?",
               "<b>Offset</b> (default), <b>ZigZag</b>, <b>Line</b>, <b>Grid</b>, or <b>No clearing</b>.")
    yield Card("stepover", "What is Step Over in a pocket, and Pocket Shape's default?",
               "The distance between rows or rings, as a <b>percent of the bit's diameter</b>; default <b>50%</b>.")
    yield Card("zigzag", "Why do a ZigZag pocket's rows alternate climb and conventional?",
               "The bit <b>reverses on every row</b>, so the side of the bit doing the cutting swaps each time.")
    yield Card("finish", "What does a pocket's finishing pass do?",
               "One pass along the wall that clears the stock left from <b>tool deflection</b>.")
    yield Card("rest", "What does Use Rest Machining do?",
               "Skips areas already cleared by earlier operations, so a <b>smaller bit cuts only the corners</b>.")
    yield Card("corners", "Why won't a square plug fit a square pocket cut with the same end mill?",
               "The pocket's <b>inside corners</b> round to the bit's radius; the plug's <b>outside corners</b> stay "
               "sharp.")
    yield Card("flat-fix", "How do you make a flat-bottomed inlay fit?",
               "Round <b>every corner</b> in the drawing to at least the bit's radius, and leave room with "
               "<b>Extra Offset</b>.")
    yield Card("one-bit", "Vectric's one rule for the two halves of a V-carve inlay?",
               "Pocket and plug must use <b>the same V-bit</b>, so the walls slope alike.")
    yield Card("glue-gap", "What is the Glue Gap, and Vectric's common values?",
               "Space between the plug's top and the pocket's floor: <b>0.02–0.2 mm</b> (0.001–0.01 inch), more than "
               "zero.")
    yield Card("tight", "Why does a V-carve inlay wedge tight?",
               "The plug stops when its <b>sloped walls meet</b> the pocket's, short of the floor, so pressing it in "
               "closes the walls.")
    yield Card("clearance", "What is Surface Clearance, and the trade-off?",
               "The gap between the two boards. Bigger: less inlay board to cut away. Smaller: a sturdier plug board.")
