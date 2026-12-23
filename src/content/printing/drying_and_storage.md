---
date: "2026-12-23 07:15"
title: "Drying and Storing Filament: Wet Spools, Drying Settings, Dry Boxes"
description: "What absorbed water does in a hot nozzle, the signs of a wet spool, when to dry, Bambu's drying settings by oven, printer bed or AMS, and storing filament dry."
heading: "Drying and Storing Filament"
level: Beginner
section: printing
deck:
  file: /downloads/printing/drying_and_storage.apkg
  cards: 12
  blurb: "What water does in a hot nozzle, the signs of a wet spool, when and how to dry it, and storing filament dry."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *3D Printing*, in *Materials and Fixes*, beside the cards from any other article you've added."
---

:::about
Builds on [Filament Materials](/printing/filament_materials/#question-three-moisture), which measures how much water PLA, PETG and TPU absorb. The settings here come from Bambu Lab's drying table for its own filaments; the examples use a Bambu Lab A1 mini.
:::

Every filament absorbs some water from the air, and Bambu Lab's wiki says so plainly: "All types of filament absorb moisture from the air to varying degrees when exposed to open air." [Filament Materials](/printing/filament_materials/#question-three-moisture) measured how much: a saturated 1 kg spool of PLA holds about 4 g of water, and TPU about 11 g. This article is about what that water does at the nozzle, how to tell a spool is wet, and how to get it dry and keep it that way.

Three questions cover it:

1. **What does water do in the nozzle?** It turns to steam, and the print shows it.
2. **When should a spool be dried, and how?** Bambu's table gives a temperature and a time for each filament and each method.
3. **How do you keep it dry?** Sealed, with desiccant, below 20 percent humidity.

## Question One: What Water Does in the Nozzle

A wet spool looks exactly like a dry one; the difference shows only once it's hot. Inside the nozzle, at 220 °C for PLA, the absorbed water turns to steam. Bambu's drying guide describes what follows: the steam expands the molten plastic, which raises the flow rate and makes the extrusion unstable.

<figure>
  <img src="/images/printing/drying_and_storage/steam.svg" alt="Filament carrying absorbed water feeds down into the heater block. In the melt zone the water turns to steam and expands the melt, pushing plastic out in uneven bursts. The printed line comes out with holes, a rough skin and strings. The signs: popping from the nozzle, bubbles in the extrusion, more stringing and oozing, rough surfaces and holes, and weaker layer bonds." width="900" loading="lazy">
  <figcaption>The water was in the plastic all along; the nozzle is where it turns to steam.</figcaption>
</figure>

The signs are both audible and visible. Bambu lists them as **popping sounds from the nozzle, bubbles during extrusion, more stringing, rough surfaces, holes, and reduced layer adhesion**. The last one matters most and shows least: a part can look acceptable and still break between its layers sooner than it should.

## Question Two: When to Dry, and How

Drying drives the water back out with gentle, sustained heat, well below printing temperature and below the point where the spool's plastic would soften.

### When to Dry

Bambu recommends drying before printing in five cases:

- The spool has been **open to the air for a long time**, especially in a humid room.
- You **can't be sure** it was kept sealed, or whether its desiccant was still working.
- The print shows the **signs above**: popping, bubbles, stringing, rough surfaces, holes, weak layers.
- The part has **high demands** on appearance, dimensional accuracy or strength.
- The filament is one that absorbs water readily, such as **TPU, PETG, PC, or nylon blends**.

Bambu's table also sorts its filaments by how much it matters. For PLA, PETG, ABS and ASA, drying before use is *recommended*; for TPU, PC and the nylon composites it's *required*. TPU, which takes up about two and a half times as much water as PLA, is the one to dry even when it seems fine.

### Three Ways to Dry

Bambu's guide gives three methods, and which ones are open to you depends on the printer.

<figure>
  <img src="/images/printing/drying_and_storage/settings.svg" alt="Bambu's drying settings for its own filaments, on a scale from 40 to 110 degrees Celsius. Convection oven, then an enclosed printer's heatbed for 12 hours: PLA Basic 50 degrees for 8 hours, bed 60 to 70. PETG 60 to 65 for 8 hours, bed 75 to 85. TPU 95A HF 70 for 8 hours, bed 80 to 90. ABS and ASA 75 to 85 for 8 hours, bed 90 to 100. PC the same. PA6-CF and PAHT-CF 75 to 85 for 8 to 12 hours, bed 90 to 100. Dashed lines mark the AMS 2 Pro's 65 degree maximum and the 70 and 90 degree ratings of low- and high-temperature spools." width="900" loading="lazy">
  <figcaption>The hotter the plastic prints, the hotter it dries. The dashed lines are the limits that rule out a method or a spool.</figcaption>
</figure>

- **A convection oven** heats the spool evenly with moving air, and it's the reference method: 50 °C for 8 hours for PLA, 60 to 65 °C for PETG, 70 °C for TPU. The datasheets rule out a microwave or a kitchen oven, which can damage the filament.
- **The heatbed of an enclosed printer.** With the bed lowered, the spool sits on it inside a cover (its cardboard box will do) for 12 hours, at a higher setting than an oven, and Bambu says to flip the spool every 6 hours, with gloves on, so it heats evenly. This works **only on an enclosed printer**: Bambu's guide names the A1 mini, A1, A2L and P1P as open-frame printers that can't dry filament this way. An enclosed printer such as the P2S can.
- **A drying AMS.** Bambu's AMS 2 Pro and AMS HT are filament feeders that also dry. The AMS 2 Pro reaches **65 °C at most**, enough for PLA and PETG; Bambu marks it as possibly not drying ABS, ASA, TPU or PC fully.

Two limits apply whatever the method. The **spool** must survive the heat: Bambu rates its low-temperature spools to 70 °C and its high-temperature spools to 90 °C, and some third-party or printed spools deform sooner. And **mixed loads** need care: drying ABS at 80 °C beside a spool of PLA or TPU can soften the PLA or TPU, so Bambu says to take low-temperature filaments out first.

After drying, let the spool cool for 5 to 10 minutes until it's no longer hot to the touch, then seal it away at once. Bambu's advice is to use a dried spool soon: left out, it starts absorbing water again.

## Question Three: Keeping It Dry

Drying fixes a wet spool; storage is what keeps the next one from getting wet. The Bambu datasheets give the same condition for every filament covered in [Filament Materials](/printing/filament_materials/): **below 20 percent relative humidity, sealed, with desiccant**, during printing as well as between prints.

In practice that's an airtight box or bag with desiccant inside: silica gel, which absorbs water until it's saturated and then has to be dried or replaced. A small hygrometer in the box shows whether it's actually below 20 percent, which is the only way to know the desiccant is still working. Bambu's own advice is the same: if you can't confirm the desiccant is still effective, assume the spool needs drying.

## Where You Might Have Seen This

The small "Do not eat" sachets in a new pair of shoes or a box of electronics are silica gel desiccant, doing the same job as the desiccant in a filament box: soaking up the water in a sealed space before it can get into what's being protected.

## Practice

Four questions on wet filament.

::::question[1. The Popping Spool]{collapsed}
A PETG print starts with faint popping from the nozzle, and the walls come out rough with a few pinholes. The settings worked last month with the same spool. What's the likely cause?

:::tip[Solution]{collapsed}
**The spool has absorbed water.** Popping, bubbles, rough surfaces and holes are Bambu's listed signs of wet filament: water in the plastic flashes to steam in the hot nozzle. Dry it (60 to 65 °C for 8 hours in a convection oven) before blaming the settings.
:::
::::

::::question[2. Drying on an A1 mini]{collapsed}
Can a spool of TPU be dried by lowering the A1 mini's bed and setting it to 85 °C?

:::tip[Solution]{collapsed}
**No.** Bambu's guide says heatbed drying works only on enclosed printers, and names the A1 mini as open-frame: the heat escapes instead of building up around the spool. Use a convection oven (70 °C for 8 hours for TPU 95A HF) or an enclosed printer's bed.
:::
::::

::::question[3. Two Spools at Once]{collapsed}
You want to dry a spool of ABS at 80 °C, and there's a half-used spool of PLA that could go in with it. Should it?

:::tip[Solution]{collapsed}
**No.** 80 °C is well above where PLA softens (its heat deflection temperature is 54 °C), so the PLA could deform on the spool. Dry it separately at 50 °C. Check the spools too: a low-temperature spool is rated only to 70 °C.
:::
::::

::::question[4. The Box That Stopped Working]{collapsed}
A filament box with a hygrometer reads 45 percent humidity. The desiccant inside was fresh three months ago. What does the reading say?

:::tip[Solution]{collapsed}
**The desiccant is saturated** (or the box leaks), so the spools inside are absorbing water. The target is under 20 percent. Dry or replace the desiccant, and dry the spools before any print where strength or finish matters.
:::
::::

## Quick Recap

:::recap
- **What water does**
  Absorbed water turns to steam in the hot nozzle, expanding the melt and making the extrusion unstable.
- **The signs**
  Popping, bubbles, more stringing, rough surfaces, holes, and weaker layer bonds.
- **When to dry**
  After long exposure, when unsure, when the signs appear, for demanding parts, and always for TPU, PC and nylon blends.
- **How to dry**
  A convection oven (PLA 50 °C, PETG 60 to 65 °C, TPU 70 °C, 8 hours); an enclosed printer's bed for 12 hours, never an open-frame printer like the A1 mini; or a drying AMS within its limit (65 °C for the AMS 2 Pro). Mind the spool's rating and never dry PLA beside a hotter filament.
- **Storage**
  Sealed, with desiccant, below 20 percent humidity; a hygrometer shows whether the desiccant still works.
:::

::flashcards

## What's Next

Some plastics need an enclosed printer for printing, not just drying. **[Engineering Filaments](/printing/engineering_filaments/)** covers ABS, ASA, PC and nylon: why they warp on an open printer, and what they give in return.

## Further Reading

**Official Documentation**

- [Bambu Lab: Filament Drying Recommendations](https://wiki.bambulab.com/en/filament-acc/filament/dry-filament) — the signs of wet filament, the three drying methods, and the full drying table
- [Bambu Lab: Filament Guide](https://wiki.bambulab.com/en/general/filament-guide-material-table) — storage conditions and which printers suit which filaments

**Related Articles**

- [Filament Materials](/printing/filament_materials/) — how much water PLA, PETG and TPU absorb, from their datasheets
- [How FDM Printing Works](/printing/how_fdm_printing_works/) — why layer bonding decides a part's strength
