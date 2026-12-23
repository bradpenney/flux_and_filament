"""Flashcards for what_is_electricity.md (What Is Electricity?).

Cards from the article's own body and Quick Recap.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="what_is_electricity",
    title="What Is Electricity?",
    topic="Circuit Foundations",
    summary="Voltage, current, resistance and power from a USB charger's label, and how Ohm's law ties them together.",
    status="published",
)


def cards():
    yield Card('voltage', 'What is voltage, and between what is it measured?',
               'The <b>push</b>: energy per coulomb, in <b>volts</b>. Always between <b>two points</b>.')
    yield Card('current', 'What is current, and is it used up around a loop?',
               'The <b>flow</b>: coulombs per second, in <b>amperes</b>. <b>Never used up</b> around a loop.')
    yield Card('resistance', 'What is resistance, and what sets it?',
               'What <b>limits the flow</b>, in <b>ohms</b>. Set by material, length, thickness and temperature.')
    yield Card('power', 'What is power, and its formula from V and I?',
               'The <b>rate of energy delivery</b>, in watts: <b>P = V × I</b>.')
    yield Card('ohm', 'Which equation ties voltage, current and resistance together?',
               '<b>V = I × R</b>.')
    yield Card('charger', 'A charger rated 5 V, 2 A can deliver how much power?',
               '5 × 2 = <b>10 W</b>.')
