"""Flashcards for wood_and_grain.md (Materials and Cutting).

Concept cards: grain and the four cut directions, tear-out, slope of the grain, hardwood vs softwood, Janka,
hardness across species, plywood cross-graining and face veneers, MDF's make-up and costs, chip load by
material (Freud), wood movement, and MDF's formaldehyde. One worked problem: a feed rate per sheet.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="wood_and_grain",
    title="Wood and Grain",
    topic="Materials and Cutting",
    summary=(
        "Grain direction and tear-out, Janka hardness and why hardwood names the tree, and what plywood and MDF "
        "do to a router bit's chip and edge."
    ),
    status="published",
)


def cards():
    yield Card("grain-directions", "Name the four ways a cut can meet wood grain, and which is cleanest.",
               "With the grain (clean), against the grain (chipping or tear-out), across the grain, and end grain "
               "(at right angles to the fibres).")
    yield Card("tear-out", "What is tear-out?",
               "Fibres lifted and torn out of the surface instead of sheared off, leaving a ragged pit below the "
               "intended cut line. It comes from cutting against the grain.")
    yield Card("slope", "What is the slope of the grain, and why does it matter on a CNC router?",
               "How far the fibres deviate from the board's face. It makes one direction along an edge cut clean and "
               "the other tear, and a toolpath around a part travels every direction.")
    yield Card("hard-soft", "What do 'hardwood' and 'softwood' actually mean?",
               "The tree: hardwood comes from flowering (angiosperm) trees, softwood from gymnosperms such as conifers. "
               "Not hardness: balsa is a hardwood.")
    yield Card("janka", "What does the Janka hardness test measure?",
               "The force to press an 11.28 mm steel ball halfway into the wood (a 1 cm² circle), given in "
               "pounds-force (lbf) in the United States.")
    yield Card("janka-values", "Rough Janka hardness of balsa, eastern white pine, Douglas fir and hard maple?",
               "Balsa 67 lbf, eastern white pine 380, Douglas fir 620, hard maple 1,450 (The Wood Database).")
    yield Card("plywood", "How is plywood built, and what does cross-graining buy?",
               "Veneers glued with each layer's grain at right angles to the next, usually an odd number. Less "
               "splitting when nailed at the edges, less swelling and shrinking, even strength along the face.")
    yield Card("plywood-faces", "Why does the bottom of a pocket in plywood look worse than its face?",
               "Face veneers are of a higher grade than the core veneers, and a pocket cuts down into the core.")
    yield Card("mdf", "What is MDF made of, and what three practical costs does it carry?",
               "About 82% wood fibre, 9% urea-formaldehyde glue, 8% water, 1% wax; no knots or rings. It dulls "
               "high-speed steel (carbide almost mandatory), splits when screwed into the edge, and swells when soaked.")
    yield Card("chip-by-material", "Freud's starting chip loads for a 1/4-inch solid carbide bit: which material is "
               "highest, which lowest?",
               "MDF/particle board highest (0.013–0.017 in), plywood lowest (0.006–0.009 in); softwood 0.010–0.012, "
               "hardwood 0.008–0.011.")
    yield Card("movement", "Which way does solid wood move with moisture, and how much?",
               "Across the grain: 2–10% from green to dry, tangential about twice radial. Along the grain: only "
               "0.1–0.3%, usually ignored.")
    yield Card("mdf-safety", "What extra hazard does cutting MDF carry, beyond wood dust?",
               "Its urea-formaldehyde glue releases formaldehyde, a known human carcinogen. Collect the dust, wear "
               "a respirator, and seal every face when painting.")
    yield Card("problem-feed", "Practice: a 1/4-inch two-flute bit at 16,000 RPM. Using Freud's low ends "
               "(plywood 0.006 in, MDF 0.013 in), what feed rate for each, in mm a minute?",
               "Feed = RPM × flutes × chip load. Plywood: 16,000 × 2 × 0.1524 mm = 4,877 mm/min. MDF: 16,000 × 2 × "
               "0.3302 mm = 10,566 mm/min.")
