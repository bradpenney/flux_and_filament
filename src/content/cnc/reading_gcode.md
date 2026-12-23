---
date: "2026-12-24 04:00"
title: "Reading G-code: The Language a Controller Runs"
description: "The Reading G-code articles in reading order: words, lines and the small vocabulary, then arcs, the modes a controller keeps, and offsets."
heading: "Reading G-code"
kind: topic
section: cnc
---

Every job ends as a text file of G-code, the language a CNC controller reads one line at a time. This topic is about reading that file: what a line says, and what the controller has to remember from earlier lines to make sense of it. Being able to read it is how you catch a wrong unit, a missing work offset or a plunge before the bit does.

Each article stands on its own, but they're written to be read in this order, and the first ends by pointing to the second. [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) comes first, since every coordinate in a file is measured from the zeros it sets.

::topicmap

## 1. Reading a File

From a single line's words to the state the controller carries between them.

:::cards
- [Reading G-code: What Those Lines Actually Mean](/cnc/reading_gcode_basics/)

  words and lines, the handful of codes behind almost every file, and why a generated file runs to thousands of lines

- [G-code Arcs, Modes and Offsets](/cnc/gcode_arcs_and_offsets/)

  how a G2 arc is defined and rejected, the modes that persist between lines, and the offsets that decide where zero is

:::

## Where to Start

Start with **[What Those Lines Actually Mean](/cnc/reading_gcode_basics/)**. If a file has ever moved the bit somewhere you didn't expect, the second article is about exactly that.
