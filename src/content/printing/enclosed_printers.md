---
date: "2026-12-23 18:00"
title: "Enclosed Printers: Heat, Airflow and Filters in a Closed Chamber"
description: "What an enclosure does to the air around a print, when to open the door for PLA and PETG, how the P2S moves its air, and what its carbon filter can't do."
heading: "Enclosed Printers"
level: Beginner
section: printing
deck:
  file: /downloads/printing/enclosed_printers.apkg
  cards: 12
  blurb: "What an enclosure does to PLA and PETG, when to open the door, how the P2S moves its air, and its carbon filter."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *3D Printing*, in *Materials and Fixes*, beside the cards from any other article you've added."
---

:::about
Follows [Engineering Filaments](/printing/engineering_filaments/#question-two-why-they-need-an-enclosure), which covers why ABS, ASA, PC and nylon need a warm chamber. This article is about living with the chamber for everything else too. The examples use a Bambu Lab P2S, with facts from Bambu's wiki for it.
:::

An enclosed printer's walls trap the heat that the bed and nozzle give off. [Engineering Filaments](/printing/engineering_filaments/#what-the-enclosure-changes) explains why that's the point for ABS: a chamber at 45 to 60 °C keeps a part from warping as it cools. But most printing is still PLA and PETG, and for those the same trapped heat can soften the filament before it reaches the nozzle. Owning an enclosed printer means managing its air for each plastic: holding the heat in for some, letting it out for others, and deciding what happens to the fumes.

Three questions cover it:

1. **What does the enclosure do to PLA and PETG?** It can make the chamber warm enough to soften them in the extruder, so the door sometimes needs to open.
2. **Where does the air go?** The P2S either draws cool outside air through the chamber or closes off and recirculates its warm air.
3. **What does the filter catch?** Its carbon filter cleans the recirculating air, but it doesn't replace ventilation.

## Question One: What Does the Enclosure Do to PLA and PETG?

Bambu's filament guide sorts plastics by printer. ABS, ASA, PC and nylon need an enclosed printer; PLA, PETG and TPU are "not prone to warping" and can print on either kind. PETG gets a note: an enclosure is recommended for it as well, to keep a cold room from weakening the bond between its layers.

The trouble is that a chamber can get warm enough to matter. The guide explains it with each filament's **softening temperature**, where the plastic begins to soften and deform. If the filament softens in the extruder, the gears flatten it instead of pushing it, and it jams: the in-extruder clog in [Troubleshooting Prints](/printing/troubleshooting/#question-three-where-along-the-path). PLA, PVA and TPU soften below 60 °C, and PETG at 60 to 80 °C. Those ranges overlap the temperatures a closed chamber can reach.

<figure>
  <img src="/images/printing/enclosed_printers/softening.svg" alt="A temperature scale from 20 to 90 degrees Celsius. The chamber temperature Bambu gives for ABS, ASA and PC, 45 to 60 degrees, overlaps the range where PLA, PVA and TPU soften, below 60 degrees; PETG softens at 60 to 80. Bambu's advice: for PLA with the bed above 45 degrees, or PETG above 60, open the door or remove the top glass." width="900" loading="lazy">
  <figcaption>The warm chamber that ABS needs is in the range where PLA starts to soften.</figcaption>
</figure>

Bambu's rule follows from that. For PLA, PVA and TPU, when the bed is set above 45 °C, it recommends opening the front door, lifting off the top glass cover, or both; for PETG, the same when the bed is above 60 °C. The warmer the room, the more it matters, since the chamber starts from the room's temperature.

That threshold is easy to cross by accident. The P2S ships with a textured PEI plate, and Bambu's table gives PLA a bed of 45 to 65 °C on it; only the cool plate runs PLA at 35 to 45 °C. On the plate the printer comes with, a PLA print is usually at or over the line.

## Question Two: Where Does the Air Go?

A closed box needs a way to move its air, and the two common answers differ. Bambu's earlier P1S uses an exhaust fan that pushes warm air out of the chamber. The P2S has no exhaust fan; instead, Bambu's wiki describes an **adaptive airflow system**, a fan unit that can either draw outside air in or close off, working with an air filter at the rear right. The printer switches between two modes according to the filament.

<figure>
  <img src="/images/printing/enclosed_printers/airflow.svg" alt="Two schematic top views of a P2S. In cooling mode, for PLA and PETG, the intake unit draws outside air into the chamber, across the bed, and the warm air leaves through the rear vents. In heating mode, for ABS, ASA, PC and nylon, the intake is closed and the chamber air circulates through the activated-carbon filter at the rear right and back, while the bed and hotend warm it." width="900" loading="lazy">
  <figcaption>The same fan unit either brings outside air in or shuts it out. A schematic: the filter's place at the rear right is Bambu's; the intake's is simplified.</figcaption>
</figure>

- **Cooling mode** — for PLA and other low-temperature filaments. The unit draws cool outside air into the chamber, and the warm air leaves through the vents in the back panel and the gaps at the purge wiper. The wiki says this keeps the hotend from clogging through overheating, and helps each layer set quickly.
- **Heating mode** — for high-temperature materials. The intake closes, and the chamber air circulates through the filter and back. The P2S has no chamber heater: the bed and hotend warm the air, and the closed loop keeps it warm.

Cooling mode is what changes Bambu's door rule on this printer. The P2S FAQ says drawing outside air in cools the chamber better than an exhaust fan does, and allows PLA and PETG to print without opening the cover when the room is below 30 °C. Bambu's recommended room for the P2S is 10 to 30 °C, below 85 percent humidity, so in a room it's meant for, the door can usually stay shut. In a hot room, or on a printer without an intake, the general rule from Question One still applies. A chamber temperature sensor inside the front door reports the chamber temperature on the screen.

## Question Three: What Does the Filter Catch?

In heating mode, the air that circulates is the air the plastic is printing into. The P2S FAQ says its filter is **activated carbon**, which "can effectively filter VOCs (volatile organic compounds) and particles generated during printing", and gives the reasoning for the design: high-temperature filaments such as ABS are the ones more likely to give off toxic gases, so they're the ones that get the filtered loop.

The filter is a consumable. Bambu's replacement guide says to change it after about 1,440 hours of printing, or sooner if it's badly dirty. At three hours of printing a day, that's 480 days, a little over a year and three months.

A filter cleans the air inside the box, but the box still opens. [Engineering Filaments](/printing/engineering_filaments/#question-three-what-else-they-ask) quotes UL Research Institutes' guidance for the plastics that emit the most: good ventilation or local exhaust, and the printer away from where people spend time. Bambu treats exhaust as an option on top of the filter. For "users with strict exhaust requirements", it sells an external exhaust fan kit for the P2S that vents the chamber through a 100 mm duct, and adds a "Purify Air After Printing" setting that runs the exhaust after an ABS or nylon print to clear the chamber before the door opens.

The practical upshot for engineering filaments: print with the door shut so the filter does its work, keep the room ventilated, and give the chamber time to clear before opening it.

## Where You Might Have Seen This

A car's ventilation has the same two settings. Fresh air draws outside air through the cabin and out; recirculate closes the intake and runs the cabin air through the filter again, keeping it warm in winter and keeping outside fumes out. The P2S's two modes make the same trade between cooling and keeping heat and air in.

## Practice

Four questions on chambers, air and filters.

::::question[1. Jammed on the Default Plate]{collapsed}
A long PLA print on a P2S's textured PEI plate, bed at 55 °C, jams partway through in a 32 °C summer workshop. The filament at the gears is flattened. What happened, and what would have prevented it?

:::tip[Solution]{collapsed}
**The chamber got warm enough to soften the PLA in the extruder.** The room is above the 30 °C that the P2S's cooling mode is rated to handle with the door shut, and the bed is above Bambu's 45 °C threshold for PLA. Open the front door or lift off the top glass, or print in a cooler room.
:::
::::

::::question[2. Which Mode?]{collapsed}
Which airflow mode does the P2S use for PETG, and which for ASA? What does each do with the intake?

:::tip[Solution]{collapsed}
**PETG: cooling mode**, intake open, drawing outside air through the chamber and out the back. **ASA: heating mode**, intake closed, chamber air recirculating through the carbon filter while the bed and hotend keep it warm.
:::
::::

::::question[3. Filter Life]{collapsed}
A printer runs about 10 hours a week. Roughly how long until the P2S's carbon filter is due, by Bambu's guide?

:::tip[Solution]{collapsed}
1,440 hours ÷ 10 hours a week = **144 weeks, about two and three-quarter years**. Change it sooner if it's badly dirty.
:::
::::

::::question[4. The Filter Is Enough?]{collapsed}
Someone plans to print ABS on a P2S in a small bedroom, since the printer has a carbon filter. What's missing from that plan?

:::tip[Solution]{collapsed}
**Ventilation and distance.** The filter cleans the recirculating air, but UL's guidance for ABS, the highest emitter of the common filaments, is good ventilation or local exhaust and keeping the printer away from where people spend time. Bambu sells an exhaust kit for users with strict exhaust requirements; a bedroom calls for exhaust, or a different room.
:::
::::

## Quick Recap

:::recap
- **Softening temperature**
  PLA, PVA, TPU soften below 60 °C; PETG at 60–80 °C. Soft filament jams in the extruder.
- **The door rule**
  Bambu: open the door or lift the top glass for PLA with the bed above 45 °C, PETG above 60 °C. More so in a warm room.
- **PETG and enclosures**
  Recommended, so a cold room doesn't weaken layer bonding.
- **Cooling mode (P2S)**
  Outside air drawn in, warm air out the back. PLA and PETG with the cover shut below 30 °C room temperature.
- **Heating mode (P2S)**
  Intake closed, air recirculated through the filter. No chamber heater: the bed and hotend warm it.
- **Carbon filter**
  Catches VOCs and particles. Replace after about 1,440 printing hours.
- **Not ventilation**
  The filter cleans the box's air; the room still needs ventilation or exhaust for ABS and nylon.
:::

::flashcards

## What's Next

The P2S Combo's other half is its AMS. **[Multi-Colour Printing with an AMS](/printing/ams_multicolour/)** explains how one nozzle prints four colours, where the flushed filament goes, and how to waste less of it.

## Further Reading

**Bambu Lab**

- [Bambu Lab Wiki: P2S Introduction](https://wiki.bambulab.com/en/p2s/manual/p2s-intro) — the adaptive airflow system, cooling and heating modes, and the air filter
- [Bambu Lab Wiki: P2S FAQ](https://wiki.bambulab.com/en/p2s/manual/p2s-faq) — why the P2S has no exhaust fan, the carbon filter, and the recommended room
- [Bambu Lab Wiki: Filament Guide](https://wiki.bambulab.com/en/general/filament-guide-material-table) — which printer each plastic needs, softening temperatures, and when to open the door
- [Bambu Lab Wiki: P2S Air Filter Replacement](https://wiki.bambulab.com/en/p2s/maintenance/replace-air-filter) — what the filter removes and when to change it
- [Bambu Lab Wiki: P2S External Exhaust Fan Kit](https://wiki.bambulab.com/en/p2s/manual/external-exhaust-fan-kit) — venting the chamber, and purifying the air after a print

**Related Articles**

- [Engineering Filaments](/printing/engineering_filaments/) — the plastics that need the warm chamber, and UL's ventilation guidance
- [Troubleshooting Prints](/printing/troubleshooting/) — the in-extruder jam, among other failures
- [Drying and Storing Filament](/printing/drying_and_storage/) — the other thing the air does to filament
