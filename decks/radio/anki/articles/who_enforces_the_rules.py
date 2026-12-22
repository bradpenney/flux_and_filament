"""Flashcards for docs/who_enforces_the_rules.md.

Concept cards only, each a provision the article cites to the Radiocommunication Act
(ss. 4, 5, 8, 9, 10, 15.1) or the Regulations. Re-check against the Act whenever the
article is re-verified.

Learning cards in the site's words, never ISED bank questions.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="who_enforces_the_rules",
    title="Who Enforces the Rules",
    topic="Getting Licensed",
    summary="The Radiocommunication Act and its two branches, radio inspectors and their limits, suspension, and the two routes to a penalty.",
    status="published",
)


def cards():
    yield Card(
        "act",
        "Which document creates the offences and penalties for radiocommunications?",
        "The <b>Radiocommunication Act</b>. It delegates the details: Cabinet makes the <b>Regulations</b> "
        "(defining the amateur service) and the Minister sets standards like <b>RBR-4</b> through ISED.",
    )
    yield Card(
        "inspector-home",
        "When may a radio inspector enter your home?",
        "Only with your <b>consent</b>, a <b>warrant</b> from a justice of the peace, or <b>exigent "
        "circumstances</b>. Other places, at a reasonable time.",
    )
    yield Card(
        "force",
        "When may an inspector executing a warrant use force?",
        "Only <b>accompanied by a peace officer</b>, and only if the warrant <b>specifically authorizes</b> force.",
    )
    yield Card(
        "duties",
        "What do you owe an inspector?",
        "Assist, answer reasonable requests, don't obstruct or mislead, and <b>show your certificate within "
        "48 hours</b> if asked.",
    )
    yield Card(
        "suspension",
        "Can the Minister suspend your certificate for a contravention without notice?",
        "<b>No.</b> It needs your consent, or <b>written notice and a reasonable chance to respond</b>; notice "
        "alone is enough only for unpaid fees.",
    )
    yield Card(
        "off-band",
        "Is a brief, low-power test just outside an amateur band allowed?",
        "<b>No.</b> It's operating outside your authorization; there's no exception for low power or short "
        "tests, and the control operator is responsible.",
    )
    yield Card(
        "penalties",
        "What are the two routes to a penalty, and their maximums for an individual?",
        "<b>Prosecution</b>: up to $5,000, a year in prison, or both. <b>Administrative monetary penalty</b>: up "
        "to $25,000 for a first violation, $50,000 for a subsequent one.",
    )
    yield Card(
        "false-signals",
        "Is sending MAYDAY when there's no emergency an offence?",
        "Yes: a <b>false distress signal</b> is an offence under section 9(1)(a) of the Act, prosecuted under "
        "section 10(1).",
    )
