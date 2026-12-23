"""Flashcards for filament_materials.md (Filament Materials).

Concept cards follow the article's three questions (heat, stiffness, moisture) for
PLA, PETG and TPU on Bambu's datasheets, then the two-question way to choose. Problem
cards are generated: the speed a volumetric limit allows, the water a spool can hold,
and choosing a plastic for a part.
"""

import math

from exploring_toolkit.anki import Article, Card, close, sig, variants

ARTICLE = Article(
    slug="filament_materials",
    title="Filament Materials",
    topic="Printing Basics",
    summary=(
        "PLA, PETG and TPU through three datasheet questions: heat in the printer and in use, stiffness and "
        "toughness, and moisture, then a two-question way to choose."
    ),
    status="published",
)

LINE_AREA = (0.42 - 0.2) * 0.2 + math.pi * 0.1**2   # mm², about 0.0754: the 0.42 × 0.2 mm line


def concept_cards():
    yield Card(
        "names",
        "What are PLA, PETG and TPU?",
        "<b>PLA</b> (polylactic acid), the default desktop plastic. <b>PETG</b>, the PET of drink bottles with "
        "<b>glycol</b> added. <b>TPU</b> (thermoplastic polyurethane), rubbery: it flexes and springs back.",
    )
    yield Card(
        "three-questions",
        "What three datasheet questions decide what a plastic is good for?",
        "<b>Heat</b> (to print, and what the part survives), <b>stiffness</b> (how far it bends, and whether it "
        "springs back or breaks), and <b>moisture</b> (how much water the spool pulls from the air).",
    )
    yield Card(
        "print-temps",
        "What nozzle and plate temperatures does Bambu Studio's A1 mini profile use for PLA, PETG and TPU?",
        "Nozzle: <b>PLA 220 °C</b>, <b>PETG 240 °C</b>, <b>TPU 230 °C</b>. Textured plate: 65 °C for PLA, 70 °C for "
        "PETG, only 30 °C for TPU. Starting points, not fixed values.",
    )
    yield Card(
        "softening-terms",
        "What do glass transition, heat deflection and Vicat temperatures measure?",
        "<b>Glass transition</b>: where a rigid plastic turns rubbery. <b>Heat deflection</b> (HDT): where a loaded "
        "test bar sags a set amount. <b>Vicat</b>: where a blunt needle sinks in a set depth.",
    )
    yield Card(
        "pla-heat",
        "Why can a PLA phone mount sag on a car dashboard?",
        "PLA softens in the <b>mid-50s °C</b> (HDT 54, Vicat 57); a sunlit dashboard averaged <b>69 °C</b> in a 2018 "
        "Arizona study. PETG (62 to 70 °C) is right on the edge; real heat wants ASA or polycarbonate.",
    )
    yield Card(
        "modulus",
        "What is Young's modulus, and how do PLA, PETG and TPU compare?",
        "Stiffness: the stress to stretch a material by a given fraction, in MPa. <b>PLA 2,580</b>, <b>PETG 1,810</b>, "
        "<b>TPU 9.8</b>. The same strip bends 1.4 times as far in PETG; TPU just folds over.",
    )
    yield Card(
        "toughness",
        "Is PETG tougher than PLA, on Bambu's impact numbers?",
        "<b>Not clearly.</b> Unnotched, PETG HF absorbs 31.5 kJ/m² to PLA's 26.6; notched, PLA 7.9 to PETG's 6.2. "
        "Stiffness isn't toughness. TPU absorbs 123 kJ/m² and stretches over 650% before breaking.",
    )
    yield Card(
        "shore",
        "What does the 95A in TPU 95A mean?",
        "Its <b>hardness on the Shore A scale</b> used for rubbers, which runs to 100.",
    )
    yield Card(
        "volumetric",
        "What is maximum volumetric speed, and why does TPU print slowly?",
        "The <b>volume of plastic the hotend can melt each second</b>: 21 mm³/s for PLA, 18 for PETG, <b>12 for "
        "TPU</b>. On a 0.42 × 0.2 mm line that caps PLA near 280 mm/s and TPU near 160 mm/s.",
    )
    yield Card(
        "hygroscopic",
        "What does a damp spool do to a print, and why?",
        "All three plastics are <b>hygroscopic</b>. The water flashes to <b>steam</b> in the hotend, giving rough, "
        "bubbly lines and fine strings. Saturated, a 1 kg spool holds 4.3 g (PLA), 4.0 g (PETG), 10.8 g (TPU).",
    )
    yield Card(
        "drying",
        "How do you dry and store filament, per Bambu's datasheets?",
        "Forced-air oven, <b>8 hours</b>: 50 °C for PLA, 65 °C for PETG, 70 °C for TPU (never a microwave or kitchen "
        "oven). Store <b>below 20% humidity</b>, sealed with desiccant. Never dry hotter than the plastic can take.",
    )
    yield Card(
        "choose",
        "What two questions choose between PLA, PETG and TPU?",
        "<b>Does it flex?</b> TPU. <b>Will it sit above about 50 °C?</b> PETG. Otherwise <b>PLA</b>: the stiffest, "
        "easiest to print, and the one UL Research Institutes recommends where possible.",
    )


# ------------------------------------------------------------------ problem makers

VOLUMETRIC = {"PLA": 21, "PETG": 18, "TPU": 12}
WATER = {"PLA": 0.0043, "PETG": 0.0040, "TPU": 0.0108}


def make_speed(rng):
    plastic = rng.choice(tuple(VOLUMETRIC))
    vol = VOLUMETRIC[plastic]
    speed = vol / LINE_AREA
    assert close(speed * LINE_AREA, vol)
    return (
        f"Bambu Studio caps {plastic} at {vol} mm³/s. How fast can the nozzle draw a 0.42 × 0.2 mm line "
        f"(0.0754 mm²) before it hits the cap?",
        f"Volume per second ÷ volume per millimetre: {vol} ÷ 0.0754 ≈ <b>{sig(speed, 2)} mm/s</b>. The slicer slows "
        f"any move that would need more.",
    )


def make_water(rng):
    plastic = rng.choice(tuple(WATER))
    grams = rng.choice((150, 250, 400, 600, 1000))
    water = grams * WATER[plastic]
    dry = {"PLA": 50, "PETG": 65, "TPU": 70}[plastic]
    assert close(water / grams, WATER[plastic])
    return (
        f"A {plastic} spool with {grams:,} g left has sat in ordinary room air for weeks. About how much water might "
        f"it hold, and what should happen before the next print?",
        f"Saturated {plastic} holds {sig(WATER[plastic] * 100)}% of its mass, so {grams:,} × {sig(WATER[plastic])} ≈ "
        f"<b>{sig(water, 2)} g</b>. Dry it ({dry} °C for 8 hours, forced air), then store it sealed below 20% "
        f"humidity.",
    )


PARTS = (
    ("a phone stand for a desk", "PLA", "it doesn't flex and stays at room temperature"),
    ("a door-stop bumper", "TPU", "it has to absorb knocks and spring back"),
    ("a cable clip for a car dashboard", "PETG", "it will sit well above 50 °C (and even PETG is near its limit)"),
    ("a watch strap", "TPU", "it has to flex"),
    ("a fan bracket near a supply that runs at 40 °C", "PLA", "40 °C is below the 50 °C line, and PLA is stiffest"),
    ("a mount inside an enclosure that runs at 55 °C", "PETG", "it will sit above 50 °C"),
)


def make_choose(rng):
    part, plastic, why = rng.choice(PARTS)
    return (
        f"PLA, PETG or TPU: which plastic would you print {part} in?",
        f"<b>{plastic}</b>: {why}. Flex? TPU. Above about 50 °C? PETG. Otherwise PLA.",
    )


# 12 concept cards + 3 problems = 15 cards.
PROBLEMS = (
    ("volumetric-speed", 1, make_speed),
    ("spool-water", 1, make_water),
    ("choose-plastic", 1, make_choose),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
