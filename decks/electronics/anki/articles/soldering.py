"""Flashcards for soldering.md (Soldering).

Cards from the article's own body and Quick Recap.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="soldering",
    title="Soldering",
    topic="Practical Tools",
    summary="Wetting and flux, reading a joint, choosing solder and temperature, making and undoing a through-hole joint, and safety.",
    status="published",
)


def cards():
    yield Card('wetting', 'What does molten solder need to bond (wet)?',
               '<b>Clean metal above its melting point</b>.')
    yield Card('heat-parts', 'Where do you feed solder when making a joint?',
               'To the <b>joint</b>, not the tip: the iron heats pad and lead, and <b>they</b> melt the solder.')
    yield Card('flux', 'What does flux do?',
               '<b>Strips oxide</b> so solder can wet. Rosin-core wire brings it along.')
    yield Card('good-joint', 'A good joint versus a cold joint?',
               'Good: <b>concave and wetted</b>. Cold: a <b>dull ball</b>.')
    yield Card('sn63', "Sn63/Pb37's melting point, and what's special about it?",
               "<b>183 °C</b>, all at once: it's <b>eutectic</b>, with no pasty range.")
    yield Card('sac', "Lead-free SAC solder's melting point?",
               '<b>217 °C</b>. Its joints cool dull.')
    yield Card('temperature', 'Why use the lowest iron temperature that works?',
               'Fume can <b>triple from 250 to 400 °C</b>, and heat lifts pads. A <b>bigger tip</b> beats a hotter one.')
    yield Card('undo', 'How do you remove solder from a joint?',
               '<b>Braid</b> (wick) or a <b>solder sucker</b>.')
    yield Card('safety', 'Soldering safety habits?',
               'Iron in its stand, <b>extraction at source</b>, hands washed, glasses on.')
