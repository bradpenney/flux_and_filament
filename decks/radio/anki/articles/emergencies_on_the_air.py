"""Flashcards for docs/emergencies_on_the_air.md.

Concept cards only: priorities, the distress signals, making and hearing a distress
call, being ready, and the RIC-22 prowords (ISED guidance, no status in law). The article teaches no calculation.

Learning cards in the site's words, never ISED bank questions.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="emergencies_on_the_air",
    title="Emergencies on the Air",
    topic="On the Air",
    summary="Distress and urgent traffic, MAYDAY and SOS, making and hearing a distress call, and operating without grid power.",
    status="published",
)


def cards():
    yield Card(
        "priorities",
        "In what order is traffic handled, and what's the difference between distress and urgent?",
        "<b>Distress, then urgent, then routine.</b> Distress: an immediate risk to life. Urgent: help needed "
        "without an immediate risk to life, like being stranded with a broken vehicle.",
    )
    yield Card(
        "signals",
        "What are the distress signals on voice and on CW, and when may you use them?",
        "<b>MAYDAY</b>, three times, on voice; <b>SOS</b> in Morse. Only in a <b>life-threatening</b> situation; a "
        "false distress signal is an offence.",
    )
    yield Card(
        "making",
        "What should a distress call say?",
        "<b>Who and where you are, what has happened, and what help you need.</b>",
    )
    yield Card(
        "repeater",
        "How do you get help on a repeater that's in use?",
        "<b>Break in between transmissions</b> with your call sign and your situation. Everyone should make way.",
    )
    yield Card(
        "hearing",
        "A station in distress breaks into your contact. What do you do?",
        "Stop, <b>acknowledge</b> it, and find out its <b>location</b> and what <b>help</b> it needs. If you can't help, "
        "<b>contact the authorities and keep watch</b>.",
    )
    yield Card(
        "ready",
        "What keeps a station on the air when the grid is down?",
        "<b>Power without the grid</b> and plenty of <b>charged batteries</b>, a simple antenna such as a dipole or "
        "vertical, and practice. In Canada, Radio Amateurs of Canada organizes it through its <b>Auxiliary "
        "Communications Service (ACS)</b>.",
    )
    yield Card(
        "prowords",
        "What do PAN PAN, SECURITE, SEELONCE MAYDAY and SEELONCE FEENEE mean?",
        "From ISED's RIC-22 (guidance, not law): <b>PAN PAN</b> urgency, no immediate assistance needed; "
        "<b>SECURITE</b> a safety message, mainly at sea; <b>SEELONCE MAYDAY</b> silence for distress traffic; "
        "<b>SEELONCE FEENEE</b> the distress is over.",
    )
