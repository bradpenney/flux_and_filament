"""Flashcards for first_project.md (A First Project).

Concept cards: the order of cuts, sizing the board for clamps, the profile bit's numbers from Amana's
chart, Step Down and passes, tabs and ramp, one file per bit, which zeros are set when, checking each
file, and finishing.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="first_project",
    title="A First Project",
    topic="A First Project",
    summary="A V-carved name sign end to end: the order of cuts, two bits in two files, the numbers, the run and the finish.",
    status="published",
)


def cards():
    yield Card("order", "On a sign that's V-carved and then cut free, which cut goes last, and why?",
               "The <b>profile that frees the part</b>. After it, the sign is held only by its tabs; every other cut "
               "needs the board whole and clamped.")
    yield Card("vcarve-first", "Why is the V-carve the worst cut to make on a part that can move?",
               "Its width follows its depth: every <b>0.1 mm</b> off Z zero changes a 90° groove's width by "
               "<b>0.2 mm</b>.")
    yield Card("board", "Why is the board bigger than the sign?",
               "The margin is <b>where the clamps go</b>, clear of the bit's outer edge (path one radius out, edge "
               "another radius beyond).")
    yield Card("edge", "A 1/4-inch bit runs an outside profile. How far beyond the part does its outer edge reach?",
               "<b>6.35 mm</b>: the path is one radius (3.175 mm) out, and the edge another radius beyond that.")
    yield Card("feed", "1/4-inch two-flute spiral, 16,000 RPM, chip load 0.127 mm: what feed rate?",
               "16,000 × 2 × 0.127 = <b>4,064 mm a minute</b>.")
    yield Card("ramp", "How does Amana's chart give the ramp-down feed?",
               "<b>Feed rate ÷ number of flutes</b>: half the feed for a two-flute bit (2,032 mm a minute here).")
    yield Card("passes", "Step Down 4 mm to a Final Depth of −18.5 mm: how many passes?",
               "<b>Five</b>: −4, −8, −12, −16, then a short last one to −18.5, 0.5 mm into the spoilboard.")
    yield Card("upcut", "Why an upcut spiral for a profile through 18 mm, and what's the cost?",
               "It <b>lifts chips out of the deep slot</b>. The cost is fuzz on the top edge, sanded off afterward.")
    yield Card("files", "How does a two-bit job run on GRBL, which can't change tools?",
               "<b>One file per bit</b>: in FreeCAD, Order Output By Tool with Split Output on.")
    yield Card("zeros", "Between the two bits, which zeros are set again?",
               "<b>Only Z</b>, probed for the new bit. X and Y belong to the board; moving them shifts the outline "
               "off the lettering.")
    yield Card("check", "What checks come before each file runs?",
               "The visualizer, GRBL's <b>$C</b> check mode, the <b>Outline</b> trace with Z above the clamps, and an "
               "air run for a new file.")
    yield Card("finish", "What's left to do once the profile finishes?",
               "Unclamp, <b>break or cut the tabs</b>, sand the stubs flush, and sand the upcut's fuzz from the top "
               "edge.")
