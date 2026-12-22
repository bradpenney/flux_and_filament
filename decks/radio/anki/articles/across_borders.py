"""Flashcards for docs/across_borders.md.

Concept cards only, each a rule the article cites to ITU Radio Regulations Article 25,
RBR-4 Issue 3 (ss. 3.2, 6, 7) or RIC-3 Issue 5 section 8. Re-check against those
sources whenever the article is re-verified.

Learning cards in the site's words, never ISED bank questions.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="across_borders",
    title="Across Borders",
    topic="Getting Licensed",
    summary="The ITU treaty above the Act, the three ITU regions, third-party traffic, visitors to Canada, and operating abroad.",
    status="published",
)


def cards():
    yield Card(
        "treaty",
        "What sits above the Radiocommunication Act for amateur radio?",
        "The <b>ITU Radio Regulations</b>, a treaty that binds Canada; ISED administers the Act, Regulations "
        "and RBR-4 inside them.",
    )
    yield Card(
        "article-25",
        "When may a Canadian station not contact amateurs in another country?",
        "When that country has <b>notified the ITU that it objects</b>. Otherwise international contacts are "
        "allowed, limited to amateur purposes and personal remarks.",
    )
    yield Card(
        "regions",
        "Which ITU region is Canada in, and what are the other two?",
        "<b>Region 2</b>, the Americas. Region 1: Europe, Africa, the Middle East and the former Soviet Union. "
        "Region 3: the rest of Asia and Oceania.",
    )
    yield Card(
        "third-party",
        "Who is a third party, and does Canada allow international third-party traffic?",
        "Anyone in a contact <b>without an amateur authorization</b>. Canada allows it <b>with any station</b>; "
        "the other country decides for its own end.",
    )
    yield Card(
        "us-visitors",
        "How does an American amateur operate while visiting Canada?",
        "<b>No permit</b>: their own call sign plus \"portable\" and the Canadian prefix.",
    )
    yield Card(
        "cept-visitors",
        "What privileges does a visitor with a CEPT licence get in Canada?",
        "Those of a Canadian with <b>Basic and Advanced</b>, but no more than their own licence allows.",
    )
    yield Card(
        "to-us",
        "May a Basic holder operate in the United States, and under whose rules?",
        "<b>Yes, no permit.</b> Canadian privileges apply, limited by <b>United States band edges</b> and mode rules.",
    )
    yield Card(
        "to-cept",
        "What does a Canadian need for a CEPT permit to operate in Europe?",
        "<b>Basic and Advanced.</b> Honours alone isn't enough.",
    )
