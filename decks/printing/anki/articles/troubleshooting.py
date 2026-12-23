"""Flashcards for troubleshooting.md (Troubleshooting Prints).

Concept cards only, from Bambu Lab's print-quality pages: spaghetti (first-layer and mid-print), stringing
and oozing, under-extrusion, interlayer cracking, and clogs.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="troubleshooting",
    title="Troubleshooting Prints",
    topic="Materials and Fixes",
    summary="Spaghetti, stringing, under-extrusion, cracks between layers and clogs: what each looks like, and the causes to check.",
    status="published",
)


def cards():
    yield Card("spaghetti", "What is spaghetti, and why is it a symptom rather than a cause?",
               "A nest of loose filament: the part failed (warped loose, collapsed, knocked over) and the printer "
               "<b>kept extruding into the air</b>. The cause happened earlier.")
    yield Card("when", "What's the first question to ask about spaghetti?",
               "<b>When did it start?</b> At the first layer (adhesion) or partway up (warping, collapse, scraping).")
    yield Card("plate", "What does Bambu call the most common cause of first-layer spaghetti?",
               "A <b>dirty plate</b>: dust, grease, fingerprints. Wash with warm water and dish soap; hold it by the edges.")
    yield Card("first-layer", "First-layer spaghetti: the causes after a dirty plate?",
               "Wrong <b>plate type</b> in the slicer, <b>levelling</b>, <b>wet filament</b>, and a first layer faster "
               "than <b>30 mm/s</b>.")
    yield Card("scraping", "A 'clunk' mid-print, then the part knocked loose. Two causes and fixes?",
               "The nozzle dragged across the part (<b>Z hop</b>), or the footprint was too small to stay put (a "
               "<b>brim</b>, 5–8 mm wide).")
    yield Card("stringing", "Stringing: what to check, in order?",
               "<b>Dry the filament</b>; then retraction (length <b>2 mm or less</b>), a lower nozzle temperature, and "
               "shorter travel (parts closer, Avoid crossing wall). A worn or wrong nozzle too.")
    yield Card("under", "Under-extrusion across the whole part: the two kinds of cause?",
               "Something <b>resisting the filament</b> (tangled spool, kinked tube, gears, partial clog), or the hotend "
               "<b>can't melt it fast enough</b> for the speed. Then the flow ratio.")
    yield Card("corners", "Under-extrusion only at corners points to what?",
               "<b>Pressure advance</b>, the extrusion adjustment for slowing into and speeding out of corners. Run "
               "flow dynamics calibration.")
    yield Card("cracks", "Cracks between layers in ABS, ASA or PC: the fixes?",
               "Give layers more heat and time to bond: <b>slower walls</b>, <b>less part cooling</b>, bed <b>5–10 °C</b> "
               "warmer. A slight clog can look the same.")
    yield Card("extruder-clog", "What causes a clog in the extruder rather than the nozzle?",
               "Deformed filament at the gears: a <b>hot chamber softening PLA or PETG</b> (open the door), worn gears, "
               "very soft filament like TPU 85A, or uneven diameter.")
    yield Card("nozzle-clog", "What causes a nozzle clog?",
               "Plastic not melting or flowing: <b>too cold</b>, <b>too fast</b>, or <b>debris</b> inside (fibre-filled "
               "filaments leave it).")
    yield Card("test", "How does Bambu's hand-extrusion test tell a clear nozzle from a problem?",
               "At 220 °C, extrude PLA by hand. <b>Long, smooth, straight down</b>: nozzle and gears fine. <b>Short, "
               "rough</b>: narrowed nozzle or faulty gear.")
