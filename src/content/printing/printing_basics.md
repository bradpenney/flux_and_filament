---
date: "2026-12-22 12:00"
title: "Printing Basics: How a 3D Printer Builds a Part"
description: "The Printing Basics articles in reading order: how fused-filament printing works, the plastics it melts, slicing a model, and a first good print."
heading: "Printing Basics"
kind: topic
section: printing
---

A fused-filament printer melts a strand of plastic and draws with it, one thin line at a time, one layer on top of the last. This topic follows that strand from the spool to a finished part, on a Bambu Lab A1 mini: what the machine does to it, what the plastic itself can and can't take, and how a slicer turns a 3D model into the lines the printer draws.

Each article stands on its own, but they're written to be read in this order, and each one ends by pointing to the next. No prior knowledge is assumed.

::topicmap

## 1. The Machine and the Material

What actually happens between the spool and the build plate, and why a printed part behaves differently from a moulded one.

:::cards
- [How FDM Printing Works](/printing/how_fdm_printing_works/)

  lines, layers and the bond between them: why a part is weaker standing up, and why overhangs droop

- [Filament Materials](/printing/filament_materials/)

  PLA, PETG and TPU from their datasheets: the heat a part survives, how far it bends, and how much water a spool drinks

:::

## 2. From Model to Part

How a 3D model on screen becomes the moves a printer runs, and what decides how strong, heavy and slow the part will be.

:::cards
- [Slicing](/printing/slicing/)

  walls, solid shells, sparse infill and supports: what a slicer decides for every layer, and the G-code it writes

- [Orientation and Supports](/printing/orientation_and_supports/)

  which way up a part prints: strength, supports, plate contact and clean faces, and what auto-orient weighs

- [First Print and Calibration](/printing/first_print/)

  what the printer checks before it starts, why the first layer's height matters to a tenth of a millimetre, and how to judge it

:::

## 3. Designing Your Own Parts

What changes when the model is one you drew: the shapes, holes, gaps and walls that print well and fit.

:::cards
- [Designing for Print](/printing/design_for_print/)

  chamfers over fillets, holes that print small and the slicer setting that corrects them, clearance for parts that move, walls in line widths, and hollow resin parts

:::
