"""Flashcards for resin_safety_and_supports.md (Resin Supports and Safety).

Cards from Kudo3D's Bean Printing Guide v1.1 (supports, orientation, checking slices), Photocentric's 3D printer
LCD resin SDS (hazard statements, first aid, spills, disposal), and CCOHS's pages on allergic contact dermatitis and
glove selection.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="resin_safety_and_supports",
    title="Resin Supports and Safety",
    topic="Resin Printing",
    summary="Where a resin part's supports go, finding missing ones in the slices, and reading a resin's SDS.",
    status="published",
)


def cards():
    yield Card("minima", "Which points on a resin part need a support?",
               "Every <b>local minimum</b>: a point facing down with nothing above it to hang from.")
    yield Card("lift", "How high does the Bean's guide lift a part, and over what base?",
               "<b>5 to 10 mm</b> on supports, over a base <b>0.25–0.3 mm</b> thick.")
    yield Card("thin-base", "Why a thin base and supports rather than a thick base?",
               "Resin <b>shrinks</b> as it cures; a thick base can peel the part off the platform.")
    yield Card("orient", "Four orientation rules from the Bean guide?",
               "Steady (broad end to the platform), <b>small layers</b>, <b>symmetry broken</b>, few supports with "
               "tips on hidden faces.")
    yield Card("tips", "Support size: the two pulls?",
               "Strong enough not to bend or let go (longer = thicker); tips small enough not to leave big scars.")
    yield Card("island", "How do you spot a missing support in the sliced layers?",
               "A <b>white dot not connected to the slice before</b>: an island.")
    yield Card("cup", "How can a resin part become a suction cup?",
               "Shrinkage bends layers into a <b>bowl</b>; an unvented hollow does the same.")
    yield Card("h317", "What does H317 on an SDS mean?", "<b>May cause an allergic skin reaction</b>: a skin sensitizer.")
    yield Card("sensitize", "How does sensitization develop, per CCOHS?",
               "Over <b>4 days to 3 weeks</b>, with no visible sign; once it happens it <b>may last for life</b>.")
    yield Card("gloves", "Why change a splashed glove rather than keep working?",
               "No glove material stays impervious forever: chemicals permeate it over the <b>breakthrough time</b>.")
    yield Card("first-aid", "Resin on skin, and in an eye?",
               "Skin: wash with <b>plenty of soap and water</b>. Eye: rinse with running water <b>15 minutes</b>, see a "
               "doctor.")
    yield Card("spill", "Cleaning up a resin spill?",
               "Absorb into dry earth or sand, into a <b>closed, labelled container</b>; never into a drain (H412).")
