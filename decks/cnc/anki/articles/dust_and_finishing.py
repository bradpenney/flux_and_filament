"""Flashcards for dust_and_finishing.md (Dust, Noise and Finishing).

Concept cards from CCOHS (Wood Dust; Combustible Dust; Noise, Occupational Exposure Limits in Canada) and
Wikipedia (Wood finishing; Linseed oil): wood dust's health effects and controls, the dust pentagon, the 3 dBA
exchange rate, the sanding schedule, grain raising and oily rags.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="dust_and_finishing",
    title="Dust, Noise and Finishing",
    topic="A First Project",
    summary="Why fine wood dust is a health and fire hazard, capturing and cleaning it, the noise limit, and sanding and finishing.",
    status="published",
)


def cards():
    yield Card("carcinogen", "How does IARC classify wood dust, and what cancer is it linked to?",
               "<b>Group 1</b>, carcinogenic to humans: cancer of the <b>nasal cavity</b>, sinuses and upper throat.")
    yield Card("fine", "Which operations make the fine wood dust associated with higher exposure?",
               "<b>Shaping, routing and sanding</b>. Hardwoods and dry wood make more dust.")
    yield Card("cedar", "What's special about western red cedar dust?",
               "It's a <b>sensitizer</b> (asthma, dermatitis), with <b>half</b> the exposure limit of other woods.")
    yield Card("source", "CCOHS's first control for wood dust?",
               "<b>Local exhaust ventilation with HEPA filters</b>: capture it where it's made.")
    yield Card("clean", "How should you clean up wood dust, and what must you never use?",
               "A <b>HEPA vacuum</b> or a <b>damp cloth</b>. Never <b>compressed air</b>.")
    yield Card("pentagon", "What does a dust explosion need beyond the fire triangle?",
               "<b>Dispersion</b> (dust in the air) and <b>confinement</b>, on top of fuel, oxygen and ignition.")
    yield Card("secondary", "Why is a secondary dust explosion often worse?",
               "The first blast <b>shakes settled dust into the air</b>, which then ignites.")
    yield Card("noise-ns", "Nova Scotia's noise limit?",
               "<b>85 dBA</b> for 8 hours, with a <b>3 dBA</b> exchange rate.")
    yield Card("exchange", "With a 3 dBA exchange rate, what happens to the allowed time for every 3 dB louder?",
               "It <b>halves</b>: 88 dBA 4 h, 91 dBA 2 h, 94 dBA 1 h, 100 dBA 15 min.")
    yield Card("schedule", "A typical sanding schedule?",
               "Along the grain, <b>80 → 100 → 120 → 150 → 180</b>, sometimes 220. Each grit removes the last one's "
               "scratches.")
    yield Card("grain", "What is grain raising, and how is it prevented?",
               "Water-based finish <b>swells sanding ridges</b> into fuzz. <b>Wet, dry, then sand lightly</b> before "
               "finishing.")
    yield Card("rags", "Why can oily finishing rags catch fire on their own?",
               "The oil hardens by <b>oxidizing, which gives off heat</b>; a crumpled rag traps it until it ignites.")
