"""Flashcards for how_resin_printing_works.md (How Resin Printing Works).

Concept cards follow the article's three questions (how light makes a solid, why the
part grows upside down, what happens after the print) on the Kudo3D Bean and Bean HR,
then the peel, post-processing, and resin safety. Problem cards are generated: layers
and print time, a feature's width in pixels, and the first layer's exposure.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, sig, variants

ARTICLE = Article(
    slug="how_resin_printing_works",
    title="How Resin Printing Works",
    topic="Resin Printing",
    summary=(
        "How a screen and 405 nm light cure a whole layer at once, why the part grows upside down and the peel "
        "rules, washing and curing, and handling resin safely, on the Kudo3D Bean."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "photopolymer",
        "What is a photopolymer resin, and what is curing?",
        "A <b>liquid plastic</b> mixed with a chemical that starts it <b>hardening when light</b> of a particular "
        "colour reaches it. <b>Curing</b> is that hardening. Kudo3D's resin reacts to 365 to 420 nm; the Bean's LED "
        "is 405 nm.",
    )
    yield Card(
        "lcd",
        "How does a resin printer's LCD shape each layer?",
        "Between the LED and the resin, each pixel <b>blocks or passes the light</b>, so the screen shows the layer as "
        "a picture: clear where the part is. The whole layer cures <b>at once</b>.",
    )
    yield Card(
        "detail",
        "Why does resin printing reach finer detail than filament?",
        "Its smallest step is <b>one pixel</b>: 47 µm on the original Bean, <b>31 µm</b> on the Bean HR. A filament "
        "printer can't make a feature narrower than its line, about 0.42 mm.",
    )
    yield Card(
        "time",
        "What decides how long a resin print takes?",
        "<b>Height, not detail</b>: each layer is lit all at once. The Bean HR prints about 10 mm an hour at 30 µm "
        "layers, about 10.8 s a layer, of which only 3 to 5 s is light.",
    )
    yield Card(
        "upside-down",
        "Why does a resin part grow upside down?",
        "The light comes <b>from below</b>, so each layer cures against the <b>vat's clear film</b>, stuck to the part "
        "above. The build platform lifts, the layer peels off, resin flows under, and it comes back down.",
    )
    yield Card(
        "separation",
        "What is the separation force, and what keeps it small?",
        "Stickiness to the film plus the <b>vacuum force</b> of the resin between them. Keep it small: <b>lift "
        "slowly</b>, keep each layer's area small, hollow and vent big parts, and give the part supports.",
    )
    yield Card(
        "hollow",
        "What does Kudo3D's guide require of a hollowed part, and why?",
        "Walls <b>at least 1.5 mm</b> and vent holes <b>at least 2 mm</b> across, near the platform. Unvented, the "
        "hollow traps resin and acts as a suction cup, a force the manual calls \"catastrophic\".",
    )
    yield Card(
        "base-supports",
        "How does the Bean's manual set up a part's supports and base?",
        "The part raised <b>5 to 10 mm</b> on supports over a thin base, <b>0.25 to 0.3 mm</b>: a thick base shrinks "
        "as it cures and can pull the part off the platform.",
    )
    yield Card(
        "first-exposure",
        "Why does the first layer get a much longer exposure?",
        "It has to grip the <b>platform harder than the film</b>, so the guide gives it at least <b>10 times</b> the "
        "baseline exposure. An underexposed first layer is a common cause of a part falling off.",
    )
    yield Card(
        "post",
        "What are the steps after a resin print comes off the printer?",
        "<b>Drip</b> resin back into the vat, <b>wash</b> in IPA (2 min used, 2 min cleaner), <b>dry</b>, "
        "<b>remove</b> with the scraper, <b>cure</b> about 30 minutes under UV, then <b>trim</b> the supports.",
    )
    yield Card(
        "sensitizer",
        "Why is liquid resin a skin hazard, and what protects you?",
        "Resins and their wash solvents contain <b>sensitizers</b>: an allergy can build with repeated contact. Wear "
        "<b>nitrile or neoprene</b> gloves for liquid resin, uncured parts, the vat, the platform and the IPA.",
    )
    yield Card(
        "fumes-ipa",
        "What are the fume and alcohol hazards of resin printing?",
        "Uncured resin gives off <b>VOCs even when the printer is off</b>, and dust masks don't stop them: air the "
        "room, away from where anyone sleeps. IPA is <b>highly flammable</b> and irritates eyes.",
    )
    yield Card(
        "shelf-life",
        "How long does unused resin keep?",
        "Kudo3D says <b>around 6 months</b>, longer if cool and <b>totally dark</b>. Thick or lumpy resin is worth "
        "replacing; dispose of it as household hazardous waste.",
    )
    yield Card(
        "wear-parts",
        "Which parts of a Bean wear out?",
        "The <b>vat film</b>, with every peel, and the <b>LCD</b>, a consumable worn by UV: replace it once dark "
        "spots appear. Keep at least 125 ml of resin in the vat to keep the screen cool.",
    )
    yield Card(
        "full-cure",
        "Does the 30-minute UV post-cure fully cure a resin part?",
        "No: Kudo3D says it mainly <b>dries the surface</b>. Full curing depends on resin and wall thickness, takes "
        "longer for solid parts, and <b>can continue for weeks</b>.",
    )
    yield Card(
        "vat-care",
        "Kudo3D's routine for resin left in the vat?",
        "<b>Strain</b> it (cured bits damage the film and LCD); empty the vat if idle <b>over 2 days</b>, cleaning it "
        "gently with dish detergent; reuse with <b>at least half fresh</b> resin.",
    )


# ------------------------------------------------------------------ problem makers


def make_layers(rng):
    height = rng.choice((15, 20, 30, 45, 60))
    layers = F(height) / F(3, 100)
    hours = F(height, 10)
    whole = layers.denominator == 1
    return (
        f"A part is {height} mm tall. How many 30 µm layers is that, and roughly how long will the Bean HR take at "
        f"about 10 mm of height an hour?",
        f"{height} ÷ 0.030 {'=' if whole else '≈'} <b>{f'{int(layers):,}' if whole else sig(layers)} layers</b>, taking about <b>{sig(hours)} "
        f"hours</b>, whatever the shape: each layer is lit all at once, so height decides the time.",
    )


def make_pixels(rng):
    feature = rng.choice((F(1, 10), F(15, 100), F(2, 10), F(3, 10)))
    a, b = feature / F(47, 1000), feature / F(31, 1000)
    fdm = "couldn't draw it as a line at all" if feature < F(42, 100) else "could just print it"
    return (
        f"A model has a raised line {sig(feature)} mm wide. About how many pixels wide is it on the original Bean "
        f"(47 µm) and the Bean HR (31 µm), and could a filament printer's 0.42 mm line print it?",
        f"Original: {sig(feature)} ÷ 0.047 ≈ <b>{sig(a, 2)} pixels</b>; HR: {sig(feature)} ÷ 0.031 ≈ "
        f"<b>{sig(b, 2)} pixels</b>. A 0.42 mm filament line is wider than the feature, so it {fdm}.",
    )


def make_exposure(rng):
    base = rng.choice((F(3), F(4), F(5), F(35, 10)))
    return (
        f"A resin's normal layer exposure is {sig(base)} seconds. What does Kudo3D's guide say the first layer needs, "
        f"and why?",
        f"\"At least 10 times the baseline\": <b>{sig(base * 10)} seconds or more</b>, so the first layer sticks to "
        f"the platform harder than to the film and lifts with it.",
    )


# 14 concept cards + 3 problems = 17 cards.
PROBLEMS = (
    ("resin-layers-time", 1, make_layers),
    ("feature-pixels", 1, make_pixels),
    ("first-exposure", 1, make_exposure),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
