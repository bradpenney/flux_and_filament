---
date: "2026-12-23 08:00"
title: "Engineering Filaments: ABS, ASA, PC and Nylon Need an Enclosure"
description: "ABS, ASA, polycarbonate and nylon composites from their datasheets: the heat and weather they take, why they warp on an open printer, and their fumes."
heading: "Engineering Filaments: ABS, ASA, PC and Nylon"
level: Beginner
section: printing
deck:
  file: /downloads/printing/engineering_filaments.apkg
  cards: 12
  blurb: "ABS, ASA, PC and nylon composites: the heat they take, why they warp on an open printer, and what they ask."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *3D Printing*, in *Materials and Fixes*, beside the cards from any other article you've added."
---

:::about
Picks up where [Filament Materials](/printing/filament_materials/) stops: "anything hotter than PETG can take needs an enclosed printer and a different plastic." The numbers come from Bambu Lab's datasheets and wiki. The A1 mini used elsewhere on this site is an open-frame printer; these plastics are for an enclosed one, such as the P2S.
:::

Bambu Lab's own datasheet for its ABS is unusually frank about it. ABS, it says, is known for heat resistance, ultraviolet (UV) resistance and water resistance; "however, the disadvantage is that it warps easily and stinks when printing." That sentence sums up the whole family Bambu calls engineering materials: ABS, ASA, polycarbonate (PC) and nylon (PA, polyamide), alone or filled with carbon or glass fibre. They do more than PLA and PETG, and they ask more of the printer and the room.

Three questions cover them:

1. **What do they give?** Heat resistance well past PETG, and for ASA, weather resistance.
2. **Why do they need an enclosure?** They shrink as they cool, and cool air makes a printed part warp.
3. **What else do they ask?** Fresh air, drying, and for the fibre-filled ones, a hardened nozzle.

## Question One: What They Give

The main reason to leave PLA and PETG behind is heat. [Filament Materials](/printing/filament_materials/#in-use) used two datasheet measures of where a rigid plastic gives up: the heat deflection temperature (HDT), where a loaded test bar sags, and the Vicat softening temperature, where a blunt needle sinks in. The same two numbers, from Bambu's datasheets, place the engineering plastics well to the right.

<figure>
  <img src="/images/printing/engineering_filaments/heat.svg" alt="Softening ranges from Bambu's datasheets, each from heat deflection temperature under the 1.8 megapascal load to Vicat softening temperature. PLA Basic 54 to 57 degrees Celsius, PETG HF 62 to 70, ABS 84 to 94, ASA 92 to 106, PC 117 to 119. A dashed line at 69 degrees marks a car dashboard in the sun: PLA and PETG sit at or below it, ABS, ASA and PC well above." width="900" loading="lazy">
  <figcaption>The phone mount that slumped in PLA has 15 to 50 degrees to spare in these.</figcaption>
</figure>

Each one has a reason to choose it:

- **ABS** (acrylonitrile butadiene styrene) softens at 84 to 94 °C, about 25 degrees above PETG, and is tough: it takes a knock rather than snapping. It's the general-purpose member of the family.
- **ASA** (acrylonitrile styrene acrylate) is close to ABS in printing and a little better in heat (92 to 106 °C), and Bambu's datasheet adds "exceptional UV, weather, mechanical, and thermal resistance." It's the one for parts that live outdoors.
- **PC** (polycarbonate) holds out longest of the three, to 117 to 119 °C, and Bambu's wiki rates it highest of them for heat, impact and tensile strength.
- **Nylon composites** such as PA6-CF (nylon 6 with carbon fibre) go further still: Bambu gives PA6-CF a heat deflection temperature of 186 °C under the lighter of the two standard loads, and the best bonding between layers of the fibre-filled filaments it compares, about twice that of ABS in impact tests across the layers.

## Question Two: Why They Need an Enclosure

Bambu's compatibility table is blunt: for ABS, ASA, PC and the nylon composites, an open-frame printer such as the A1 mini is **not recommended**, and an enclosed printer is. For PA6-CF and PPA-CF, its guide says outright that they're not compatible with the A1 series.

### Shrinking as They Cool

Every plastic shrinks as it cools; these shrink enough to fight the printer. Bambu's warping guide explains the mechanism: warping "appears due to the fast cooling of the printed layers which generates stress forces between the layers." A fresh layer is laid hot on one that has already cooled and shrunk, and as the new one shrinks in turn, it pulls on the part beneath it. Across a long, flat part those pulls add up, and the corners curl off the plate. Pulled hard enough, layers split apart.

<figure>
  <img src="/images/printing/engineering_filaments/enclosure.svg" alt="Two printers with a long flat ABS part. On the open frame, room-temperature air takes the heat out of each new layer fast; the layers shrink as they cool, and the stress lifts the part's corners off the plate. In the enclosure the air around the part stays at 45 to 60 degrees Celsius, the chamber temperature the ABS, ASA and PC datasheets give, so the layers cool slowly together and the part stays flat." width="900" loading="lazy">
  <figcaption>The enclosure doesn't stop the shrinking; it slows it, so the layers shrink together instead of fighting each other.</figcaption>
</figure>

### What the Enclosure Changes

An enclosed printer keeps the air around the part warm, so each layer cools slowly and the whole part shrinks more evenly. The ABS, ASA and PC datasheets each give a **chamber temperature of 45 to 60 °C**. On an open printer such as the A1, Bambu's guide notes, "the temperature around the model will be the same as your room temperature," and warping is common; below 20 °C, even PLA and PETG start to warp.

Some enclosed printers heat the chamber directly; Bambu names its H2 series and X1E. Others warm it with the bed: for its X1C and P1S, which have no chamber heater, Bambu suggests preheating the bed to its maximum for 15 minutes before printing in a cold room. Its other advice is aimed at the shrinking itself: keep infill at 50 percent or less and walls to six or fewer, and keep drafts away from the printer.

## Question Three: What Else They Ask

Beyond the enclosure, these plastics need three more things from the person printing them.

- **Fresh air.** The ABS datasheet's "stinks when printing" is the noticeable part of a real exposure. UL Research Institutes' guidance on 3D printer emissions says that of the common filaments, "ABS filaments typically have higher emissions, followed by Nylon, and then PLA." It recommends good ventilation or a local exhaust fan, keeping the printer away from where people spend time, and not watching it up close while it runs. Bambu's own advice for its engineering filaments is a well-ventilated room or an air filter or exhaust.
- **Drying.** Every one of these datasheets calls for drying before printing, at 80 °C for 8 hours in an oven, and storage below 20 percent humidity. For PC and the nylon composites, Bambu's table says drying is *required*. [Drying and Storing Filament](/printing/drying_and_storage/) covers how.
- **A hardened nozzle, for fibre.** Bambu's nozzle table marks a hardened steel nozzle as *required* for glass- and carbon-fibre-filled filaments such as ABS-GF and PA6-CF; plain ABS, ASA and PC don't need one. The fibres are abrasive and wear a softer nozzle out.

The printing temperatures rise too, as the table below shows. The plate needs glue for all three plain plastics, per the datasheets.

| Plastic | Nozzle | Bed | Chamber |
|---|---|---|---|
| ABS | 240–270 °C | 80–100 °C | 45–60 °C |
| ASA | 240–270 °C | 80–100 °C | 45–60 °C |
| PC | 260–280 °C | 90–110 °C | 45–60 °C |

## Choosing One

For most jobs, the answer is still the PLA-or-PETG choice from [Filament Materials](/printing/filament_materials/#choosing-a-plastic); these plastics are for the parts PETG can't serve. When a part will sit hotter than PETG's 62 to 70 °C, choose by what else it faces:

- **Outdoors, in sun and weather:** ASA.
- **Heat and knocks, indoors:** ABS.
- **The most heat and toughness of the three:** PC.
- **Stiffness and heat beyond all of them:** a nylon composite, with a hardened nozzle.

## Where You Might Have Seen This

LEGO bricks have been made mainly from ABS since 1963 ([Wikipedia, Acrylonitrile butadiene styrene](https://en.wikipedia.org/wiki/Acrylonitrile_butadiene_styrene)): it's the plastic that survives being stepped on. ASA's weather resistance puts it in outdoor products such as siding, outside parts of vehicles and outdoor furniture ([Wikipedia, Acrylonitrile styrene acrylate](https://en.wikipedia.org/wiki/Acrylonitrile_styrene_acrylate)).

## Practice

Four questions on choosing and printing these plastics.

::::question[1. The Mailbox Flag]{collapsed}
A replacement flag for a roadside mailbox will spend years in sun, rain and frost. PLA, PETG, ABS or ASA?

:::tip[Solution]{collapsed}
**ASA.** It's the one Bambu's datasheet describes as having exceptional UV and weather resistance, and it softens at 92 to 106 °C, so a dark part in summer sun is no risk. ABS handles the heat but not the sun as well; PLA and PETG soften too low for a part that can sit in the sun all day.
:::
::::

::::question[2. ABS on the A1 mini]{collapsed}
Someone prints a 150 mm ABS tray on an A1 mini in a 19 °C basement. The corners lift halfway through. What went wrong, and what's the fix?

:::tip[Solution]{collapsed}
**The printer is open-frame**, so the air around the part is the room's 19 °C. Each layer cools and shrinks fast, and the stress between layers lifts the corners. Bambu doesn't recommend ABS on an open printer; the fix is an enclosed printer, with the chamber at 45 to 60 °C. If the tray can live in PETG, that's the other answer.
:::
::::

::::question[3. Carbon Fibre Nylon]{collapsed}
A PA6-CF spool has just arrived for an enclosed printer. What should happen before the first print?

:::tip[Solution]{collapsed}
**Dry it, and fit a hardened steel nozzle.** Bambu's table says nylon composites must be dried (75 to 85 °C for 8 to 12 hours in a convection oven), and that carbon-fibre filaments require a hardened nozzle, because the fibres wear softer ones out.
:::
::::

::::question[4. The Spare Room]{collapsed}
Where should a printer running ABS sit: the home office, or a spare room with a window?

:::tip[Solution]{collapsed}
**The spare room, with the window open or an exhaust fan running, and the door closed.** UL's guidance ranks ABS highest in emissions of the common filaments, and recommends ventilation, keeping the printer away from where people spend time, and not hovering over it while it prints.
:::
::::

## Quick Recap

:::recap
- **The family**
  ABS, ASA, PC and nylon, alone or filled with carbon or glass fibre: Bambu's engineering materials.
- **What they give**
  Heat resistance well past PETG (ABS 84 to 94 °C, ASA 92 to 106 °C, PC 117 to 119 °C), weather and UV resistance for ASA, toughness for PC, stiffness and heat for nylon composites.
- **Why an enclosure**
  They shrink as they cool; in cool air, fast-cooling layers pull on each other and the part warps or splits. An enclosed chamber at 45 to 60 °C slows the cooling. Bambu doesn't recommend them on open-frame printers like the A1 mini.
- **What else**
  Ventilation (ABS emits more than nylon, nylon more than PLA), drying at 80 °C before printing, glue on the plate, and a hardened nozzle for fibre-filled filaments.
- **Choosing**
  PLA or PETG unless the part needs more. Then ASA outdoors, ABS for heat and knocks, PC for the most of both, nylon composites beyond that.
:::

::flashcards

## What's Next

The chamber these plastics need is the same one PLA and PETG print in. **[Enclosed Printers](/printing/enclosed_printers/)** covers when that warm air softens them, when to open the door, and what the P2S does with its air and fumes.

## Further Reading

**Datasheets and Official Documentation**

- [Bambu ABS Technical Data Sheet](https://cdn.shopify.com/s/files/1/0584/7236/6216/files/Bambu_ABS_Technical_Data_Sheet.pdf) — softening temperatures, print settings, drying, and the warping warning
- [Bambu ASA Technical Data Sheet](https://cdn.shopify.com/s/files/1/0584/7236/6216/files/Bambu_ASA_Technical_Data_Sheet.pdf) — UV and weather resistance, and the same settings
- [Bambu PC Technical Data Sheet](https://cdn.shopify.com/s/files/1/0584/7236/6216/files/Bambu_PC_Technical_Data_Sheet.pdf) — the highest softening temperatures of the three
- [Bambu Lab: Printed Model Warping](https://wiki.bambulab.com/en/knowledge-sharing/printed-model-warping) — why parts warp, and the fixes
- [Bambu Lab: Filament Guide](https://wiki.bambulab.com/en/general/filament-guide-material-table) — which printers, nozzles and feeders suit which filaments
- [3D Printer Safety: 10 Ways to Promote Healthy Indoor Air Quality — UL Chemical Insights](https://chemicalinsights.ul.org/wp-content/uploads/2026/04/3DP_Handout_Top_10_082724.pdf) — emissions by filament type, and ventilation

**Related Articles**

- [Filament Materials](/printing/filament_materials/) — PLA, PETG and TPU, and the heat measures used here
- [Drying and Storing Filament](/printing/drying_and_storage/) — drying settings, including these plastics
