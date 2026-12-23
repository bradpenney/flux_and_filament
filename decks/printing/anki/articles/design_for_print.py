"""Flashcards for design_for_print.md (Designing for Print).

Concept cards from Prusa's modelling guide, Hubs' FDM design guide, Bambu Lab's XY hole compensation page
and Kudo3D's Bean printing guide: chamfers over fillets, elephant's foot, bridges, undersized holes and their
correction, clearance, walls in line widths, small pins, polygon circles, and hollow resin parts.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="design_for_print",
    title="Designing for Print",
    topic="Printing Basics",
    summary="Chamfers over fillets, holes that print small, clearance for parts that move, walls in line widths, and hollow resin parts.",
    status="published",
)


def cards():
    yield Card("chamfer", "On an edge facing down, why a chamfer instead of a fillet?",
               "A fillet's surface starts <b>almost horizontal</b>, a steep overhang that sags. A 45° chamfer never "
               "leans past 45°.")
    yield Card("foot", "What's elephant's foot, and how does a design hide it?",
               "The first layer's <b>flare</b> from being pressed harder. A <b>45° chamfer</b> on edges touching the "
               "plate.")
    yield Card("bridge", "How long can a bridge be and still print cleanly, by Hubs' guide?",
               "Under about <b>5 mm</b>. Longer spans sag; support them or split the part.")
    yield Card("holes", "Why do vertical holes print small?",
               "The nozzle presses each line down, which <b>spreads it sideways into the hole</b>.")
    yield Card("xy", "What does Bambu Studio's XY Hole Compensation do to a hole's diameter?",
               "Adds <b>twice the value</b> entered (each side moves out), and changes only holes.")
    yield Card("xy-calc", "A hole prints 0.24 mm small. What XY Hole Compensation?",
               "Half the shortfall: <b>0.12 mm</b>. Calibrate per filament.")
    yield Card("drill", "Hubs' advice for a hole whose size is critical?",
               "Print it <b>undersized and drill</b> it to size.")
    yield Card("zero", "Why won't a 10 mm pin go into a 10 mm printed hole?",
               "Holes print small, pins slightly large, neither perfectly round. Parts that fit need <b>clearance</b>.")
    yield Card("clearance", "Prusa's starting clearance for parts that move?",
               "At least <b>0.3 mm</b>. Then print a test and adjust.")
    yield Card("walls", "Why draw walls in whole line widths?",
               "Walls are built from <b>whole lines</b> (two loops ≈ 0.87 mm in Bambu's profile). A wall between line "
               "counts prints poorly; under one line doesn't print.")
    yield Card("pins", "Why are printed pins under about 5 mm weak, and what helps?",
               "They're <b>walls only</b>, no infill tying them in. Fillet the base, or print a hole and press in a "
               "metal pin.")
    yield Card("resin-hollow", "Kudo3D's rules for a hollowed resin part?",
               "Walls at least <b>1.5 mm</b>; <b>vent holes</b> at least 2 mm across, close to the base, or the hollow "
               "pulls a vacuum against the film.")
