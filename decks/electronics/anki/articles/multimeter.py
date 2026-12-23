"""Flashcards for multimeter.md (Using a Multimeter).

Cards from the article's own body and Quick Recap.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="multimeter",
    title="Using a Multimeter",
    topic="Practical Tools",
    summary="The dial and the jacks, why the voltage and current inputs are opposites, fuses and measurement categories, ranges, accuracy and habits.",
    status="published",
)


def cards():
    yield Card('dial-jacks', 'On a multimeter, what does the dial choose, and what do the jacks choose?',
               "The dial chooses <b>what's displayed</b>; the jacks choose the meter's <b>internal wiring</b>. Black in COM always.")
    yield Card('opposites', 'Input resistance on volts vs on amps?',
               'Volts: <b>more than 10 MΩ</b> across the circuit. Amps: <b>a few hundredths of an ohm</b> in its path.')
    yield Card('battery-amps', 'Why is the A jack across a battery a near-short?',
               'It puts <b>hundredths of an ohm</b> across the battery, whatever the dial says.')
    yield Card('fuse', "Why must a meter's current inputs be fused with the specified fuse?",
               'The fuse is a <b>safety part</b>: the exact high-energy fuse stops a mistake becoming a fire or blast.')
    yield Card('cat', 'What do measurement categories (CAT) rate?',
               '<b>Where</b> a meter can be used: CAT IV, III, II, 0, nearer the utility supply means bigger spikes.')
    yield Card('ol', 'What does OL mean on the display?',
               'The <b>range is too small</b> for the reading.')
    yield Card('range', 'Which range gives the most digits?',
               'The <b>smallest range that fits</b> the reading.')
    yield Card('accuracy', "How is a meter's accuracy specified?",
               '<b>±(% of reading + counts)</b>. The last digit is resolution, not certainty.')
    yield Card('habits', 'Three multimeter habits?',
               'Jacks first; <b>back to volts</b> after measuring current; resistance with <b>power off</b>; test on a known source.')
