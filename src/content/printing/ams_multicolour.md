---
date: "2026-12-24 00:30"
title: "Multi-Colour Printing with an AMS: Flushes, Prime Towers and Waste"
description: "How one nozzle prints four colours, where the flushed filament goes and why it adds up, and the slicer settings and layouts that waste less of it."
heading: "Multi-Colour Printing with an AMS"
level: Intermediate
section: printing
deck:
  file: /downloads/printing/ams_multicolour.apkg
  cards: 12
  blurb: "How one nozzle prints several colours, where the flushed filament goes, and how to waste less of it."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *3D Printing*, in *Materials and Fixes*, beside the cards from any other article you've added."
---

:::about
Follows [Enclosed Printers](/printing/enclosed_printers/) in Materials and Fixes, and builds on [Slicing](/printing/slicing/): layers, walls and infill. The examples use a Bambu Lab P2S with the AMS 2 Pro and the A1 mini's AMS lite, and every number comes from Bambu's wiki, mostly its guide to reducing waste during filament changes.
:::

A Bambu printer with an AMS can print in four colours from one nozzle. But a nozzle holds one filament at a time, so each change of colour means pushing the old colour out first, and what's pushed out is waste. In Bambu's own example, a four-colour cube that weighs 11 g throws away 83 g of filament. Multi-colour printing is mostly the business of managing that.

Three questions cover it:

1. **How does one nozzle print four colours?** The AMS swaps the filament, and the printer flushes the old colour out before going on.
2. **Where does the filament go?** Into flushes and a prime tower, at every change, on every layer that has one.
3. **How do you waste less?** Fewer changes, smaller flushes, and putting the flushed filament somewhere useful.

## Question One: How Does One Nozzle Print Four Colours?

An **AMS** (Automated Material System) holds several spools and feeds whichever one the print needs. The AMS 2 Pro has four slots, each with its own feeder: a motor and gears that push the filament forward or pull it back to the spool, and a sensor that detects it. An internal hub merges the four paths into one tube to the printer, and a **buffer** between them keeps the feed in step with the extruder. The AMS lite, for the A1 series, is simpler: one feeder per slot pushes the filament straight to the toolhead, with no buffer. An A1 or A1 mini takes one AMS lite, so it prints at most four colours. A P2S takes up to four AMS 2 Pro units and four AMS HT units, 20 slots in all, and the P2S Combo ships with an AMS 2 Pro and the buffer already fitted.

Changing colour mid-print is a fixed procedure, and it's the same whatever the AMS:

<figure>
  <img src="/images/printing/ams_multicolour/change.svg" alt="Six steps of a filament change from red to blue, each drawn as filament entering a nozzle. 1, cut: a blade severs the red filament above the nozzle. 2, retract: the AMS pulls the red back to its slot, leaving red only below the cut. 3, feed: the AMS pushes blue down to the extruder. 4, flush: the red left below the cut is pushed out beside the plate, a blob grading from red to blue. 5, wipe: the nozzle moves across a wiper. 6, prime: it prints a layer on the prime tower, then returns to the part." width="900" loading="lazy">
  <figcaption>Every colour change, after Bambu's wiki. Steps 4 and 6 are where the filament goes.</figcaption>
</figure>

1. **Cut.** A blade in the toolhead severs the filament. On a P2S, a lever on the left of the toolhead presses against a folding stopper on the left of the frame, which pops out when the toolhead moves to the back.
2. **Retract.** The AMS pulls the old filament back to its slot.
3. **Feed.** The AMS pushes the new filament down to the extruder.
4. **Flush.** Some old filament is still in the extruder and nozzle, below the cut. The extruder pushes it out with the new filament until what comes out is purely the new colour. The flush is extruded beside the build plate and dropped away from the print, as fast as the plastic can melt and flow, so a 0.2 mm nozzle flushes noticeably slower than a 0.4 mm one.
5. **Wipe.** The nozzle passes back and forth over a wiper to shed the flushed plastic.
6. **Prime.** The nozzle prints a layer on the **prime tower**, a sacrificial column beside the parts, to settle the flow before it goes back to the part.

In Bambu Studio, each part or painted area is assigned a filament from the project's list. When the print is sent, Bambu Studio matches those to the AMS slots by type (PLA, PETG and so on) and colour, and lets you change the match by hand. Bambu's own spools carry RFID tags that the AMS reads, so it knows what's loaded without being told.

## Question Two: Where Does the Filament Go?

Every change costs a flush and a layer of prime tower, and the totals depend on how big each flush is and how many changes the print makes.

### The Flush Depends on the Colours

The flush must be big enough that no trace of the old colour reaches the part, because even a little shows as a discoloured layer. Bambu Studio works out a **flushing volume** for every from-and-to pair of filaments in the project. Colour decides most of it: Bambu's guide says darker colours need a larger flush to change to lighter ones, and lighter colours need less to change to darker. Black to white needs far more than white to black. Material matters too: a support filament is flushed thoroughly so that none of it contaminates the part it's meant to peel off.

### The Prime Tower Grows With the Print

The prime tower has to be as tall as the highest layer with a change on it. A print whose colours all sit near the top builds a tall tower of clean filament only to reach them. In Bambu's example, a part with its colour changes at the top used 14.76 g of prime tower; flipped upside down, with the changes at the bottom, it used 9.05 g, about 40% less.

### The Count Depends on the Layers

On each layer, the number of changes is one fewer than the number of colours on it. It isn't the same as the number of colours, because the printer starts each layer with the colour it finished the last one on. A layer of red, green and yellow makes two changes; a layer of one colour makes none. So the total is set by how many layers there are and how many colours each one crosses, and orientation can change that enormously:

<figure>
  <img src="/images/printing/ams_multicolour/layers.svg" alt="Two drawings of one part with four colour bands. Stood up, the bands are horizontal, so each layer is a single colour and the printer changes filament only where a band starts: three changes in the whole print. Laid on its side, every layer crosses all four bands, so each layer needs three changes; in Bambu's example that meant 22 times the waste and 11 times the print time." width="900" loading="lazy">
  <figcaption>Colour bands that run along the layers cost almost nothing. Bands that cross them cost a change on every layer.</figcaption>
</figure>

Bambu's four-colour cube shows how it adds up. At 0.2 mm layers it makes 153 filament changes and flushes 83 g, for a cube of 11 g.

## Question Three: How Do You Waste Less?

There are two kinds of lever: make fewer or smaller flushes, or send the flushed filament somewhere it does a job.

<figure>
  <img src="/images/printing/ams_multicolour/waste.svg" alt="Three bars from Bambu's example of a four-colour cube weighing 11 grams. One cube at 0.2 millimetre layers: 153 filament changes and 83 grams flushed, against 11 grams of cube. One cube at 0.28 millimetre layers: 111 changes and 61 grams flushed. Nine cubes at 0.2 millimetres: still 153 changes and 83 grams flushed, now against 99 grams of cubes." width="900" loading="lazy">
  <figcaption>Thicker layers mean fewer changes. More copies on the plate share the same changes.</figcaption>
</figure>

### Fewer Changes

The count is set by layers and orientation, so those are the first things to change.

- **Thicker layers** — fewer layers, so fewer changes. Bambu's cube at 0.28 mm instead of 0.2 mm made 111 changes instead of 153 and flushed 61 g instead of 83 g: 27% fewer changes and 26% less waste.
- **Orientation** — lay a tall part on its side if that puts its colours along the layers. Bambu's example of a tall part laid flat saved about 80% of the changes and the waste. But a part whose bands already run along its layers, as in the figure above, should stay standing; laying it down cost 22 times the waste.
- **The upside-down trick** — put the colour changes near the bed, and the prime tower stops early.

### Smaller Flushes

The **flushing volumes** dialog has a **Multiplier**: 1.00 by default, 0.90 for 10% less on every pair. Bambu's guide says the defaults lean on the generous side, so 0.8 or 0.9 can save filament, but test it: a flush that's too small shows up as discoloured layers. Single pairs can be edited in the table too.

### Flush Into Something Useful

What can't be avoided can be printed into part of the job, in three ways.

- **Flush into objects' infill** — the flush prints the infill, hidden inside the walls. Use it carefully: under light or transparent colours, or with few walls, the mixed colour can show through.
- **Flush into objects' support** — on by default, since support is thrown away anyway. It only works with the prime tower enabled.
- **Flush into this object** — mark extra parts, ones whose colour doesn't matter, to be printed with the flushed filament: a functional bracket, or something that will be painted. In Bambu's example, a cube that would flush about 70 g flushed under a gram, with the rest going into the extra parts.

### Share the Plate

A layer's changes are the same whether one part or nine is on it, as long as every part has the same colours on that layer. Nine copies of Bambu's cube on one plate cost the same 153 changes and 83 g as one: 9.2 g each instead of 83 g. Different parts in the same colours share well too: Bambu's mix of cubes and plate scrapers wasted 23% less printed together than apart.

The rule is about each layer, though, not the colours overall. Bambu's three traffic cones were all orange, white and black, but their stripes sat at different heights. Printed apart, they wasted 22 g in 16 changes; printed together, 72 g, because each cone's stripes added changes to the others' layers. Before committing to a layout, slice each option and compare the totals.

## Where You Might Have Seen This

The small pieces of waste plastic a Bambu printer drops during a multi-colour print are the flushes: one per filament change, each grading from the old colour to the new, dropped away from the print. A plate of keychains or name tags in two colours is the "share the plate" rule at work: once the colours change at the same layers, a full plate costs no more flushing than one tag.

## Practice

Four questions on changes, flushes and layouts.

::::question[1. Counting a Layer]{collapsed}
A layer has red, white and blue on it. How many filament changes does it make, and why isn't the answer three?

:::tip[Solution]{collapsed}
**Two.** The printer starts the layer on whichever colour it finished the previous layer with, so that one needs no change; then it changes twice to print the other two. The next layer starts on the last of them.
:::
::::

::::question[2. A Plate of Cubes]{collapsed}
Bambu's four-colour cube flushes 83 g when printed alone at 0.2 mm. How much flushed filament does each cube cost when nine are printed together?

:::tip[Solution]{collapsed}
Nine identical cubes have the same colours on every layer, so the plate makes the same 153 changes and flushes the same 83 g. Shared nine ways, that's **83 ÷ 9 ≈ 9.2 g per cube**, against 83 g for one alone.
:::
::::

::::question[3. Grey Inside White]{collapsed}
A white part with two walls is printed alongside black lettering, with **Flush into objects' infill** on. Faint grey patches show through the white. Why, and what would you change?

:::tip[Solution]{collapsed}
The infill was printed with flush from black to white, partly grey, and white plastic with two walls is thin enough for it to **show through**. Bambu's guide warns about exactly this for light and transparent colours. Turn the setting off for this part, add walls, or send the flush into support or into a separate object whose colour doesn't matter.
:::
::::

::::question[4. Flipping the Part]{collapsed}
A part's only colour change is a logo on its top face. Flipping it upside down cuts the prime tower in Bambu's example from 14.76 g to 9.05 g. Why does flipping help?

:::tip[Solution]{collapsed}
The prime tower must reach the **highest layer with a change**. With the logo on top, the tower is built all the way up in clean filament so that it's there for the last layers. Upside down, the changes happen in the first layers, and the tower stops once they're done.
:::
::::

## Quick Recap

:::recap
- **AMS**
  Several spools, one nozzle. AMS 2 Pro: four slots, hub, buffer. AMS lite: four slots, A1 series, no buffer.
- **The change**
  Cut, retract, feed, flush, wipe, prime. The flush and the prime tower are the waste.
- **Flushing volume**
  Set per colour pair. Dark to light needs more than light to dark.
- **Changes per layer**
  One fewer than the colours on the layer. Totals scale with layers.
- **Prime tower**
  As tall as the highest change. Put changes low and it stops early.
- **Waste less**
  Thicker layers, a good orientation, a multiplier of 0.8–0.9 after testing, flush into infill, support or a spare object.
- **Share the plate**
  More parts with the same colours on each layer share the same flushes. Mismatched layers make it worse.
:::

::flashcards

## What's Next

Every filament in the AMS has its own profile, and a spool from another maker starts on conservative generic values. **[Calibrating a Filament](/printing/calibration/)** measures the real ones: temperature, flow, and pressure advance.

## Further Reading

**Bambu Lab Wiki**

- [Reduce Waste during Filament Change](https://wiki.bambulab.com/en/software/bambu-studio/reduce-wasting-during-filament-change) — the change procedure, flushing volumes, the flush options, and every worked example here
- [Multi-Color Printing](https://wiki.bambulab.com/en/software/bambu-studio/multi-color-printing) — assigning filaments in Bambu Studio and mapping them to AMS slots
- [AMS 2 Pro: Introduction and Connection Guide](https://wiki.bambulab.com/en/ams-2-pro/manual/intro-and-connection-guide) — feeders, hub, buffer, drying and RFID
- [AMS lite Introduction](https://wiki.bambulab.com/en/ams-lite/manual/intro-ams-lite) — the A1 series' feeder, with no buffer
- [Connecting Multiple AMS Units](https://wiki.bambulab.com/en/ams/manual/multi-model-AMS-compatibility-guide) — how many units each printer takes

**Related Articles**

- [Slicing](/printing/slicing/) — layers, walls and infill, which decide where a flush can hide
- [Drying and Storing Filament](/printing/drying_and_storage/) — the AMS 2 Pro as a dryer
- [Orientation and Supports](/printing/orientation_and_supports/) — orientation for strength and overhangs, which a multi-colour layout has to respect too
