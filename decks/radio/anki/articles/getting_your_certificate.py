"""Flashcards for docs/getting_your_certificate.md.

Concept cards only, each a fact the article cites to RIC-3 Issue 5, RIC-1, RIC-9 or
RBR-4 Issue 3: the certificate, the score thresholds, the order of qualifications,
the exam, fees, and call signs. Re-check against those sources whenever the article
is re-verified.

Learning cards in the site's words, never ISED bank questions.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="getting_your_certificate",
    title="Getting Your Certificate",
    topic="Getting Licensed",
    summary="The Amateur Radio Operator Certificate, the 70% and 80% thresholds, the other qualifications, how the exam works, fees, and call signs.",
    status="published",
)


def cards():
    yield Card(
        "one-certificate",
        "What authorization does a Canadian amateur station need?",
        "Only the operator's <b>Amateur Radio Operator Certificate</b>, with its qualifications. It belongs "
        "to the person, not the radio; there's no separate station licence.",
    )
    yield Card(
        "for-life",
        "How long is the certificate valid, and what must you keep up to date?",
        "<b>For life</b>, never renewed. Tell ISED of a new mailing address <b>within 30 days</b> (RBR-4 s. 13).",
    )
    yield Card(
        "thresholds",
        "What do 70% and 80% on the Basic exam earn?",
        "<b>70%</b>: Basic, every amateur band <b>above 30 MHz</b>. <b>80%</b>: Basic with Honours, adding the HF "
        "bands <b>below 30 MHz</b>.",
    )
    yield Card(
        "hf-routes",
        "Besides Honours, what else opens the bands below 30 MHz to a Basic holder?",
        "Adding the <b>Morse code</b> qualification (5 w.p.m.) or the <b>Advanced</b> qualification.",
    )
    yield Card(
        "order",
        "Can you write the Advanced exam before the Basic?",
        "You can attempt any exam at any time, but <b>no certificate is issued until you pass Basic</b> "
        "(RIC-1 s. 7.1).",
    )
    yield Card(
        "exam",
        "How is the Basic exam built?",
        "<b>100 questions</b>, one per topic area, drawn from a <b>published bank</b> of 984. No time limit and "
        "unlimited retakes.",
    )
    yield Card(
        "fees",
        "What does ISED charge for the exam and the first certificate?",
        "<b>Nothing.</b> An accredited examiner may charge a fee to cover their costs; it isn't paid to ISED.",
    )
    yield Card(
        "before-passing",
        "May someone without a certificate talk on an amateur station?",
        "Yes, if a <b>qualified operator is present</b> to perform the control functions (RIC-3 s. 4.5.4).",
    )
    yield Card(
        "call-sign",
        "What decides a call sign's prefix and suffix?",
        "The <b>prefix</b> follows where you live (move province and you get a new one); you can <b>choose</b> the "
        "suffix if it's free. Two-letter suffixes need five years as a holder.",
    )
