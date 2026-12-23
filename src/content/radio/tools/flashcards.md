---
date: "2026-12-05 12:00"
title: "Radio Flashcards: An Anki Deck That Grows Article by Article"
description: "Free Anki flashcards for each article in the Radio section. Add an article's cards when you finish it; re-imports update cards and keep your history."
heading: "Flashcards"
level: Beginner
section: radio
---

<!-- Converted from exploring_radio/docs/tools/flashcards.md by tools/convert.py. -->

:::about
No prior experience with Anki is needed. You'll need the free [Anki](https://apps.ankiweb.net/) desktop app, AnkiDroid on Android, or AnkiMobile on iPhone and iPad.
:::

Reading an article once leaves very little behind a month later. Spaced repetition fixes that by showing each card again just before you'd forget it, at gaps that grow from days to months. Anki is the free app that does the scheduling.

Articles in this section end with a small deck of their own, usually 5 to 15 cards, in a Flashcards section just after the Quick Recap, the summary near each article's end. You add an article's cards when you finish reading it, and they join every card you've already added. Over months the collection grows into one deck, built in the order you learned it.

## Article Cards and the Exam-Prep Deck

The Radio section offers two kinds of Anki deck, built for two different jobs, and they never share a card.

:::grid
- **Article flashcards**
  **For understanding.** Small decks, one per article, in this section's own words. They test the ideas and the reasoning behind them, and they grow with your reading.
- **[Exam prep: the ISED question bank](/radio/tools/ised_basic_anki_deck/)**
  **The exam's own questions.** All 984 questions in ISED's Basic Qualification bank, worded exactly as the exam words them, in one deck. It's useful only as a whole, so it's one download.
:::

Both can live in the same Anki collection: they sit under different top-level decks, so studying one never pulls in the other.

## Two Kinds of Card

The article flashcards come in two kinds, because radio needs both the ideas and the arithmetic.

**Concept cards** ask you to recall an idea, a rule, or the reason something behaves the way it does. They're quick, and you answer them in your head.

**Problem cards** carry a green *Problem* label. They give you a calculation to work before you flip the card, usually in your head with the methods the article teaches. The back shows the worked solution.

:::tip[Grade the method, not the answer]
On a problem card, press *Again* if any step was wrong, even when the final number matched. The method is what you're training, and a lucky answer will fail you the next time.
:::

## How the Deck Grows

Every article's cards go under the section's own deck, inside one *Flux & Filament* deck, organized by topic and then by article:

```text title="Deck layout in Anki"
Flux & Filament
└── Radio
    ├── Radio Fundamentals
    │   ├── Decibels
    │   └── ...
    └── Propagation
        └── ...
```

Studying the *Radio* deck reviews everything due across the section's articles, and the top-level *Flux & Filament* deck takes in the Electronics, 3D Printing and CNC cards too. You can also click into one topic or one article to drill just that.

## Adding an Article's Cards

The download button in each article's Flashcards section gets its `.apkg` file. To add it:

1. Download the article's `.apkg` file.
2. In Anki, choose **File → Import** and select the file. On a phone, open the downloaded file and choose Anki.
3. The new cards appear under *Flux & Filament*, in *Radio*, next to every article you've already added.

Re-importing is safe. Every card has a permanent identity, so if an article's cards are corrected later, importing the file again updates those cards in place and keeps your review history, without creating duplicates. The exception is a card whose identity changes, for example one replaced by a new card rather than corrected: that arrives as a new card, and the old one stays until you delete it.

:::warning[Suspend cards, don't delete them]
If a card isn't useful to you, **suspend** it (right-click in the browser, then *Toggle Suspend*). A deleted card comes back the next time you import its article, but a suspended card stays out of your reviews permanently.
:::

## Setting a Daily Pace

Anki introduces a limited number of new cards each day, 20 by default. That limit controls how fast the deck grows in your reviews, whatever its size. If daily reviews start taking longer than you want, lower the new-card limit in the deck's options. A large collection still means a short daily session, because Anki only shows the cards that are due.

The cards are free for non-commercial use. The [Electronics section's flashcards](/electronics/tools/flashcards/) work the same way, and so do the decks at the end of the [3D Printing](/printing/) and [CNC](/cnc/) articles. All of them sit beside these under *Flux & Filament*, so one Anki collection holds every section.
