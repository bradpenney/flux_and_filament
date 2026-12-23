"""Flashcards for ams_multicolour.md (Multi-Colour Printing with an AMS).

Concept cards from Bambu Lab's wiki: Reduce Waste during Filament Change (the change procedure, flushing
volumes, the prime tower, changes per layer, the flush options and the worked examples), the AMS 2 Pro and AMS lite
introductions, the multi-AMS connection guide, and the P2S FAQ.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="ams_multicolour",
    title="Multi-Colour Printing with an AMS",
    topic="Materials and Fixes",
    summary="How one nozzle prints several colours, where the flushed filament goes, and how to waste less of it.",
    status="published",
)


def cards():
    yield Card("ams", "What does AMS stand for, and what does it do?",
               "<b>Automated Material System</b>: holds several spools and feeds whichever one the print needs.")
    yield Card("lite", "AMS 2 Pro vs AMS lite: the difference in how they feed?",
               "AMS 2 Pro: four feeders merge in a <b>hub</b>, through a <b>buffer</b> to the printer. AMS lite (A1 "
               "series): each feeder pushes straight to the toolhead, <b>no buffer</b>.")
    yield Card("p2s", "Most colours on a P2S?",
               "<b>20</b>: up to four AMS 2 Pro plus four AMS HT units.")
    yield Card("steps", "The six steps of a filament change?",
               "<b>Cut</b>, <b>retract</b>, <b>feed</b>, <b>flush</b>, <b>wipe</b>, <b>prime</b>.")
    yield Card("why-flush", "Why must the printer flush after a change?",
               "Old filament is left in the extruder and nozzle <b>below the cut</b>; it's pushed out until only the "
               "new colour comes through.")
    yield Card("dark", "Which needs the bigger flush: black to white, or white to black?",
               "<b>Black to white.</b> Dark to light needs more than light to dark.")
    yield Card("tower", "How tall must the prime tower be?",
               "As tall as the <b>highest layer with a change</b>. Changes near the bed let it stop early.")
    yield Card("per-layer", "How many changes does a layer with n colours make?",
               "<b>n − 1</b>: each layer starts with the colour the last one ended on.")
    yield Card("cube", "Bambu's four-colour cube (11 g) at 0.2 mm: changes and waste?",
               "<b>153</b> changes, <b>83 g</b> flushed. At 0.28 mm: 111 changes, 61 g.")
    yield Card("multiplier", "What does the flushing-volume Multiplier do, and what's the risk?",
               "Scales every flush (0.9 = 10% less). Too low shows as <b>discoloured layers</b>; test before trusting it.")
    yield Card("flush-into", "Three places Bambu Studio can send flush instead of the waste chute?",
               "Objects' <b>infill</b> (risky under light colours), objects' <b>support</b> (on by default, needs the "
               "prime tower), or a spare <b>object</b> whose colour doesn't matter.")
    yield Card("share", "When does printing several parts together reduce waste, and when does it increase it?",
               "Less when they share colours <b>on each layer</b>; more when their colour bands sit at different heights "
               "(Bambu's traffic cones: 22 g apart, 72 g together).")
