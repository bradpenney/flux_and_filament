"""Flashcards for enclosed_printers.md (Enclosed Printers).

Concept cards from Bambu Lab's wiki (P2S Introduction, P2S FAQ, Filament Guide, P2S Air Filter Replacement,
P2S External Exhaust Fan Kit): softening temperatures, the door rule, the P2S's two airflow modes, the carbon
filter, and why it doesn't replace ventilation.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="enclosed_printers",
    title="Enclosed Printers",
    topic="Materials and Fixes",
    summary="What an enclosure does to PLA and PETG, when to open the door, how the P2S moves its air, and its carbon filter.",
    status="published",
)


def cards():
    yield Card("soften", "Bambu's softening temperatures for PLA and PETG?",
               "PLA (and PVA, TPU): <b>below 60 °C</b>. PETG: <b>60–80 °C</b>.")
    yield Card("jam", "What happens when filament softens in a hot chamber?",
               "The extruder gears <b>flatten it instead of pushing it</b>, and it jams.")
    yield Card("door", "Bambu's door rule for PLA and PETG in an enclosed printer?",
               "Open the door or lift the top glass when the bed is above <b>45 °C for PLA</b>, <b>60 °C for PETG</b>; "
               "more so in a warm room.")
    yield Card("petg", "Why does Bambu recommend an enclosure even for PETG?",
               "So a <b>cold room doesn't weaken the bond between layers</b>.")
    yield Card("plate", "PLA bed temperature on Bambu's textured PEI plate?",
               "<b>45–65 °C</b>, at or over the door-rule line. Only the cool plate runs 35–45 °C.")
    yield Card("cool-mode", "P2S cooling mode?",
               "For PLA and PETG: the intake <b>draws outside air in</b>; warm air leaves through the back vents.")
    yield Card("heat-mode", "P2S heating mode?",
               "For high-temperature plastics: intake <b>closed</b>, air <b>recirculated through the filter</b>. No "
               "chamber heater: the bed and hotend warm it.")
    yield Card("30c", "Below what room temperature does Bambu say the P2S prints PLA and PETG with the cover shut?",
               "<b>30 °C</b>. Recommended room: 10–30 °C, under 85% humidity.")
    yield Card("filter", "What is the P2S's filter, and what does it catch?",
               "<b>Activated carbon</b>: VOCs and particles from printing.")
    yield Card("filter-life", "When does Bambu say to replace the P2S's filter?",
               "After about <b>1,440 hours</b> of printing, or sooner if badly dirty.")
    yield Card("not-vent", "Does a carbon filter make ABS fine in a small occupied room?",
               "<b>No.</b> It cleans the chamber's air; the room still needs ventilation or exhaust, and the printer "
               "should be away from where people spend time.")
    yield Card("exhaust", "What does Bambu's P2S exhaust kit add?",
               "Venting through a <b>100 mm duct</b>, and <b>Purify Air After Printing</b> to clear the chamber after ABS "
               "or nylon.")
