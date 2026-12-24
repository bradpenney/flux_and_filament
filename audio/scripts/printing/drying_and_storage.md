---
title: "Drying and Storing Filament: Wet Spools, Drying Settings, Dry Boxes"
source: src/content/printing/drying_and_storage.md
---

Flux and Filament. Three D Printing, Materials and Fixes. Article one: Drying and Storing Filament. Wet Spools, Drying Settings, Dry Boxes.

[pause 1]

Every filament absorbs some water from the air, and Bambu Lab's wiki says so plainly: "All types of filament absorb moisture from the air to varying degrees when exposed to open air." Filament Materials measured how much: a saturated one kilogram spool of P L A holds about four grams of water, and T P U about eleven. This article is about what that water does at the nozzle, how to tell a spool is wet, and how to get it dry, and keep it that way. The settings come from Bambu Lab's drying table for its own filaments.

Three questions cover it.

First, what does water do in the nozzle? It turns to steam, and the print shows it.

Second, when should a spool be dried, and how? Bambu's table gives a temperature and a time for each filament, and each method.

And third, how do you keep it dry? Sealed, with desiccant, below twenty percent humidity.

## Question one: what water does in the nozzle.

A wet spool looks exactly like a dry one; the difference shows only once it's hot. Inside the nozzle, at two hundred and twenty degrees for P L A, the absorbed water turns to steam. Bambu's drying guide describes what follows: the steam expands the molten plastic, which raises the flow rate, and makes the extrusion unstable. The water was in the plastic all along; the nozzle is where it turns to steam.

The signs are both audible and visible. Bambu lists them as popping sounds from the nozzle, bubbles during extrusion, more stringing, rough surfaces, holes, and reduced layer adhesion. The last one matters most, and shows least: a part can look acceptable, and still break between its layers sooner than it should.

## Question two: when to dry, and how.

Drying drives the water back out with gentle, sustained heat, well below printing temperature, and below the point where the spool's plastic would soften.

### When to dry.

Bambu recommends drying before printing in five cases.

The spool has been open to the air for a long time, especially in a humid room.

You can't be sure it was kept sealed, or whether its desiccant was still working.

The print shows the signs: popping, bubbles, stringing, rough surfaces, holes, and weak layers.

The part has high demands on appearance, dimensional accuracy, or strength.

And the filament is one that absorbs water readily, such as T P U, P E T G, P C, or nylon blends.

Bambu's table also sorts its filaments by how much it matters. For P L A, P E T G, A B S, and A S A, drying before use is recommended; for T P U, P C, and the nylon composites, it's required. T P U, which takes up about two and a half times as much water as P L A, is the one to dry even when it seems fine.

### Three ways to dry.

Bambu's guide gives three methods, and which ones are open to you depends on the printer. The hotter the plastic prints, the hotter it dries.

A convection oven heats the spool evenly with moving air, and it's the reference method: fifty degrees for eight hours for P L A, sixty to sixty-five for P E T G, seventy for T P U, and seventy-five to eighty-five for A B S, A S A, and P C. The datasheets rule out a microwave or a kitchen oven, which can damage the filament.

The heatbed of an enclosed printer. With the bed lowered, the spool sits on it inside a cover, its cardboard box will do, for twelve hours, at a higher setting than an oven: sixty to seventy degrees for P L A, for example. Bambu says to flip the spool every six hours, with gloves on, so it heats evenly. This works only on an enclosed printer: Bambu's guide names the eh one mini, eh one, eh two L, and P one P as open-frame printers that can't dry filament this way. An enclosed printer such as the P two S can.

And a drying A M S. Bambu's A M S two Pro and A M S H T are filament feeders that also dry. The A M S two Pro reaches sixty-five degrees at most, enough for P L A and P E T G; Bambu marks it as possibly not drying A B S, A S A, T P U, or P C fully.

Two limits apply, whatever the method. The spool must survive the heat: Bambu rates its low-temperature spools to seventy degrees, and its high-temperature spools to ninety, and some third-party or printed spools deform sooner. And mixed loads need care: drying A B S at eighty degrees beside a spool of P L A or T P U can soften the P L A or T P U, so Bambu says to take low-temperature filaments out first.

After drying, let the spool cool for five to ten minutes, until it's no longer hot to the touch, then seal it away at once. Bambu's advice is to use a dried spool soon: left out, it starts absorbing water again.

## Question three: keeping it dry.

Drying fixes a wet spool; storage is what keeps the next one from getting wet. The Bambu datasheets give the same condition for every common filament: below twenty percent relative humidity, sealed, with desiccant, during printing as well as between prints.

In practice, that's an airtight box or bag with desiccant inside: silica gel, which absorbs water until it's saturated, and then has to be dried or replaced. A small hygrometer in the box shows whether it's actually below twenty percent, which is the only way to know the desiccant is still working. Bambu's own advice is the same: if you can't confirm the desiccant is still effective, assume the spool needs drying.

## Where you might have seen this.

The small "Do not eat" sachets in a new pair of shoes, or a box of electronics, are silica gel desiccant, doing the same job as the desiccant in a filament box: soaking up the water in a sealed space, before it can get into what's being protected.

## Practice.

Four questions on wet filament. Try each one before the answer.

Question one. A P E T G print starts with faint popping from the nozzle, and the walls come out rough, with a few pinholes. The settings worked last month, with the same spool. What's the likely cause?

[pause 4]

The spool has absorbed water. Popping, bubbles, rough surfaces, and holes are Bambu's listed signs of wet filament: water in the plastic flashes to steam in the hot nozzle. Dry it, at sixty to sixty-five degrees for eight hours in a convection oven, before blaming the settings.

Question two. Can a spool of T P U be dried by lowering the eh one mini's bed, and setting it to eighty-five degrees?

[pause 4]

No. Bambu's guide says heatbed drying works only on enclosed printers, and names the eh one mini as open-frame: the heat escapes, instead of building up around the spool. Use a convection oven, at seventy degrees for eight hours for T P U, or an enclosed printer's bed.

Question three. You want to dry a spool of A B S at eighty degrees, and there's a half-used spool of P L A that could go in with it. Should it?

[pause 4]

No. Eighty degrees is well above where P L A softens, its heat deflection temperature being fifty-four, so the P L A could deform on the spool. Dry it separately, at fifty degrees. Check the spools too: a low-temperature spool is rated only to seventy degrees.

Question four. A filament box with a hygrometer reads forty-five percent humidity. The desiccant inside was fresh three months ago. What does the reading say?

[pause 4]

The desiccant is saturated, or the box leaks, so the spools inside are absorbing water. The target is under twenty percent. Dry or replace the desiccant, and dry the spools before any print where strength or finish matters.

## Quick recap.

What water does: absorbed water turns to steam in the hot nozzle, expanding the melt, and making the extrusion unstable.

The signs: popping, bubbles, more stringing, rough surfaces, holes, and weaker layer bonds.

When to dry: after long exposure, when unsure, when the signs appear, for demanding parts, and always for T P U, P C, and nylon blends.

How to dry: a convection oven, for eight hours, at fifty degrees for P L A, sixty to sixty-five for P E T G, and seventy for T P U; an enclosed printer's bed for twelve hours, never an open-frame printer like the eh one mini; or a drying A M S, within its limit. Mind the spool's rating, and never dry P L A beside a hotter filament.

And storage: sealed, with desiccant, below twenty percent humidity. A hygrometer shows whether the desiccant still works.

[pause 1]

Some plastics need an enclosed printer for printing, not just drying. Next comes Engineering Filaments: A B S, A S A, P C and Nylon Need an Enclosure.

That's the end of Drying and Storing Filament.
