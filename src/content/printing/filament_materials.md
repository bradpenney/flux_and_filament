---
date: "2026-12-22 15:00"
title: "Filament Materials: PLA, PETG, and TPU Compared"
description: "PLA, PETG and TPU from their datasheets: the heat a part survives, how stiff it is, how much water the spool drinks, and which one fits which job."
heading: "Filament Materials"
level: Beginner
section: printing
deck:
  file: /downloads/printing/filament_materials.apkg
  cards: 15
  blurb: "PLA, PETG and TPU through three datasheet questions: heat in the printer and in use, stiffness and toughness, and moisture, then a two-question way to choose."
  detail: "12 concept cards and 3 practice problems. They join your *Flux & Filament* deck under *3D Printing*, in *Printing Basics*, beside the cards from any other article you've added."
---

:::about
The second article in **Printing Basics**. It builds on [How FDM Printing Works](/printing/how_fdm_printing_works/); the numbers come from Bambu Lab's datasheets and Bambu Studio's profiles for the A1 mini.
:::

PLA is the stiffest of the three common printing plastics, close to the strongest, and the easiest to print. A PLA phone mount works perfectly on a desk for years. Clip the same mount to a car's dashboard, and on the first hot afternoon it can sag out of shape. In a 2018 Arizona study, dashboards in cars parked in the sun averaged 69 °C after an hour, and Bambu's PLA datasheet puts the point where PLA softens under load at 54 °C.

Every filament comes with a datasheet, and three of its questions decide what a plastic is good for:

1. **Heat.** How hot does it have to be to print, and how hot can the finished part get before it gives up?
2. **Stiffness.** How far does a part bend under a load, and does it spring back or break?
3. **Moisture.** How much water does the spool pull out of the air, and what does that do to a print?

This article answers each one for PLA, PETG and TPU, using Bambu's datasheets for its PLA Basic, PETG HF and TPU 95A HF, then turns the answers into a two-question way to choose. The phone mount gets its answer in the first section.

**PLA** (polylactic acid) is the default plastic of desktop printing. **PETG** (polyethylene terephthalate glycol-modified) is PET, the plastic of most clear drink bottles, with glycol added to its recipe. **TPU** (thermoplastic polyurethane) is rubbery: it flexes and springs back.

## Question One: Heat

Heat comes into a plastic's life twice: once in the printer, where it has to melt and bond, and again in use, where it has to stay solid.

<figure>
  <img src="/images/printing/filament_materials/temperatures.svg" alt="A temperature scale from 0 to 270 degrees Celsius with a row per plastic. PLA Basic prints at 190 to 230 degrees (Bambu Studio uses 220) on a 65 degree plate and softens at 54 to 57. PETG HF prints at 230 to 260 (240) on a 70 degree plate and softens at 62 to 70. TPU 95A HF prints at 220 to 240 (230) on a 30 degree plate and is flexible already. A red line at 69 degrees marks the average car dashboard after an hour in the sun in an Arizona study." width="760" loading="lazy">
  <figcaption>Printing happens far to the right; a part's life happens at the left. PLA's softening range sits below a hot dashboard, PETG's straddles it.</figcaption>
</figure>

### In the Printer

The right-hand bars are the nozzle temperatures each datasheet recommends, and the tick on each bar is the one Bambu Studio's A1 mini profile actually uses. PLA prints coolest, at 220 °C; PETG needs 240 °C, and TPU sits between them at 230 °C. The plate temperatures differ more, because the plate's job is to keep the first layer soft enough to grip: 65 °C for PLA and 70 °C for PETG on a textured plate, but only 30 °C for TPU.

These are starting points, not fixed values. Each datasheet gives a range because colours, brands and print speeds differ, and the nozzle temperature trades against the bond between layers (the third idea in [How FDM Printing Works](/printing/how_fdm_printing_works/)): hotter plastic stays fluid longer, which helps layers fuse and also lets it ooze.

### In Use

The left side of the chart is where the finished part lives, and the datasheets measure it in three ways:

- **Glass transition temperature** is where a rigid plastic starts to turn rubbery: 60 °C for PLA and 66 °C for PETG.
- **Heat deflection temperature** (HDT) is where a standard test bar, carrying a set bending load, sags by a set amount. Under the heavier of two standard loads it's 54 °C for PLA and 62 °C for PETG.
- **Vicat softening temperature** is where a blunt needle pressed into the plastic sinks in a set depth: 57 °C for PLA and 70 °C for PETG.

The three are measured differently, but they agree on the important thing. A rigid PLA part starts to give up somewhere in the mid-50s Celsius, and PETG holds out about 8 to 13 degrees longer. TPU has none of these numbers on its datasheet, because it's already flexible at room temperature; there is no stiffness to lose.

That's the phone mount answered. A dashboard at 69 °C is well past PLA's 54 to 57 °C, so a PLA mount can slump; PETG, at 62 to 70 °C, is right on the edge. The Arizona figure is a hot extreme, but the margin is thin either way. Parts that live with real heat, in a car interior or an engine bay, belong to higher-temperature plastics such as ASA (acrylonitrile styrene acrylate) and polycarbonate, which are beyond these basics; [Engineering Filaments](/printing/engineering_filaments/) covers them.

## Question Two: Stiffness

Heat decides where a part can live. The second question is how it behaves there, under a load: how far it bends, and whether it comes back.

<figure>
  <img src="/images/printing/filament_materials/bending.svg" alt="Three printed strips, 80 by 10 by 2 mm, clamped at one end with a small weight hung on the tip, bends drawn six times larger than life. The PLA strip's tip drops 5.0 mm (stiffness 2,580 MPa), the PETG strip's 7.1 mm (1,810 MPa), and the TPU strip folds straight over (9.8 MPa)." width="760" loading="lazy">
  <figcaption>The same strip, the same weight. Stiffness is the datasheet's Young's modulus; the PLA and PETG bends are calculated from it.</figcaption>
</figure>

A plastic's stiffness is its **Young's modulus**: how much stress it takes to stretch it by a given fraction, in megapascals (MPa). Bambu measures it on flat-printed bars: 2,580 MPa for PLA, 1,810 MPa for PETG, and 9.8 MPa for TPU. Put the numbers in the standard formula for a strip clamped at one end, and an 80 mm strip of PLA, 10 mm wide and 2 mm thick, dips 5.0 mm with about 50 g hung on its tip. The same strip in PETG dips 7.1 mm, 1.4 times as far, which is exactly the ratio of the two moduli. TPU is about 260 times less stiff than PLA, which puts it far outside what the formula can describe: it simply folds over.

Stiffness isn't toughness, and the datasheets measure toughness separately. The **impact strength** test (ISO 179) breaks a small bar with a swinging pendulum and records the energy it absorbed, in kilojoules per square metre (kJ/m²). Here the two rigid plastics are closer than their reputations. On a plain bar PETG HF absorbs 31.5 kJ/m² to PLA Basic's 26.6; with a notch cut into the bar first, which is how a crack starts in real life, PLA absorbs 7.9 to PETG's 6.2. On Bambu's own numbers, neither is clearly the tougher. TPU is in another class: 123 kJ/m², and it stretches more than 650 percent before it breaks. It's the plastic for straps and bumpers, and its name's **95A** is its hardness on the Shore A scale used for rubbers, which runs to 100.

TPU is also the slowest to print. Bambu Studio limits each filament's **maximum volumetric speed**, the volume of plastic the hotend can melt each second: 21 cubic millimetres per second (mm³/s) for PLA, 18 for PETG, and 12 for TPU. With [the article's 0.42 × 0.2 mm line](/printing/how_fdm_printing_works/#a-millimetre-of-filament-is-a-long-line), that caps the nozzle's speed at about 280 mm/s for PLA and 160 mm/s for TPU.

## Question Three: Moisture

The first two questions are about the finished part. The third is about the spool before it's printed, and it's the one that most often explains a print that worked last month and fails today.

<figure>
  <img src="/images/printing/filament_materials/moisture.svg" alt="Three 1 kg spools with drops of water beside them, one drop per gram. PLA Basic absorbs 4.3 grams (0.43 percent) when saturated at 25 degrees and 55 percent humidity and is dried at 50 degrees for 8 hours; PETG HF 4.0 grams (0.40 percent), dried at 65 degrees for 8 hours; TPU 95A HF 10.8 grams (1.08 percent), dried at 70 degrees for 8 hours." width="760" loading="lazy">
  <figcaption>Left out in ordinary room air, a spool soaks up water until it's saturated. TPU takes up about two and a half times as much as the others.</figcaption>
</figure>

All three plastics are **hygroscopic**: they absorb water from the air. Each datasheet gives the saturated water absorption at 25 °C and 55 percent humidity, an ordinary indoor day. For a 1 kg spool that's 4.3 g of water in PLA, 4.0 g in PETG, and 10.8 g in TPU. The hotend is far above water's 100 °C boiling point, so that water flashes to steam inside the melt, and the bursts show up as rough, bubbly lines and fine strings between parts.

The fix is to dry the spool and store it dry. Bambu's datasheets give drying settings of 50 °C for 8 hours for PLA, 65 °C for PETG and 70 °C for TPU, in an oven with even, forced-air heat (the sheets rule out a microwave or a kitchen oven, which can damage the filament). Each sheet asks for storage below 20 percent humidity, which in practice means a sealed box or bag with desiccant. Notice that PLA's drying temperature is below its 54 °C softening point: drying any plastic hotter than it can take ruins it. [Drying and Storing Filament](/printing/drying_and_storage/) covers the signs, the methods and storage in detail.

## Choosing a Plastic

Two of the three questions turn straight into a choice, and the third applies to whichever plastic is chosen.

<figure>
  <img src="/images/printing/filament_materials/choose.svg" alt="A decision chart. First question: does the part need to flex, such as a strap, a bumper or a phone case? Yes leads to TPU, flexible and tough. No leads to the second question: will it get hotter than about 50 degrees, such as in a car, near a motor or in a sunny window? Yes leads to PETG, which softens near 62 degrees. No leads to PLA, the stiffest and easiest." width="760" loading="lazy">
  <figcaption>For these three plastics, two questions settle it. Anything hotter than PETG can take needs an enclosed printer and a different plastic.</figcaption>
</figure>

If the part needs to flex, it's TPU. If not, the question is heat: anything that will sit above about 50 °C, comfortably below PLA's 54 °C, is PETG. Everything else is PLA, which is also the easiest of the three to print well and the one UL Research Institutes' guidance recommends where possible: it ranks ABS (acrylonitrile butadiene styrene), another common filament, as the highest-emitting of the common types, then nylon, then PLA.

The questions give a default, and the job can overrule it. A part that will be bent and released over and over, like a clip, may want PETG's lower stiffness even at room temperature, and a print that has to be stiff above 50 °C may need a thicker PETG design to match what PLA would do cool.

## Where You Might Have Seen This

A plastic ruler shows all three questions at once. Flex it gently and it springs back: stiffness. Bend it too far and it snaps without warning, the way PLA does. Leave it on a sunny car dashboard and it can come back warped. A rubber eraser is the TPU of the desk drawer: so soft it bends at a touch, and very hard to break.

## Practice

These use the article's numbers: the datasheets' temperatures and moduli, Bambu Studio's volumetric speeds, and the 0.42 × 0.2 mm line from [How FDM Printing Works](/printing/how_fdm_printing_works/), whose cross-section is about 0.0754 mm².

::::question[1. The Dashboard Clip]{collapsed}
A cable clip will live on a car's dashboard. Using the Arizona study's 69 °C, which of PLA and PETG would you print it in, and would you trust either?

:::tip[Solution]{collapsed}
**PETG**, but without much margin. 69 °C is 12 to 15 degrees past where PLA softens (54 to 57 °C), so a PLA clip is likely to sag. PETG softens from 62 °C (heat deflection) to 70 °C (Vicat), so a hot afternoon puts it right at its limit. In a cooler climate, or a car parked in shade, PETG is a reasonable choice; for a car that bakes in the sun, the part needs a higher-temperature plastic, such as the ASA mentioned in the article.
:::
::::

::::question[2. Faster Than the Hotend]{collapsed}
Bambu Studio caps PLA at 21 mm³/s and TPU at 12 mm³/s. How fast can the nozzle draw a 0.42 × 0.2 mm line in each before it hits that cap?

:::tip[Solution]{collapsed}
Volume per second ÷ volume per millimetre of line = speed. For PLA: 21 ÷ 0.0754 ≈ **280 mm/s**. For TPU: 12 ÷ 0.0754 ≈ **160 mm/s**. The slicer slows any move that would need more plastic than that, which is why TPU prints take longer even with the same settings.
:::
::::

::::question[3. How Much Stiffer?]{collapsed}
The same strip bends 5.0 mm in PLA and 7.1 mm in PETG. Show that the ratio comes from the moduli alone.

:::tip[Solution]{collapsed}
The cantilever formula puts the modulus E alone in the denominator: everything else (load, length, width, thickness) is the same for both strips. So the ratio of the bends is the inverse ratio of the moduli: 2,580 ÷ 1,810 ≈ **1.43**, and 7.07 ÷ 4.96 ≈ 1.43. A strip with 1.43 times the stiffness bends 1.43 times less.
:::
::::

::::question[4. The Damp Spool]{collapsed}
A TPU spool with 250 g left has been sitting out in ordinary room air for weeks. About how much water might it hold, and what should happen before the next print?

:::tip[Solution]{collapsed}
Saturated TPU holds 1.08 percent of its mass in water, so 250 g × 0.0108 ≈ **2.7 g**. Dry it first: Bambu's datasheet gives 70 °C for 8 hours in a forced-air oven, then store it sealed with desiccant, below 20 percent humidity.
:::
::::

::::question[5. Which Plastic?]{collapsed}
Pick a plastic for each: a desk organizer; a door-stop bumper; a bracket that holds a small fan near a bench power supply that runs warm, about 40 °C.

:::tip[Solution]{collapsed}
The **desk organizer** doesn't flex and stays at room temperature: **PLA**. The **bumper** has to absorb knocks and spring back: **TPU**. The **bracket** at 40 °C is below the 50 °C line, so **PLA** is fine, and it's the stiffest of the three; PETG would also work, with margin to spare if the supply runs hotter than expected.
:::
::::

## Quick Recap

:::recap
- **Three questions on every datasheet**
  Heat, stiffness and moisture decide what a plastic is good for.
- **PLA softens in the mid-50s °C**
  Heat deflection 54 °C, Vicat 57 °C: fine indoors, not on a sunny dashboard.
- **PETG holds out longer**
  62 to 70 °C before it softens, but less stiff than PLA, and not clearly tougher.
- **TPU flexes and springs back**
  About 260 times less stiff than PLA; print it slowly, capped at 12 mm³/s.
- **Every spool drinks water**
  4 g per kilogram for PLA and PETG, nearly 11 g for TPU. Dry it, store it sealed.
- **Two questions choose**
  Flex? TPU. Above about 50 °C? PETG. Otherwise PLA.
:::

::flashcards

## What's Next

Choosing the plastic picks a profile in the slicer. **[Slicing](/printing/slicing/)** looks at what the slicer does with it: how a 3D model becomes walls, infill, supports and G-code.

## Further Reading

**Datasheets and Profiles**

- [Bambu PLA Basic Technical Data Sheet](https://cdn.shopify.com/s/files/1/0584/7236/6216/files/Bambu_PLA_Basic_Technical_Data_Sheet_bf3411ce-be39-4db7-9669-1b4671d2196b.pdf?v=1734060943) — heat deflection, Vicat, modulus, water absorption, drying
- [Bambu PETG HF Technical Data Sheet](https://cdn.shopify.com/s/files/1/0584/7236/6216/files/Bambu_PETG_HF_Technical_Data_Sheet.pdf) — the same tests for PETG, and its impact strength
- [Bambu TPU 95A HF Technical Data Sheet](https://cdn.shopify.com/s/files/1/0584/7236/6216/files/Bambu_TPU_95A_HF_Technical_Data_Sheet.pdf) — stretch, impact strength and drying for the flexible one
- [Bambu Studio's filament profiles](https://github.com/bambulab/BambuStudio/tree/9d78c04efd9d0bb9354c1b7ee547a291c5d9f50e/resources/profiles/BBL/filament) — the nozzle, plate and volumetric-speed settings the slicer uses, per printer

**Heat and Safety**

- [Study: Hot cars can hit deadly temperatures in as little as one hour — ASU News](https://news.asu.edu/20180516-discoveries-asu-study-hot-cars-can-hit-deadly-temperatures-within-one-hour) — the dashboard, steering-wheel and cabin temperatures
- [3D Printer Safety: 10 Ways to Promote Healthy Indoor Air Quality — UL Chemical Insights](https://chemicalinsights.ul.org/wp-content/uploads/2026/04/3DP_Handout_Top_10_082724.pdf) — which filaments emit more, and how to ventilate

**Related Articles**

- [Drying and Storing Filament](/printing/drying_and_storage/) — wet spools, drying settings by method, and storage
- [Engineering Filaments](/printing/engineering_filaments/) — ABS, ASA, PC and nylon, for parts these three can't serve
- [How FDM Printing Works](/printing/how_fdm_printing_works/) — the line, the layer, and why layers bond less well than lines
- [Slicing](/printing/slicing/) — where the volumetric speed limits show up in a print's settings
