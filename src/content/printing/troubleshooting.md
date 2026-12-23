---
date: "2026-12-23 08:45"
title: "Troubleshooting Prints: Working Back From What a Failure Looks Like"
description: "Spaghetti, stringing, under-extrusion, cracks between layers and clogs: what each looks like, the causes Bambu's print-quality pages list, and fixes."
heading: "Troubleshooting Prints"
level: Beginner
section: printing
deck:
  file: /downloads/printing/troubleshooting.apkg
  cards: 12
  blurb: "Spaghetti, stringing, under-extrusion, cracks between layers and clogs: what each looks like, and the causes to check."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *3D Printing*, in *Materials and Fixes*, beside the cards from any other article you've added."
---

:::about
Draws on the rest of the section: [First Print and Calibration](/printing/first_print/) for the first layer, [Drying and Storing Filament](/printing/drying_and_storage/) for wet spools, [Orientation and Supports](/printing/orientation_and_supports/) for overhangs, and [Engineering Filaments](/printing/engineering_filaments/) for warping. The causes and fixes come from Bambu Lab's print-quality pages.
:::

Bambu Lab's wiki calls spaghetti "one of the most common print problems in FDM 3D printing," and its explanation shows how failures work in general. The nozzle doesn't know the print has failed. When a part warps loose or an overhang collapses, the printer goes on following its G-code, laying plastic into empty air, and the result is a nest of loose filament. The visible failure is the end of a chain; the cause happened earlier.

Troubleshooting is working back along that chain. Three questions do most of it:

1. **When did it fail?** At the first layer, or partway up.
2. **What does it look like?** Each common failure has its own appearance and its own short list of causes.
3. **Where along the filament's path is the fault?** From spool to plate, each part of the printer fails in its own way.

## Question One: When Did It Fail?

The moment a print fails narrows the cause more than anything else. Bambu's spaghetti guide splits its causes in two on exactly this question.

### At the First Layer

If the plastic never sticks, or the first lines come out round, gappy or scraped thin, the problem is the first layer, and [First Print and Calibration](/printing/first_print/#question-three-how-do-you-tell-if-it-worked) covers how to read it. Bambu's list of causes for first-layer spaghetti, in its order:

1. **A dirty plate.** Dust, grease and fingerprints; Bambu calls this "the most common cause of first-layer spaghetti." Wash the plate with warm water, dish soap and a grease-free sponge, and hold it by its edges afterwards.
2. **The wrong plate type in the slicer.** Each plate has its own bed temperature, so the wrong choice can leave the plate too cool to grip.
3. **Levelling.** Rerun the printer's automatic bed levelling, and check for debris under the plate.
4. **Wet filament.** Steam in the nozzle makes the extrusion uneven, which spoils the first layer too.
5. **A fast first layer.** Bambu recommends an initial layer speed of 30 mm/s or less.

### Partway Up

If the first layers went down well and the print failed later, Bambu names three common patterns:

- **Warping.** The corners lift slowly until the nozzle catches the part and knocks it loose. Bambu's fixes are a clean plate, the right plate type, and a **brim** (a few extra lines around the base that add grip). With ABS, ASA and PC the deeper cause is shrinkage in cool air, covered in [Engineering Filaments](/printing/engineering_filaments/#question-two-why-they-need-an-enclosure).
- **Support collapse.** An overhang without support, or not cooled enough, sags and gives way, and the nozzle hits the wreckage. [Orientation and Supports](/printing/orientation_and_supports/) covers turning the part or supporting it.
- **Nozzle scraping.** A "clunk" mid-print, then the whole part knocked loose. Either the nozzle dragged across the part while travelling (Bambu's fix is the slicer's **Z hop**, which lifts the nozzle for travel moves), or the part stood on too small a footprint to stay put; for that, a brim 5 to 8 mm wide.

When several parts share a plate and only one fails, Bambu's printers can skip the failed object and finish the rest.

## Question Two: What Does It Look Like?

Four failures cover most bad prints that make it past the first layer, and each looks distinct enough to name on sight.

<figure>
  <img src="/images/printing/troubleshooting/symptoms.svg" alt="Four failed prints and the first thing to check for each. Stringing, fine strands between two towers: dry the filament, then look at retraction and temperature. Under-extrusion, a wall of sparse, gappy lines: check the filament path is clear, then speed, flow and pressure advance. Cracks between layers in an ABS box: for ABS, ASA and PC, slower walls, less fan, a warmer bed. Spaghetti, a toppled part and a nest of filament: work out whether it started at the first layer or partway up." width="900" loading="lazy">
  <figcaption>Name the failure first; each has its own short list of causes.</figcaption>
</figure>

### Stringing and Oozing

**Stringing** is the fine, cobweb-like strands pulled out between parts of a print as the nozzle travels; **oozing** is plastic leaking out when the nozzle shouldn't be extruding, leaving blobs and build-up. Bambu says the two share causes, mostly too much extrusion at the nozzle, damp filament or retraction settings, and lists them:

- **Damp filament**, the first to rule out: steam bursts push plastic out. [Drying and Storing Filament](/printing/drying_and_storage/) covers it.
- **Long travel moves without enough retraction.** Retraction pulls the filament back a little before each travel move. Increase the retraction length or speed, but Bambu advises keeping the length at **2 mm or less**, since a long retraction can cause clogs. Placing parts closer together, and the slicer's *Avoid crossing wall* option, shorten the travel moves themselves.
- **A nozzle that's too hot**, which makes the melt runnier.
- **The wrong or a worn nozzle**: a larger nozzle than the slicer was told about, or one worn wide with use.

### Under-Extrusion

Under-extrusion is too little plastic: lines too thin to touch, leaving a sparse, gappy surface. Bambu sorts it by where it shows. Across the **whole part**, the cause is one of two kinds:

- **Something resisting the filament**: a tangled spool, a kinked or blocked feed tube, jammed or worn extruder gears, or a partly clogged nozzle.
- **The hotend can't melt it fast enough**: the print is too fast for the temperature, so raise the temperature slightly or slow down. If neither applies, the flow ratio may be set too low ([First Print and Calibration](/printing/first_print/#flow-ratio) explains it).

If the thin lines appear **only at corners**, Bambu points to the **pressure advance** value instead. Pressure advance adjusts the extrusion as the toolhead slows into a corner and speeds out of it; when it's wrong, corners come out under- or over-filled. The printer's flow dynamics calibration measures it ([Calibrating a Filament](/printing/calibration/#pressure-advance) covers the manual tests).

### Cracks Between Layers

A part that splits along its layer lines has layers that didn't bond well enough to resist their own shrinkage. Bambu notes it's common with **ABS, ASA, PC** and the nylon composites. Its fixes all give each layer more heat or more time to bond: slow the walls down (for ABS, it suggests 150 mm/s for inner walls and 100 mm/s for outer), turn the part cooling fan down, and raise the bed 5 to 10 °C. It also warns that a slight clog can skip a layer and look just like a crack.

## Question Three: Where Along the Path?

When nothing comes out, or the extrusion is uneven, the fault is somewhere between the spool and the plate. Checking along the path in order is faster than changing settings at random.

<figure>
  <img src="/images/printing/troubleshooting/path.svg" alt="The filament's path from spool to plate, with the faults Bambu's troubleshooting pages place along it. Spool: tangled or not turning freely. PTFE tube: kinked, worn, or debris inside. Extruder gears: worn or jammed, or very soft TPU or warm PLA flattened and stuck. Hotend and nozzle: too cold or too fast to melt, or fibre or debris in the nozzle. Plate: dirty, or the wrong plate chosen in the slicer." width="900" loading="lazy">
  <figcaption>Each part of the path fails in its own way, which is what tells the faults apart.</figcaption>
</figure>

Bambu separates clogs by where they happen:

- **In the extruder.** The filament is deformed and jammed at the drive gears. Bambu's causes: a chamber so warm that PLA or PETG softens and gets flattened by the gears (the fix is to open an enclosed printer's door or lid for these plastics, as [Enclosed Printers](/printing/enclosed_printers/#question-one-what-does-the-enclosure-do-to-pla-and-petg) explains), worn or faulty gears, very soft filament such as TPU 85A, and filament that's thicker or thinner in places.
- **In the nozzle.** The plastic doesn't melt fully or can't flow: the temperature is too low, the print is too fast to melt the filament in time, or debris has built up inside, which fibre-filled filaments are prone to leave.

Bambu's own test separates the two: heat the nozzle to 220 °C, load PLA and extrude by hand. A long, smooth strand dropping straight down means the nozzle is clear and the gears work; a short, rough one means the nozzle channel is narrowed or the gears are at fault.

## Where You Might Have Seen This

A doctor working out an illness uses the same method: when the symptoms started, what they look like, and which system could produce them, before reaching for a treatment. Changing a slicer setting without a diagnosis is the print-shop version of guessing at a prescription.

## Practice

Four failed prints to diagnose.

::::question[1. The Cobweb]{collapsed}
Two PETG towers printed together come out joined by dozens of fine strands. The spool has been sitting beside the printer for a month. What do you check first, and what next?

:::tip[Solution]{collapsed}
**Dry the spool first.** Damp filament is the first cause Bambu lists for stringing, and a month in room air is plenty for PETG. If strings remain after drying: increase retraction slightly (keeping it at 2 mm or less), lower the nozzle temperature a little, or move the towers closer to shorten the travel.
:::
::::

::::question[2. Thin Corners]{collapsed}
A box prints well everywhere except at its corners, where the walls come out thin and gappy. What's the likely cause?

:::tip[Solution]{collapsed}
**Pressure advance.** Under-extrusion only at corners is the pattern Bambu ties to a wrong pressure advance value: the extrusion isn't keeping up as the toolhead decelerates and accelerates. Run the printer's flow dynamics calibration.
:::
::::

::::question[3. Halfway Spaghetti]{collapsed}
A tall, thin PLA part printed standing on its end comes out as a nest of filament with the part lying on its side. The first layers were perfect. What happened, and what's the fix?

:::tip[Solution]{collapsed}
**The part was knocked over partway up**, the pattern Bambu calls nozzle scraping. A good first layer rules out the plate; a tall part on a small footprint can be tipped over by ordinary contact with the nozzle, and the printer kept extruding into the air. Lay the part down if it can print that way, or add a brim 5 to 8 mm wide; if the nozzle was dragging across the part, turn on Z hop.
:::
::::

::::question[4. Nothing at All]{collapsed}
The printer heats up and moves, but no plastic comes out. Heating the nozzle to 220 °C and extruding PLA by hand gives a short, rough strand. Where is the fault?

:::tip[Solution]{collapsed}
**In the nozzle channel or the extruder gears**, not the spool or settings. Bambu's test reads a short, rough strand as a narrowed nozzle channel or a faulty drive gear; a long, smooth strand would have cleared both. Clear the nozzle following the printer's clog-cleaning guide, then recheck.
:::
::::

## Quick Recap

:::recap
- **When**
  A failure at the first layer is a first-layer problem: a dirty plate first, then the plate type, levelling, wet filament and speed. Partway up, it's warping, a support collapse, or the nozzle knocking the part loose.
- **Spaghetti**
  The printer keeps extruding after the part has failed; the nest is the result, not the cause.
- **Stringing**
  Dry the filament first, then retraction (2 mm or less), temperature, and shorter travel.
- **Under-extrusion**
  Everywhere: something resisting the filament, or too fast to melt. Only at corners: pressure advance.
- **Cracks**
  Layers too weak for their shrinkage, mostly ABS, ASA, PC and nylon: slower walls, less fan, a warmer bed.
- **Clogs**
  In the extruder (deformed or soft filament, a hot chamber, worn gears) or the nozzle (too cold, too fast, debris). Extrude by hand at 220 °C to tell which.
:::

::flashcards

## What's Next

That completes the troubleshooting side of the section. For what each plastic asks of a printer before anything goes wrong, [Filament Materials](/printing/filament_materials/) and [Engineering Filaments](/printing/engineering_filaments/) are the places to start.

## Further Reading

**Official Documentation**

- [Bambu Lab: Print Quality Problems](https://wiki.bambulab.com/en/filament-acc/filament/print-quality) — the index of failures with a page each
- [Bambu Lab: Spaghetti](https://wiki.bambulab.com/en/filament-acc/filament/print-quality/spaghetti) — first-layer and mid-print causes
- [Bambu Lab: Stringing and Oozing](https://wiki.bambulab.com/en/filament-acc/filament/print-quality/stringing-oozing) — causes, and the 2 mm retraction limit
- [Bambu Lab: Under-Extrusion](https://wiki.bambulab.com/en/filament-acc/filament/print-quality/under-extrusion) — global, local, and corner under-extrusion
- [Bambu Lab: Interlayer Cracking](https://wiki.bambulab.com/en/filament-acc/filament/print-quality/interlayer-cracking) — weak layer bonds in engineering plastics
- [Bambu Lab: Nozzle Clogging](https://wiki.bambulab.com/en/filament-acc/filament/print-quality/clog) — extruder and nozzle clogs, and the hand-extrusion test

**Related Articles**

- [First Print and Calibration](/printing/first_print/) — reading the first layer
- [Drying and Storing Filament](/printing/drying_and_storage/) — the first fix for stringing and bubbles
- [Engineering Filaments](/printing/engineering_filaments/) — why ABS, ASA and PC warp and crack
