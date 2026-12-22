"""Flashcards for docs/logs_maps_and_time.md.

Concept cards follow the article's two ideas (logs and confirmations; where and
when). Problem cards are its two calculations: the long-path bearing (short path
+ 180°, wrapped at 360°, checked by the two summing to 180° apart) and UTC to local
time for a whole-hour offset (checked by converting back).

Learning cards in the site's words, never ISED bank questions.
"""

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="logs_maps_and_time",
    title="Logs, Maps, and Time",
    topic="On the Air",
    summary="Logbooks and QSL confirmations, bearings and the azimuthal map, grid locators, UTC, and time and frequency stations.",
    status="published",
)


def concept_cards():
    yield Card(
        "log",
        "What goes in a station log, and is keeping one required?",
        "Date and <b>UTC</b> time, call sign, band, mode and reports. It's <b>good practice, not a regulatory "
        "requirement</b>.",
    )
    yield Card(
        "qsl",
        "What is a QSL, and what is it used for?",
        "<b>Written proof of a contact</b>, on a card or through a web-based logging system: the basis of awards.",
    )
    yield Card(
        "azimuthal",
        "What is an azimuthal map centred on your location good for?",
        "It shows the <b>bearing to any location</b>: point a beam along the straight line from the centre.",
    )
    yield Card(
        "grid",
        "What is a grid locator?",
        "Your location as a <b>4- or 6-character code</b>: field, square and subsquare. Halifax is FN84fp.",
    )
    yield Card(
        "utc",
        "Why do amateurs log in UTC?",
        "One <b>worldwide time</b>, referenced to Greenwich, with no time zones or daylight saving to convert "
        "between stations.",
    )
    yield Card(
        "time-stations",
        "What do CHU, WWV and WWVH provide?",
        "<b>Accurate time and frequency signals</b>. CHU is Canada's, from Ottawa.",
    )


def make_long_path(rng):
    short = rng.choice((32, 75, 140, 259, 305, 350))
    long_ = (short + 180) % 360
    assert (long_ - short) % 360 == 180
    return (
        f"Your short-path heading to a station is {short}°. Where do you point for the long path?",
        f"180° away: {short} {'+' if short < 180 else '−'} 180 = <b>{long_}°</b>.",
    )


def make_local(rng):
    offset = rng.choice((-3, -4, -5, -6, -7, -8))
    utc = rng.choice((0, 2, 14, 17, 19, 23))
    local = (utc + offset) % 24
    assert (local - offset) % 24 == utc
    day = " the previous day" if utc + offset < 0 else ""
    return (
        f"A net is at {utc:02d}:00 UTC. What's that locally at UTC − {-offset}?",
        f"{utc:02d}:00 − {-offset} h = <b>{local:02d}:00</b>{day}.",
    )


# 6 concept cards + 2 problems = 8 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("long-path", 1, make_long_path), ("utc-local", 1, make_local))


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
