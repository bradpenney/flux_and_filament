---
title: "Multi-Colour Printing with an AMS: Flushes, Prime Towers and Waste"
source: src/content/printing/ams_multicolour.md
---

Flux and Filament. Three D Printing, Materials and Fixes. Article four: Multi-Colour Printing with an A M S. Flushes, Prime Towers and Waste.

[pause 1]

A Bambu printer with an A M S can print in four colours from one nozzle. But a nozzle holds one filament at a time, so each change of colour means pushing the old colour out first, and what's pushed out is waste. In Bambu's own example, a four-colour cube that weighs eleven grams throws away eighty-three grams of filament. Multi-colour printing is mostly the business of managing that. The examples use a Bambu Lab P two S with the A M S two Pro, and the eh one mini's A M S lite, and every number comes from Bambu's wiki, mostly its guide to reducing waste during filament changes.

Three questions cover it.

First, how does one nozzle print four colours? The A M S swaps the filament, and the printer flushes the old colour out before going on.

Second, where does the filament go? Into flushes and a prime tower, at every change, on every layer that has one.

And third, how do you waste less? Fewer changes, smaller flushes, and putting the flushed filament somewhere useful.

## Question one: how does one nozzle print four colours?

An A M S, an Automated Material System, holds several spools, and feeds whichever one the print needs. The A M S two Pro has four slots, each with its own feeder: a motor and gears that push the filament forward, or pull it back to the spool, and a sensor that detects it. An internal hub merges the four paths into one tube to the printer, and a buffer between them keeps the feed in step with the extruder. The A M S lite, for the eh one series, is simpler: one feeder per slot pushes the filament straight to the toolhead, with no buffer. An eh one or eh one mini takes one A M S lite, so it prints at most four colours. A P two S takes up to four A M S two Pro units and four A M S H T units, twenty slots in all, and the P two S Combo ships with an A M S two Pro, and the buffer already fitted.

Changing colour mid-print is a fixed procedure, and it's the same whatever the A M S. Take a change from red to blue.

One: cut. A blade in the toolhead severs the filament. On a P two S, a lever on the left of the toolhead presses against a folding stopper on the left of the frame, which pops out when the toolhead moves to the back.

Two: retract. The A M S pulls the old filament back to its slot, leaving red only below the cut.

Three: feed. The A M S pushes the new filament down to the extruder.

Four: flush. Some old filament is still in the extruder and nozzle, below the cut. The extruder pushes it out with the new filament, until what comes out is purely the new colour: a blob grading from red to blue. The flush is extruded beside the build plate, and dropped away from the print, as fast as the plastic can melt and flow, so a zero point two millimetre nozzle flushes noticeably slower than a zero point four.

Five: wipe. The nozzle passes back and forth over a wiper, to shed the flushed plastic.

And six: prime. The nozzle prints a layer on the prime tower, a sacrificial column beside the parts, to settle the flow before it goes back to the part.

Steps four and six are where the filament goes.

In Bambu Studio, each part or painted area is assigned a filament from the project's list. When the print is sent, Bambu Studio matches those to the A M S slots by type, P L A, P E T G, and so on, and by colour, and lets you change the match by hand. Bambu's own spools carry R F I D tags that the A M S reads, so it knows what's loaded without being told.

## Question two: where does the filament go?

Every change costs a flush and a layer of prime tower, and the totals depend on how big each flush is, and how many changes the print makes.

### The flush depends on the colours.

The flush must be big enough that no trace of the old colour reaches the part, because even a little shows as a discoloured layer. Bambu Studio works out a flushing volume for every from-and-to pair of filaments in the project. Colour decides most of it: Bambu's guide says darker colours need a larger flush to change to lighter ones, and lighter colours need less to change to darker. Black to white needs far more than white to black. Material matters too: a support filament is flushed thoroughly, so that none of it contaminates the part it's meant to peel off.

### The prime tower grows with the print.

The prime tower has to be as tall as the highest layer with a change on it. A print whose colours all sit near the top builds a tall tower of clean filament, only to reach them. In Bambu's example, a part with its colour changes at the top used fourteen point seven six grams of prime tower; flipped upside down, with the changes at the bottom, it used nine point oh five grams: about forty percent less.

### The count depends on the layers.

On each layer, the number of changes is one fewer than the number of colours on it. It isn't the same as the number of colours, because the printer starts each layer with the colour it finished the last one on. A layer of red, green, and yellow makes two changes; a layer of one colour makes none. So the total is set by how many layers there are, and how many colours each one crosses, and orientation can change that enormously.

Take one part with four colour bands. Stood up, the bands are horizontal, so each layer is a single colour, and the printer changes filament only where a band starts: three changes in the whole print. Laid on its side, every layer crosses all four bands, so each layer needs three changes; in Bambu's example, that meant twenty-two times the waste, and eleven times the print time. Colour bands that run along the layers cost almost nothing. Bands that cross them cost a change on every layer.

Bambu's four-colour cube shows how it adds up. At zero point two millimetre layers, it makes a hundred and fifty-three filament changes, and flushes eighty-three grams, for a cube of eleven grams.

## Question three: how do you waste less?

There are two kinds of lever: make fewer or smaller flushes, or send the flushed filament somewhere it does a job.

### Fewer changes.

The count is set by layers and orientation, so those are the first things to change.

Thicker layers: fewer layers, so fewer changes. Bambu's cube at zero point two eight millimetres, instead of zero point two, made a hundred and eleven changes instead of a hundred and fifty-three, and flushed sixty-one grams instead of eighty-three: twenty-seven percent fewer changes, and twenty-six percent less waste.

Orientation: lay a tall part on its side, if that puts its colours along the layers. Bambu's example of a tall part laid flat saved about eighty percent of the changes and the waste. But a part whose bands already run along its layers should stay standing; laying it down cost twenty-two times the waste.

And the upside-down trick: put the colour changes near the bed, and the prime tower stops early.

### Smaller flushes.

The flushing volumes dialog has a Multiplier: one point oh oh by default, and zero point nine oh for ten percent less on every pair. Bambu's guide says the defaults lean on the generous side, so zero point eight or zero point nine can save filament, but test it: a flush that's too small shows up as discoloured layers. Single pairs can be edited in the table too.

### Flush into something useful.

What can't be avoided can be printed into part of the job, in three ways.

Flush into objects' infill: the flush prints the infill, hidden inside the walls. Use it carefully: under light or transparent colours, or with few walls, the mixed colour can show through.

Flush into objects' support: on by default, since support is thrown away anyway. It only works with the prime tower enabled.

And flush into this object: mark extra parts, ones whose colour doesn't matter, to be printed with the flushed filament: a functional bracket, or something that will be painted. In Bambu's example, a cube that would flush about seventy grams flushed under a gram, with the rest going into the extra parts.

### Share the plate.

A layer's changes are the same whether one part or nine is on it, as long as every part has the same colours on that layer. Nine copies of Bambu's cube on one plate cost the same hundred and fifty-three changes, and eighty-three grams, as one: nine point two grams each, instead of eighty-three. Different parts in the same colours share well too: Bambu's mix of cubes and plate scrapers wasted twenty-three percent less printed together than apart.

The rule is about each layer, though, not the colours overall. Bambu's three traffic cones were all orange, white, and black, but their stripes sat at different heights. Printed apart, they wasted twenty-two grams in sixteen changes; printed together, seventy-two grams, because each cone's stripes added changes to the others' layers. Before committing to a layout, slice each option, and compare the totals.

## Where you might have seen this.

The small pieces of waste plastic a Bambu printer drops during a multi-colour print are the flushes: one per filament change, each grading from the old colour to the new, dropped away from the print. A plate of keychains or name tags in two colours is the "share the plate" rule at work: once the colours change at the same layers, a full plate costs no more flushing than one tag.

## Practice.

Four questions on changes, flushes, and layouts. Try each one before the answer.

Question one. A layer has red, white, and blue on it. How many filament changes does it make, and why isn't the answer three?

[pause 4]

Two. The printer starts the layer on whichever colour it finished the previous layer with, so that one needs no change; then it changes twice, to print the other two. The next layer starts on the last of them.

Question two. Bambu's four-colour cube flushes eighty-three grams when printed alone, at zero point two millimetres. How much flushed filament does each cube cost when nine are printed together?

[pause 4]

Nine identical cubes have the same colours on every layer, so the plate makes the same hundred and fifty-three changes, and flushes the same eighty-three grams. Shared nine ways, that's about nine point two grams per cube, against eighty-three for one alone.

Question three. A white part with two walls is printed alongside black lettering, with flush into objects' infill on. Faint grey patches show through the white. Why, and what would you change?

[pause 4]

The infill was printed with flush from black to white, partly grey, and white plastic with two walls is thin enough for it to show through. Bambu's guide warns about exactly this for light and transparent colours. Turn the setting off for this part, add walls, or send the flush into support, or into a separate object whose colour doesn't matter.

Question four. A part's only colour change is a logo on its top face. Flipping it upside down cuts the prime tower, in Bambu's example, from fourteen point seven six grams to nine point oh five. Why does flipping help?

[pause 4]

The prime tower must reach the highest layer with a change. With the logo on top, the tower is built all the way up in clean filament, so that it's there for the last layers. Upside down, the changes happen in the first layers, and the tower stops once they're done.

## Quick recap.

The A M S: several spools, one nozzle. The A M S two Pro has four slots, a hub, and a buffer; the A M S lite has four slots, for the eh one series, with no buffer.

The change: cut, retract, feed, flush, wipe, prime. The flush and the prime tower are the waste.

Flushing volume is set per colour pair. Dark to light needs more than light to dark.

Changes per layer: one fewer than the colours on the layer. Totals scale with layers.

The prime tower is as tall as the highest change. Put changes low, and it stops early.

Waste less: thicker layers, a good orientation, a multiplier of zero point eight to zero point nine after testing, and flush into infill, support, or a spare object.

And share the plate: more parts with the same colours on each layer share the same flushes. Mismatched layers make it worse.

[pause 1]

Every filament in the A M S has its own profile, and a spool from another maker starts on conservative generic values. Next comes Calibrating a Filament: Temperature, Flow, and Pressure Advance.

That's the end of Multi-Colour Printing with an A M S.
