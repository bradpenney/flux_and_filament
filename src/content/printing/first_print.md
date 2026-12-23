---
date: "2026-12-22 20:00"
title: "First Print and Calibration: The Layer That Decides Everything"
description: "What the A1 mini checks before it prints, why the first layer's height matters to a tenth of a millimetre, and how to judge a first print."
heading: "First Print and Calibration"
level: Beginner
section: printing
deck:
  file: /downloads/printing/first_print.apkg
  cards: 15
  blurb: "What the A1 mini does before it prints, why a tenth of a millimetre makes or breaks the first layer, levelling, reading a first layer by eye, and flow ratio."
  detail: "12 concept cards and 3 practice problems. They join your *Flux & Filament* deck under *3D Printing*, in *Printing Basics*, beside the cards from any other article you've added."
---

:::about
The fourth article in **Printing Basics**. It builds on the three before it, especially [How FDM Printing Works](/printing/how_fdm_printing_works/) and [Slicing](/printing/slicing/); the start-up steps are read from the A1 mini's own start G-code in Bambu Studio.
:::

The first layer of a print is laid 0.2 mm above the plate, and an error of half that is enough to spoil it. Put the nozzle 0.1 mm too high and each line of plastic lands as a round bead, 0.32 mm wide where the slicer planned 0.42, with a gap between it and the next. Put the nozzle 0.08 mm too low and the same plastic is squeezed out 0.65 mm wide into lines laid only 0.38 mm apart, so each one is forced up over its neighbour. Every layer after the first is built on the one below, so a bad first layer undermines everything printed on it.

Getting that tenth of a millimetre right is what calibration means on a desktop printer, and most of it now happens by itself. This article answers three questions about a first print:

1. **What does the printer do before it prints?** The A1 mini runs through a sequence of checks and measurements first.
2. **Why is the first layer so sensitive?** It's the one layer that has to be squeezed onto a surface rather than onto plastic.
3. **How do you tell if it worked?** A first layer can be read by eye, before the rest of the print is wasted on it.

## Question One: What Happens Before the First Layer?

Pressing Print on an A1 mini starts a sequence of preparations before any part appears. All of it is in the **start G-code**, the block of [G-code](/printing/slicing/#from-settings-to-g-code) commands Bambu Studio puts at the front of every print file, and Bambu's comments in that file name each step.

<figure>
  <img src="/images/printing/first_print/startup.svg" alt="Nine steps the A1 mini runs before printing, from its start G-code, in order: heat the bed and nozzle; shake each axis for a vibration check; detect the build plate; wipe the nozzle; level the bed under the first layer; turn on vibration suppression; draw a load line; watch for runout, clogs and tangles; and an extrusion test, if ticked. Heating, levelling and the load line are highlighted." width="760" loading="lazy">
  <figcaption>The A1 mini's start-up, in the order its start G-code runs it. Three steps do the essential work: heat, measure the bed, prime the nozzle.</figcaption>
</figure>

Three of the steps do the essential work:

- **Heat.** The bed and nozzle come up to the filament profile's temperatures: 65 °C and 220 °C for PLA (polylactic acid) on a textured plate, from [Filament Materials](/printing/filament_materials/).
- **Measure the bed.** The printer measures the plate's height at a series of points, the subject of the next question.
- **Prime the nozzle.** It draws a **load line** along the edge of the plate, away from the part, so that plastic is already flowing steadily when the part's first line begins.

The other steps protect the print. The vibration check shakes each axis to measure how the machine resonates, so that **vibration suppression**, switched on later, can cancel those vibrations during fast moves. Detecting the plate catches the wrong plate, or none, before the nozzle goes near it. The **runout**, **clog** and **tangle** detection watch the filament for the rest of the print: for the end of the spool, a blocked nozzle, and a spool that has snagged.

Two of the steps are optional, and Bambu Studio's print dialog has a switch for each:

- **Auto Bed Leveling**: "This checks the flatness of heatbed. Leveling makes extruded height uniform." On its automatic setting it runs "a leveling check (about 10 seconds)" and skips the full measurement if the surface is fine.
- **Flow Dynamics Calibration**: "This process determines the dynamic flow values to improve overall print quality." Its automatic setting skips it "if the filament was calibrated recently". In the start G-code it's a short extrusion test that Bambu's comment calls "cali dynamic extrusion compensation".

For a first print, leave both on their automatic settings. They exist because the two things most likely to be off on a new machine, or one that's just been moved, are the bed's height and how a new spool flows.

## Question Two: Why Is the First Layer So Sensitive?

Every other layer lands on plastic the printer just made, at a height it controls exactly. The first layer lands on the plate, and the plate is never perfectly flat or in exactly the place the printer expects.

<figure>
  <img src="/images/printing/first_print/squish.svg" alt="Four first-layer lines in cross-section, to scale, at three nozzle heights, each holding the same plastic. 0.1 mm too high: lines 0.32 mm wide and 0.30 tall, round, with gaps between them. Just right: 0.42 mm wide and 0.20 tall, flattened and touching. 0.08 mm too low: 0.65 mm wide and 0.12 tall, squashed flat into each other. Each line is laid 0.38 mm from the last." width="760" loading="lazy">
  <figcaption>The nozzle pushes out the same plastic whatever its height, so the height decides the shape. Only the middle case gives a flat, closed first layer.</figcaption>
</figure>

The figure follows from one fact in [How FDM Printing Works](/printing/how_fdm_printing_works/#a-millimetre-of-filament-is-a-long-line): the slicer plans each line as a set volume of plastic per millimetre, about 0.0754 mm² of cross-section for a 0.42 × 0.2 mm line, and the extruder pushes exactly that much whatever happens below the nozzle. The gap between the nozzle and the plate decides the line's height, so it also decides its width:

- **Too high**, and the plastic has room to stay round. A 0.30 mm bead is only 0.32 mm wide, less than the 0.38 mm the slicer leaves between lines, so the layer has gaps, and each bead barely touches the plate. It peels away easily, and the print can come loose partway through.
- **Just right**, and the plastic is pressed into a flattened line 0.42 mm wide that overlaps the next line slightly. The lines fuse into one closed sheet, gripping the plate across their whole width.
- **Too low**, and the plastic is forced sideways. A 0.12 mm line would have to be 0.65 mm wide, but the next line is only 0.38 mm away, so the excess is pushed up into ridges, and the nozzle drags through it.

Two of the A1 mini's settings exist for this layer alone. The PLA profile turns the cooling fan off for the first layer, so the plastic stays soft long enough to flow into the plate's surface, and the standard process prints the first layer at only 50 mm/s, a quarter of the outer-wall speed. And the start G-code ends with a line for the textured plate: it lowers the nozzle by 0.02 mm, with Bambu's comment that "the nozzle was touching topmost of the texture when homing". The printer measured the tops of the plate's bumps, and the plastic has to fill the valleys between them too.

### Levelling: Following a Plate That Isn't Flat

The first layer's height has to be right across the whole part, not only where the printer happened to measure. That's the job of bed levelling.

<figure>
  <img src="/images/printing/first_print/mesh.svg" alt="A build plate in side view with an exaggerated warp, high in the middle and low at the edges. Over the area where the first layer will go, dots mark measured points. The first layer, drawn in green, follows the plate's curve at a constant height; a dashed flat line shows that a flat path would dig into the high middle and float over the low edges." width="760" loading="lazy">
  <figcaption>Levelling doesn't flatten the plate. It measures the plate's shape and moves the nozzle up and down to follow it during the first layers.</figcaption>
</figure>

**Bed levelling** measures the plate's height at a series of points and builds a map of its surface between them. During the first layers, the printer raises and lowers the nozzle as it moves, so the gap stays the same everywhere. Without it, a plate even a few hundredths of a millimetre higher in the middle than at the corners would get a first layer that's squashed in the middle and loose at the edges, by the same arithmetic as the figure above.

The A1 mini measures only the area the first layer will cover: its start G-code gives the levelling command the first layer's corner and size, worked out by the slicer. A small part in the middle of the plate gets a few quick measurements, and the rest of the plate is skipped.

## Question Three: How Do You Tell If It Worked?

The first layer is visible for the first few minutes of a print, and it can be judged before anything else is wasted on it. Stay and watch it.

**Look at the lines.** A good first layer is flat and closed: the lines are flattened, touch each other with no gaps, and leave no ridges. Round lines with gaps between them mean the plastic isn't being pressed down: the nozzle is too high, or not enough plastic is coming out. Ridges, rough lines, or a nozzle scraping through the plastic mean too much is being squeezed out: the nozzle is too low, or too much plastic is coming out.

**Look at the corners.** Corners and the ends of thin features are where a part first starts to peel. A corner that lifts while the first layer is still printing means it isn't gripping the plate.

**Look at the plate.** If the lines look right but still don't grip, suspect the surface: grease and dirt on the plate stop plastic sticking even when it's pressed down properly. Prusa's handbook, for the plates coated in PEI (polyetherimide) on its own printers, recommends cleaning with isopropyl alcohol on an unscented paper towel, or warm water with a few drops of dish soap, with the plate cold, and not touching the surface with your hands or dirty tools afterwards.

If the first layer is good and the print still fails later, the cause is somewhere higher up the stack. Rough, bubbly lines and fine strings point to a damp spool ([Drying and Storing Filament](/printing/drying_and_storage/) covers drying it). [Troubleshooting Prints](/printing/troubleshooting/) works through the other failures. A sagging or messy overhang points to the overhang limits in [How FDM Printing Works](/printing/how_fdm_printing_works/#overhangs-a-layer-needs-something-underneath), and the support settings in [Slicing](/printing/slicing/).

### Flow Ratio

There's one calibration number a printer can't measure by touching the plate: how much plastic actually comes out for a given push of the filament. Each filament profile carries a **flow ratio** that scales every extrusion in the file. Bambu Studio's description of it is that the material "may have volumetric change after switching between molten state and crystalline state", that the setting "changes all extrusion flow of this filament in gcode proportionally", and that the "recommended value range is between 0.95 and 1.05".

Bambu's own profiles show how small these corrections are: 0.98 for PLA Basic and 1.00 for TPU (thermoplastic polyurethane). The PETG (polyethylene terephthalate glycol-modified) HF profile uses 0.94, just outside the range the description recommends, which shows the range is guidance rather than a limit. For a first print, leave the flow ratio as the profile sets it. It's worth changing only once prints are reliable and a surface shows a consistent fault, such as gaps on top surfaces; [Calibrating a Filament](/printing/calibration/#flow-ratio) walks through the test.

## Where You Might Have Seen This

A hot glue gun shows the first layer's whole problem. Held high above the paper, it leaves a round bead that sits on top and peels off once it's cool. Pressed close, the same glue is flattened into a wide strip that grips the paper across its whole width. Pressed hard against it, the glue squeezes out sideways from under the nozzle in a mess. A first layer works the same way, about ten times smaller.

## Safety at the Printer

The safety section of [How FDM Printing Works](/printing/how_fdm_printing_works/#safety-at-the-printer) covers the heat, the fumes and unattended printing. Two points matter more on a first print than at any other time. Watching the first layer means standing close to the machine: watch it, but keep fingers away from the nozzle and the moving bed. And take a finished part off once the plate has cooled from its 65 °C: Prusa's handbook notes that prints on its textured plates detach by themselves as the sheet cools.

## Practice

These use the line model from [How FDM Printing Works](/printing/how_fdm_printing_works/#a-millimetre-of-filament-is-a-long-line): a 0.42 × 0.2 mm line holds 0.0754 mm² of plastic, a line of height h is (0.0754 − 0.785 h²) ÷ h + h wide, and lines are laid 0.377 mm apart.

::::question[1. Slightly High]{collapsed}
The nozzle is 0.05 mm too high, so the first layer comes out 0.25 mm tall. How wide is each line, and does the layer close up?

:::tip[Solution]{collapsed}
(0.0754 − 0.785 × 0.25²) ÷ 0.25 + 0.25 = (0.0754 − 0.0491) ÷ 0.25 + 0.25 ≈ **0.355 mm**. That's narrower than the 0.377 mm between lines, so there's a gap of about 0.02 mm between each pair. The layer won't close, and its grip on the plate is weaker. Half the error of the figure's "too high" case is still enough to see.
:::
::::

::::question[2. What Flow Ratio Changes]{collapsed}
A 100 mm line takes about 3.14 mm of 1.75 mm filament at a flow ratio of 1.00. How much does it take at PLA Basic's 0.98, and how much narrower does the line come out?

:::tip[Solution]{collapsed}
The flow ratio scales every extrusion: 3.14 × 0.98 ≈ **3.07 mm** of filament. The cross-section drops from 0.0754 to 0.0739 mm², and at 0.2 mm tall that makes the line (0.0739 − 0.0314) ÷ 0.2 + 0.2 ≈ **0.41 mm** wide instead of 0.42. A two-percent change is barely visible on one line, but it's the difference between a top surface that's slightly crowded and one that isn't.
:::
::::

::::question[3. Read the Layer]{collapsed}
The first layer's lines are round, with thin gaps between them, and one corner is starting to lift. Name two likely causes, in the order to check them.

:::tip[Solution]{collapsed}
Round lines with gaps mean the plastic isn't being pressed onto the plate. First, the **nozzle is too high** for this plate: check that the plate in the printer is the one selected in the slicer (the textured plate has its own offset), and that levelling ran. Second, the plate may be **dirty**, so the plastic isn't gripping even when it's pressed down: clean it, with the plate cold, and don't touch the surface. Not enough plastic coming out (a partly blocked nozzle, or a damp spool) is the third.
:::
::::

::::question[4. Why Only the First Layer's Area?]{collapsed}
The A1 mini's plate is 180 × 180 mm, but it levels only the area under the first layer. For a 20 mm cube, roughly what fraction of the plate is that, and why is it enough?

:::tip[Solution]{collapsed}
20 × 20 = 400 mm² out of 180 × 180 = 32,400 mm²: about **1.2 percent** of the plate. It's enough because the first layer is the only one that touches the plate. Every layer above it lands on plastic, so the shape of the rest of the plate never affects the print, and measuring it would only add time.
:::
::::

::::question[5. The Textured Plate's 0.02 mm]{collapsed}
The A1 mini lowers the nozzle by 0.02 mm for the textured plate. Why lower, rather than higher, and why is the number so small?

:::tip[Solution]{collapsed}
When the printer measures a textured plate, the nozzle meets the **tops** of the bumps, so it thinks the surface is higher than its average. The first layer has to fill the valleys too, so the nozzle needs to come down a little to give the same squish as on a smooth plate. The bumps are small, so the correction is too: 0.02 mm is a tenth of a layer, small enough to leave the line's shape almost unchanged and large enough to press it into the texture.
:::
::::

## Quick Recap

:::recap
- **The printer prepares itself**
  Heat, measure the bed, prime the nozzle; the A1 mini also checks vibration, the plate and the filament.
- **The first layer is squeezed onto the plate**
  Same plastic, different gap: too high leaves gaps, too low leaves ridges.
- **A tenth of a millimetre matters**
  0.1 mm too high turns a 0.42 mm line into a 0.32 mm bead.
- **Levelling follows the plate**
  It measures the area under the first layer and moves the nozzle to keep the gap even.
- **Watch the first layer**
  Flat, closed lines and flat corners mean the rest of the print has a foundation.
- **Leave flow ratio alone at first**
  It's a small correction, recommended between 0.95 and 1.05.
:::

::flashcards

## What's Next

With a good first layer, the next step is printing parts of your own design. **[Designing for Print](/printing/design_for_print/)** covers the edges, holes, fits and walls that decide whether a part you drew prints well and fits what it's for.

## Further Reading

**Bambu Studio**

- [The A1 mini's start G-code](https://github.com/bambulab/BambuStudio/blob/9d78c04efd9d0bb9354c1b7ee547a291c5d9f50e/resources/profiles/BBL/machine/Bambu%20Lab%20A1%20mini%200.4%20nozzle%20template%20machine_start_gcode.json) — every start-up step in this article, with Bambu's own comments
- [Bambu Studio's print dialog source](https://github.com/bambulab/BambuStudio/blob/9d78c04efd9d0bb9354c1b7ee547a291c5d9f50e/src/slic3r/GUI/SelectMachine.cpp) — the Auto Bed Leveling and Flow Dynamics Calibration options and their descriptions
- [Bambu Studio's setting definitions](https://github.com/bambulab/BambuStudio/blob/9d78c04efd9d0bb9354c1b7ee547a291c5d9f50e/src/libslic3r/PrintConfig.cpp) — the flow ratio's description and recommended range

**Plate Care**

- [Original Prusa i3 MK3S+ handbook](https://www.prusa3d.com/downloads/manual/prusa3d_manual_mk3s_en.pdf) — Prusa's guidance on cleaning a PEI print surface, in its chapter on preparing the steel sheet

**Related Articles**

- [How FDM Printing Works](/printing/how_fdm_printing_works/) — the line model behind the first layer's numbers, and safety
- [Filament Materials](/printing/filament_materials/) — the temperatures the start-up heats to, and drying a damp spool
- [Slicing](/printing/slicing/) — the first-layer speed and the start G-code's place in a print file
