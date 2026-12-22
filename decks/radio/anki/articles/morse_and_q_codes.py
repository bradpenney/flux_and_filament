"""Flashcards for docs/morse_and_q_codes.md.

Concept cards only: Morse timing from ITU-R M.1677-1, CW procedure, the
abbreviations and prosigns (M.1677-1 names, and KN as amateur custom), the Q-codes
the article lists, and full break-in. The article teaches no calculation.

Learning cards in the site's words, never ISED bank questions.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="morse_and_q_codes",
    title="Morse Code and Q-Codes",
    topic="On the Air",
    summary="Morse timing, calling and answering CQ on CW, abbreviations and prosigns, the common Q-codes, and full break-in.",
    status="published",
)


def cards():
    yield Card(
        "timing",
        "How is Morse timing built from the dot (ITU-R M.1677-1)?",
        "A <b>dash is 3 dots</b>. Spaces: <b>1 dot</b> within a letter, <b>3</b> between letters, <b>7</b> between words.",
    )
    yield Card(
        "cq",
        "How do you call CQ on CW, and how do you answer one?",
        "Call: <b>CQ ×3, DE, your call ×3, K</b>. Answer: <b>their call ×2, DE, yours ×2</b>. Send at a speed you "
        "can receive, because they'll match it.",
    )
    yield Card(
        "abbreviations",
        "What do CQ, DE, K, R, DX and 73 mean?",
        "Calling any station; from; go ahead (any station); all received; a distant station; best regards.",
    )
    yield Card(
        "prosigns",
        "What are AR, BT, AS and SK, sent as prosigns?",
        "Letters <b>run together</b> as one character. AR: end of message (M.1677-1's cross). BT: separator "
        "(double hyphen). AS: wait. SK: end of the contact (end of work).",
    )
    yield Card(
        "kn",
        "What does KN mean, and how is it different from K?",
        "<b>Go ahead, only the station I'm working</b>: amateur custom, not in M.1677-1. Plain K invites anyone.",
    )
    yield Card(
        "q-question",
        "How does a question mark change a Q-code? Use QRS as the example.",
        "With it, the code <b>asks</b>; without, it <b>states</b>. QRS? \"Shall I send more slowly?\" QRS: \"Send more slowly.\"",
    )
    yield Card(
        "q-frequency",
        "What do QRL?, QSY, QRZ? and QRX mean?",
        "<b>QRL?</b> Is this frequency in use? (send before transmitting). <b>QSY</b> change frequency. <b>QRZ?</b> "
        "who is calling me? <b>QRX</b> I will call you again.",
    )
    yield Card(
        "q-conditions",
        "What do QRM, QRN, QSB and QTH mean?",
        "<b>QRM</b> interference from other stations. <b>QRN</b> static, natural noise. <b>QSB</b> your signal is "
        "fading. <b>QTH</b> my location is.",
    )
    yield Card(
        "qsk",
        "What is full break-in (QSK) CW?",
        "Incoming signals are <b>received between your own dots and dashes</b>, so the other station can "
        "interrupt you mid-word.",
    )
