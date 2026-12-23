---
date: "2026-12-05 12:00"
title: "Electronics Flashcards: An Anki Deck That Grows Article by Article"
description: "Free Anki flashcards for the Electronics section articles. Add an article's cards when you finish it; re-imports update cards and keep your history."
heading: "Flashcards"
level: Beginner
section: electronics
---

<!-- Converted from exploring_electronics/docs/tools/flashcards.md by tools/convert.py. -->

:::about
No prior experience with Anki is needed. You'll need the free [Anki](https://apps.ankiweb.net/) desktop app, AnkiDroid on Android, or AnkiMobile on iPhone and iPad.
:::

Reading an article once leaves very little behind a month later. Spaced repetition fixes that by showing each card again just before you'd forget it, at gaps that grow from days to months. Anki is the free app that does the scheduling.

Articles get a small deck of their own, usually 10 to 15 cards, just after the Quick Recap. The articles from Circuit Foundations through Power have them, from [Conductors, Insulators, and Semiconductors](/electronics/conductors_and_insulators/) to [Voltage Regulators](/electronics/voltage_regulators/). You add an article's cards when you finish reading it, and they join every card you've already added. Over months the collection grows into one deck, built in the order you learned it.

## Two Kinds of Card

The cards come in two kinds, because electronics needs both the ideas and the arithmetic.

**Concept cards** ask you to recall an idea, a rule, or the reason something behaves the way it does. They're quick, and you answer them in your head.

**Problem cards** carry a green *Problem* label. They give you a circuit to work on paper, or with a calculator, before you flip the card. The back shows the worked solution, with units.

:::tip[Grade yourself honestly]
On a problem card, press *Again* if any step was wrong, even when the final number matched. A wrong unit prefix counts as wrong: milliamps and amps are a thousand times apart.
:::

## How the Deck Grows

Every article's cards go under the section's own deck, inside one *Flux & Filament* deck, organized by topic and then by article:

```text title="Deck layout in Anki"
Flux & Filament
└── Electronics
    ├── Circuit Foundations
    │   ├── Ohm's Law and Power
    │   └── ...
    └── Components
        └── ...
```

Studying the *Electronics* deck reviews everything due across the section's articles, and the top-level *Flux & Filament* deck takes in the Radio, 3D Printing and CNC cards too. You can also click into one topic or one article to drill just that.

## Adding an Article's Cards

The button at the end of an article downloads its `.apkg` file. To add it:

1. Download the article's `.apkg` file.
2. In Anki, choose **File → Import** and select the file. On a phone, open the downloaded file and choose Anki.
3. The new cards appear under *Flux & Filament*, in *Electronics*, next to every article you've already added.

Re-importing is safe. Every card has a permanent identity, so if an article's cards are corrected later, importing the file again updates those cards in place and keeps your review history, without duplicates. The one exception is a card whose note type you've changed in Anki yourself: Anki treats that as a different card.

:::warning[Suspend cards, don't delete them]
If a card isn't useful to you, **suspend** it (right-click in the browser, then *Toggle Suspend*). A deleted card comes back the next time you import its article, but a suspended card stays out of your reviews permanently.
:::

## Setting a Daily Pace

Anki introduces a limited number of new cards each day, 20 by default. That limit controls how fast the deck grows in your reviews, whatever its size. If daily reviews start taking longer than you want, lower the new-card limit in the deck's options. A large collection still means a short daily session, because Anki only shows the cards that are due.

The cards are free for non-commercial use. The [Radio section's flashcards](/radio/tools/flashcards/) work the same way, and so do the decks at the end of the [3D Printing](/printing/) and [CNC](/cnc/) articles. All of them sit beside these under *Flux & Filament*, so one Anki collection holds every section.
