"""Flashcards for docs/repeaters_and_simplex.md.

Concept cards follow the article's two ideas (how a repeater works; sharing it) and
moving to simplex. The problem card is the input for a 2 m output under the RAC band
plan the article cites (October 2020, convention, not law): outputs 146.610–146.970
take inputs 600 kHz below, outputs 147.000–147.390 inputs 600 kHz above. Exact kHz,
checked against the 600 kHz spacing.

Learning cards in the site's words, never ISED bank questions.
"""

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="repeaters_and_simplex",
    title="Repeaters and Simplex",
    topic="On the Air",
    summary="How repeaters work, the 600 kHz offset on 2 m, CTCSS tones and time-out timers, repeater etiquette, and moving to simplex.",
    status="published",
)


def concept_cards():
    yield Card(
        "what",
        "What does a repeater do, and what is it for?",
        "It <b>receives on its input</b> and retransmits on its <b>output</b> at the same time, from a high site, to "
        "extend the range of portable and mobile stations.",
    )
    yield Card(
        "offset",
        "What is the standard offset on the 2 m band?",
        "<b>600 kHz</b> between a repeater's input and output.",
    )
    yield Card(
        "band-plan",
        "Are band plans and repeater coordination law?",
        "<b>No.</b> Band plans are voluntary conventions; coordination recommends frequencies so repeaters "
        "don't interfere with each other.",
    )
    yield Card(
        "ctcss",
        "A repeater ignores you though you're strong into it. What's the likely cause?",
        "It requires a <b>CTCSS tone</b> (a sub-audible tone that opens its receiver), and yours is off.",
    )
    yield Card(
        "timer",
        "Why do repeaters have time-out timers, and why keep transmissions short anyway?",
        "The timer <b>cuts off a long transmission</b>. Short overs with pauses leave room for someone with an "
        "<b>emergency</b> to get in.",
    )
    yield Card(
        "etiquette",
        "How do you call a station and join a conversation on a repeater?",
        "Call: <b>their call sign, then yours</b>. Join: say your call sign <b>during a break</b> between "
        "transmissions.",
    )
    yield Card(
        "simplex",
        "How can you tell you don't need the repeater, and how do you pick a simplex frequency?",
        "<b>Listen on the repeater's input</b> (the reverse button): if you hear them clearly, simplex works. "
        "Avoid repeater inputs; call on <b>146.520 MHz</b>, then move.",
    )


def make_input(rng):
    out = rng.choice((146_640, 146_760, 146_940, 147_060, 147_180, 147_300))
    inp = out - 600 if out < 147_000 else out + 600
    assert abs(inp - out) == 600
    rule = "below" if inp < out else "above"
    return (
        f"Under the RAC 2 m band plan, what is the input for a repeater whose output is {out / 1000:.3f} MHz?",
        f"Outputs {'146.610–146.970' if rule == 'below' else '147.000–147.390'} MHz take inputs 600 kHz {rule}: "
        f"<b>{inp / 1000:.3f} MHz</b>. (Band-plan convention, not law.)",
    )


# 7 concept cards + 1 problem = 8 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("input", 1, make_input),)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
