"""Flashcards for breadboards.md (Breadboards).

Cards from the article's own body and Quick Recap.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="breadboards",
    title="Breadboards",
    topic="Practical Tools",
    summary="How a breadboard's holes connect, the power rails and their mid-board break, the centre gap, and common mistakes.",
    status="published",
)


def cards():
    yield Card('rows', 'On a breadboard, which holes in a row are connected?',
               '<b>a–e</b> are one node; <b>f–j</b> in the same row are a <b>separate</b> node.')
    yield Card('gap', 'What is the centre gap for?',
               "Components meant to <b>span it</b>, like DIP-package ICs and tactile switches, so their two sides aren't shorted.")
    yield Card('rails', 'What are the power rails?',
               'The red <b>+</b> and blue <b>−</b> strips running the length of the board.')
    yield Card('rail-break', 'What should you check on long power rails?',
               'A <b>break in the middle</b>: bridge it with a jumper if the circuit spans both halves.')
    yield Card('purpose', 'What is a breadboard for, and what comes after?',
               '<b>Prototyping</b> without solder. Once a circuit works, move it to something <b>permanent</b>.')
