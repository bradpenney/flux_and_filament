"""Flashcards for drying_and_storage.md (Drying and Storing Filament).

Concept cards only, from Bambu Lab's Filament Drying Recommendations page and the datasheets: what water
does in the nozzle, the signs, when to dry, the three methods and their limits, and storage.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="drying_and_storage",
    title="Drying and Storing Filament",
    topic="Materials and Fixes",
    summary="What water does in a hot nozzle, the signs of a wet spool, when and how to dry it, and storing filament dry.",
    status="published",
)


def cards():
    yield Card("steam", "What does absorbed water do when wet filament reaches the hot nozzle?",
               "It turns to <b>steam</b>, which expands the melt, raises the flow and makes the extrusion <b>unstable</b>.")
    yield Card("signs", "What are the signs of a wet spool?",
               "<b>Popping</b> from the nozzle, <b>bubbles</b> in the extrusion, more <b>stringing</b>, rough surfaces, "
               "<b>holes</b>, and weaker layer bonds.")
    yield Card("when", "When does Bambu recommend drying before printing?",
               "After long exposure to air; when you can't be sure it was kept sealed; when the signs appear; for parts "
               "with high demands on looks, accuracy or strength; and for filaments that absorb water readily (TPU, PETG, PC, nylon).")
    yield Card("required", "For which filaments does Bambu's table make drying <i>required</i> rather than recommended?",
               "<b>TPU, PC and the nylon composites</b>. For PLA, PETG, ABS and ASA it's recommended.")
    yield Card("oven", "Convection-oven drying for PLA, PETG and TPU (Bambu's table)?",
               "PLA <b>50 °C</b>, PETG <b>60–65 °C</b>, TPU 95A HF <b>70 °C</b>, each for <b>8 hours</b>. Not a microwave "
               "or kitchen oven.")
    yield Card("bed", "Can you dry filament on the A1 mini's heatbed?",
               "<b>No.</b> Bambu allows heatbed drying only on <b>enclosed</b> printers; the A1 mini is open-frame. On an "
               "enclosed printer: spool in a cover, 12 hours, flipped every 6.")
    yield Card("ams", "What's the AMS 2 Pro's drying limit, and what does it mean?",
               "<b>65 °C</b> at most: enough for PLA and PETG, but it may not fully dry ABS, ASA, TPU or PC.")
    yield Card("spool", "What limits the drying temperature besides the filament?",
               "The <b>spool</b>: Bambu rates low-temperature spools to <b>70 °C</b> and high-temperature ones to <b>90 °C</b>.")
    yield Card("mixed", "Why not dry a PLA spool alongside ABS?",
               "ABS dries at about 80 °C, well above where PLA softens (54 °C HDT); the PLA can deform.")
    yield Card("after", "What should happen right after drying?",
               "Let it cool <b>5–10 minutes</b>, then seal it away at once and use it soon: left out, it absorbs water again.")
    yield Card("storage", "How should filament be stored (Bambu datasheets)?",
               "<b>Sealed, with desiccant, below 20% relative humidity</b>, during printing as well as between prints.")
    yield Card("hygrometer", "A filament box's hygrometer reads 45%. What does it tell you?",
               "The desiccant is <b>saturated</b> or the box leaks; the spools are taking up water. Dry or replace the "
               "desiccant, and dry the spools.")
