"""Flashcards for docs/amateurs_code.md.

Concept cards only: the two rulebooks, the two codes the article quotes, and the
habits they ask for on the air.

Learning cards in the site's words, never ISED bank questions.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="amateurs_code",
    title="The Amateur's Code",
    topic="On the Air",
    summary="The law and the codes of conduct, Canada's Code of Ethics, The Radio Amateur's Code, and what they ask on the air.",
    status="published",
)


def cards():
    yield Card(
        "two-rulebooks",
        "How do RBR-4 and the Code of Ethics differ?",
        "RBR-4 is <b>law</b>: ISED enforces it and breaking it can cost a certificate. The Code of Ethics is "
        "<b>voluntary</b>: nobody enforces it, but it's how other amateurs judge you.",
    )
    yield Card(
        "canada-code",
        "What four qualities does Canada's Code of Ethics give the thoughtful radio amateur?",
        "<b>Responsible, Progressive, Helpful, Public Spirited</b> (Bill Wilson, VE3NR, 1997).",
    )
    yield Card(
        "segal-code",
        "What six principles does The Radio Amateur's Code list?",
        "<b>Considerate, Loyal, Progressive, Friendly, Balanced, Patriotic</b> (Paul M. Segal, W9EEA, 1928).",
    )
    yield Card(
        "balanced",
        "What does \"Balanced\" mean in The Radio Amateur's Code?",
        "Radio never interferes with your duties to <b>family, job, school or community</b>.",
    )
    yield Card(
        "listen-first",
        "A frequency seems quiet. What do you do before calling on it?",
        "<b>Listen</b> for a while (a conversation may be in a pause, or you may hear only one side), then "
        "<b>ask if it's in use</b>.",
    )
