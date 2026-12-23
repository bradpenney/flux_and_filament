"""Flashcards for bench_power_supply.md (Bench Power Supplies).

Cards from the article's own body and Quick Recap.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="bench_power_supply",
    title="Bench Power Supplies",
    topic="Practical Tools",
    summary="Constant voltage and constant current, the crossover, a safe first power-up, reading a spec sheet, and lead resistance.",
    status="published",
)


def cards():
    yield Card('cv', 'What does a bench supply do in constant-voltage (CV) mode?',
               '<b>Holds the set voltage</b> whatever the load draws.')
    yield Card('cc', 'When does a bench supply switch to constant current (CC)?',
               'When the load would draw more than the <b>current limit</b>: it holds the current and lets the voltage fall.')
    yield Card('crossover', 'What is the crossover resistance?',
               '<b>Set voltage ÷ current limit</b>. Loads above it get CV; loads below it get CC.')
    yield Card('short', 'A short across a supply limited to 100 mA draws how much?',
               '<b>100 mA</b>, not amps. The CC lamp tells you.')
    yield Card('power-up', 'A safe first power-up, in order?',
               'Set the voltage, set a <b>tight current limit</b>, connect with the <b>output off</b>, switch on, read the lamp.')
    yield Card('readback', 'What does the current readback show?',
               'What the circuit <b>draws</b>, within the stated accuracy.')
    yield Card('leads', 'At amps, what makes the voltage at the circuit lower than the display?',
               '<b>Lead resistance</b>. Use short thick leads or <b>sense terminals</b>.')
