"""Flashcards for orientation_and_supports.md (Orientation and Supports).

Concept cards: the four things orientation decides, strength being the user's call, Lay on Face, what auto
orientation weighs and misses, support anatomy, the top Z distance trade, support filament, tree vs normal,
bridges and max bridge length, support painting, removal timing. Problem cards are generated: will a surface
get support, and what happens to a span longer than the max bridge length.
"""

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="orientation_and_supports",
    title="Orientation and Supports",
    topic="Printing Basics",
    summary=(
        "Choosing which way up a part prints: strength, supports, plate contact and clean faces, what Bambu "
        "Studio's auto orientation weighs, and the support settings that remain."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "four-outcomes",
        "What four things does a part's orientation on the plate decide?",
        "<b>Strength</b> (load along or across layers), <b>supports</b>, <b>plate contact</b>, and "
        "<b>appearance</b> (which faces touch supports or the plate).",
    )
    yield Card(
        "strength-yours",
        "Why is strength the one orientation outcome a slicer can't judge?",
        "A model doesn't say <b>where its load will be</b>. Lay the part so the load runs <b>along</b> the "
        "layers; only the person printing knows which way that is.",
    )
    yield Card(
        "auto-orient",
        "What does Bambu Studio's auto orientation weigh?",
        "<b>Overhang area</b> (small), <b>bottom area</b> (large), the <b>convex hull</b> of the bottom points "
        "(large, for stability) and <b>appearance</b> area. Not strength, and it can misjudge bridges.",
    )
    yield Card(
        "lay-on-face",
        "What does Bambu Studio's Lay on Face do?",
        "Shows <b>candidate faces</b> on the model; click one and it's placed <b>down on the plate</b>. Auto "
        "orientation is its automatic version.",
    )
    yield Card(
        "anatomy",
        "What are a support's parts?",
        "A sparse <b>base</b>, a few dense <b>interface</b> layers facing the part, and a gap between them and "
        "the part, the <b>top Z distance</b>.",
    )
    yield Card(
        "top-z",
        "What does the top Z distance trade off, and what does Bambu suggest with the same filament?",
        "<b>Bigger</b>: easier removal, rougher supported face. <b>Smaller</b>: better face, harder removal. "
        "About <b>0.2 mm</b> with the part's own filament; 0 only with a dedicated <b>support filament</b>.",
    )
    yield Card(
        "tree-normal",
        "How do normal and tree supports differ?",
        "<b>Normal</b> projects the overhang straight down to the plate as a block. <b>Tree</b> grows branches "
        "up from the plate that spread out to the overhang, steered away from the part.",
    )
    yield Card(
        "bridges",
        "Why doesn't a bridge need support, and what is Max bridge length?",
        "Both <b>ends of each line are supported</b>. With tree supports, a bridge longer than <b>Max bridge "
        "length</b> is split into segments and supported only at the contact points.",
    )
    yield Card(
        "painting",
        "What do support enforcers and blockers do?",
        "Painted (or placed as a shape) on the model, <b>enforcers</b> add support where the automatic supports "
        "missed it and <b>blockers</b> keep it off. Painting vertical faces can steady tall, thin parts.",
    )
    yield Card(
        "removal",
        "When are supports easiest to remove, and how should you remove them?",
        "Within <b>a couple of hours</b> of printing, before damp air softens and bonds some materials. Pull "
        "them <b>away from your hands</b> with pliers; PLA breaks into sharp edges.",
    )


def make_support(rng):
    vert = rng.choice((20, 35, 50, 55, 65, 70, 75))
    slope = 90 - vert
    gets = slope < 30
    return (
        f"With supports on and Bambu Studio's 30° threshold, does a surface leaning {vert}° from vertical get "
        f"support?",
        f"Its slope from horizontal is 90° − {vert}° = {slope}°, "
        + ("below 30°, so it <b>gets support</b>." if gets else "not below 30°, so <b>no support</b>."),
    )


def make_bridge(rng):
    span = rng.choice((8, 12, 20, 40, 60))
    maxlen = rng.choice((10, 15, 25))
    long = span > maxlen
    return (
        f"With tree supports and a max bridge length of {maxlen} mm, what happens to a {span} mm span held at "
        f"both ends?",
        (f"It's longer than {maxlen} mm, so it's split into equal segments and <b>supported only at the contact "
         f"points</b>." if long else f"It's within {maxlen} mm, so it's <b>bridged with no support</b>."),
    )


# 10 concept cards + 2 problems = 12 cards.
PROBLEMS = (
    ("gets-support", 1, make_support),
    ("max-bridge", 1, make_bridge),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
