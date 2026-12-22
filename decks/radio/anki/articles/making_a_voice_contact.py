"""Flashcards for docs/making_a_voice_contact.md.

Concept cards follow the article's two ideas (be understood; share the frequency)
and signal reports. The problem card reads an RST report against the scale the
article gives (from the ARRL operating aid it cites).

Learning cards in the site's words, never ISED bank questions.
"""

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="making_a_voice_contact",
    title="Making a Voice Contact",
    topic="On the Air",
    summary="ITU phonetics, calling and answering CQ, which sideband to use, sharing a frequency, and RST signal reports.",
    status="published",
)


def concept_cards():
    yield Card(
        "phonetics",
        "Why use the ITU phonetic alphabet, and how does it spell A and J?",
        "Letters like B, D, E and P sound alike on a weak signal; phonetics make call signs unmistakable. "
        "ITU spellings: <b>Alfa</b>, <b>Juliett</b>.",
    )
    yield Card(
        "cq",
        "What is the order of a voice CQ, and of an answer to one?",
        "CQ: <b>\"CQ\" three times, \"this is,\" your call sign three times</b>. Answer: <b>their call once, "
        "\"this is,\" yours</b>.",
    )
    yield Card(
        "sideband",
        "Which sideband is used for voice on 80 m and 40 m, and on 20 m and up?",
        "By convention, <b>LSB below 10 MHz</b> and <b>USB above</b>.",
    )
    yield Card(
        "spacing",
        "How far apart should SSB and CW signals be?",
        "About <b>3 kHz</b> for SSB, <b>150–500 Hz</b> for CW.",
    )
    yield Card(
        "tune-up",
        "Where do you adjust a tuner before joining a net?",
        "<b>3 to 5 kHz away</b> from the net frequency, or into a <b>dummy load</b>, and at minimum power.",
    )
    yield Card(
        "rst",
        "What do the three digits of an RST report mean?",
        "<b>Readability</b> 1–5, <b>strength</b> 1–9, <b>tone</b> 1–9 (CW only). \"5 9 plus 20 dB\" means 20 dB over S9.",
    )


R = {1: "unreadable", 2: "barely readable", 3: "readable with considerable difficulty",
     4: "readable with practically no difficulty", 5: "perfectly readable"}
S = {1: "barely perceptible", 3: "weak", 5: "fairly good", 7: "moderately strong", 9: "extremely strong"}


def make_report(rng):
    r, s = rng.choice(((5, 7), (3, 3), (5, 9), (4, 5), (1, 1)))
    assert r in R and s in S
    return (
        f"You're given a voice report of \"{r} {s}\". What does it mean?",
        f"Readability {r}: <b>{R[r]}</b>. Strength {s}: <b>{S[s]}</b>.",
    )


# 6 concept cards + 1 problem = 7 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("report", 1, make_report),)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
