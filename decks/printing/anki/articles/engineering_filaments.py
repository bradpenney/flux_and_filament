"""Flashcards for engineering_filaments.md (Engineering Filaments).

Concept cards only, from Bambu's ABS, ASA and PC datasheets, its wiki (filament guide, warping, engineering
materials) and UL Chemical Insights' emissions guidance.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="engineering_filaments",
    title="Engineering Filaments",
    topic="Materials and Fixes",
    summary="ABS, ASA, PC and nylon composites: the heat they take, why they warp on an open printer, and what they ask.",
    status="published",
)


def cards():
    yield Card("family", "Which plastics are Bambu's engineering materials, and what printer do they need?",
               "<b>ABS, ASA, PC and nylon</b> (alone or fibre-filled). An <b>enclosed</b> printer; Bambu doesn't "
               "recommend them on open-frame printers like the A1 mini.")
    yield Card("heat", "Heat deflection (1.8 MPa) to Vicat for ABS, ASA and PC?",
               "ABS <b>84–94 °C</b>, ASA <b>92–106 °C</b>, PC <b>117–119 °C</b>. PETG HF: 62–70 °C; PLA: 54–57 °C.")
    yield Card("asa", "What sets ASA apart from ABS?",
               "<b>UV and weather resistance</b> (and a little more heat): the choice for parts that live outdoors.")
    yield Card("pc", "Where does PC sit among ABS, ASA and PC?",
               "Highest for heat, impact and tensile strength in Bambu's ratings; softens at <b>117–119 °C</b>.")
    yield Card("nylon", "What do nylon composites such as PA6-CF offer?",
               "Heat and stiffness beyond the rest (PA6-CF HDT 186 °C, lighter load) and the best layer bonding of the "
               "fibre-filled filaments Bambu compares. They need drying and a hardened nozzle.")
    yield Card("warp", "Why do ABS, ASA and PC warp on an open printer?",
               "They <b>shrink as they cool</b>; in room air each new layer cools fast and pulls on the ones below, and "
               "the stress <b>lifts the corners</b> or splits layers.")
    yield Card("chamber", "What chamber temperature do the ABS, ASA and PC datasheets give?",
               "<b>45–60 °C</b>. The enclosure slows the cooling so the part shrinks evenly.")
    yield Card("cold", "Below what room temperature does Bambu say even PLA and PETG start to warp?",
               "<b>20 °C.</b> Use a warmer bed (+10 °C) and keep drafts away.")
    yield Card("fumes", "How do ABS, nylon and PLA rank for emissions (UL Chemical Insights)?",
               "<b>ABS highest, then nylon, then PLA.</b> Ventilate, keep the printer away from where people spend "
               "time, and don't hover over it.")
    yield Card("nozzle", "Which filaments need a hardened steel nozzle?",
               "<b>Fibre-filled</b> ones such as ABS-GF and PA6-CF: the fibres are abrasive. Plain ABS, ASA and PC don't.")
    yield Card("settings", "Nozzle and bed temperatures for ABS/ASA and for PC (Bambu datasheets)?",
               "ABS and ASA: nozzle <b>240–270 °C</b>, bed 80–100 °C. PC: nozzle <b>260–280 °C</b>, bed 90–110 °C. Glue on the plate.")
    yield Card("choose", "A part must live outdoors in sun and weather. Which plastic?",
               "<b>ASA</b>: UV and weather resistant, and it softens at 92–106 °C.")
