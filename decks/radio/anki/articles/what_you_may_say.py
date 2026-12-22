"""Flashcards for docs/what_you_may_say.md.

Concept cards only, each a rule the article cites to the Radiocommunication
Regulations (ss. 46–49), RBR-4 Issue 3 s. 8 or ITU RR No. 4.9. Re-check against
those sources whenever the article is re-verified.

Learning cards in the site's words, never ISED bank questions.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="what_you_may_say",
    title="What You May Say",
    topic="Getting Licensed",
    summary="Who amateurs may talk to, what can't be sent, who must be in control, sharing the bands, and emergencies.",
    status="published",
)


def cards():
    yield Card(
        "who",
        "Who may an amateur station communicate with?",
        "<b>Other amateur stations.</b> No broadcasting to the public; beacons are fine.",
    )
    yield Card(
        "nothing-secret",
        "May you use a code or a new digital mode on the air?",
        "Only if it's <b>not secret</b>: a mode you invented is fine once its encoding is <b>published</b>.",
    )
    yield Card(
        "no-business",
        "What content is barred from the amateur service?",
        "<b>Business</b> of any kind (even selling your car on a net), <b>payment</b>, music, recordings and "
        "broadcast programming.",
    )
    yield Card(
        "equipment",
        "May an amateur radio transmit outside the amateur bands, or an amplifier boost a licence-exempt radio?",
        "<b>No</b> to both: equipment stays in its service.",
    )
    yield Card(
        "control",
        "May someone without a certificate use your station?",
        "Only <b>under the supervision and in the presence of</b> a certificate holder. The person in control "
        "sets the privileges; owner and operator share responsibility.",
    )
    yield Card(
        "others-radios",
        "When may you install or repair someone else's amateur station?",
        "Only if <b>they hold a certificate</b>.",
    )
    yield Card(
        "secondary",
        "What does being a secondary user of a band mean?",
        "Amateurs <b>must not cause interference</b> to the primary service and <b>aren't protected</b> from it. "
        "Between amateurs, equal rights, and never deliberate interference.",
    )
    yield Card(
        "distress",
        "You hold Basic only and hear an unanswered distress call on an HF band. May you answer?",
        "<b>Yes.</b> A station assisting one in distress may use <b>any means</b> at its disposal (ITU RR No. 4.9).",
    )
    yield Card(
        "relief",
        "May you relay disaster-relief messages on a non-amateur frequency for an agency?",
        "<b>No.</b> Emergency messages for relief organizations are allowed only <b>between amateur stations</b>.",
    )
