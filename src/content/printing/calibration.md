---
date: "2026-12-23 19:00"
title: "Calibrating a Filament: Temperature, Flow, and Pressure Advance"
description: "What the A1 mini calibrates by itself, the five tests for a new spool in the order to run them, and how to read each one and trust the number it gives."
heading: "Calibrating a Filament"
level: Intermediate
section: printing
deck:
  file: /downloads/printing/calibration.apkg
  cards: 8
  blurb: "What the A1 mini calibrates by itself, the five filament tests in order, and how to read and trust each one."
  detail: "6 concept cards and 2 practice problems. They join your *Flux & Filament* deck under *3D Printing*, in *Materials and Fixes*, beside the cards from any other article you've added."
---

:::about
Builds on [First Print and Calibration](/printing/first_print/), which covers what the A1 mini does before every print and what a **flow ratio** is. The test procedures come from Bambu Lab's calibration pages and OrcaSlicer's calibration guide; the profile values are read from Bambu Studio's own filament and process presets.
:::

A spool of Bambu PLA Basic on an A1 mini prints well without any calibration of your own. Its profile carries values Bambu tested on that printer, and the printer measures the one value that changes from spool to spool before it starts. A spool from another maker gets the **Generic PLA** profile instead, and Bambu describes the generic presets as "conservatively tuned for compatibility with a wider range of filaments". The clearest example is speed: Generic PLA tells the slicer the hotend can melt 12 mm³ of plastic a second, where PLA Basic is allowed 21.

Calibrating a filament means replacing those safe guesses with numbers measured for that spool on that printer. This article answers three questions:

1. **What does the printer calibrate by itself?** On an A1 mini, one value out of five.
2. **Which tests, in which order?** Five short test prints, each of which depends on the ones before it.
3. **How do you trust the result?** A test is only as good as the filament, nozzle and plate it was printed with.

## Question One: What the Printer Does by Itself

Of the five values a filament profile needs tuned, the A1 mini measures one automatically. That one is **flow dynamics**, Bambu's name for what most slicers call **pressure advance**: how hard the extruder has to push ahead of a change in speed. Bambu's description of the A1 series' method is that the printer "will move the toolhead to the purge wiper to purge the filament and use the eddy current sensor of the toolhead to detect the extrusion force". It needs firmware 01.04.00.00 or later, and the result, a number called the **K value**, is saved in the printer for that filament.

<figure>
  <img src="/images/printing/calibration/order.svg" alt="Five filament calibrations in order. One, temperature: a tower of blocks, one temperature each. Two, maximum volumetric speed: how much plastic the hotend can melt, in cubic millimetres per second. Three, pressure advance: the K value, which pushes extra filament while speeding up and less while slowing; on the A1 mini this one is measured automatically. Four, flow ratio: scales every extrusion, about 0.95 to 1.05. Five, retraction: the pull-back before a travel move, against stringing. All but pressure advance come from the filament profile or a manual test." width="760" loading="lazy">
  <figcaption>The A1 mini measures one of the five; the filament profile supplies the other four.</figcaption>
</figure>

The other four come from the filament profile. Bambu's automatic **flow rate** calibration measures printed lines with a laser scanner, and Bambu's page is plain: "Only X1 series support Auto calibration." On an A1 mini, the flow ratio is whatever the profile says until you test it. Temperature, the maximum volumetric speed, and retraction are manual tests in Bambu Studio.

Bambu lists when flow dynamics should be run again, even though it's automatic:

- a new filament, from a different brand or a different model;
- a worn nozzle, or a replaced one, since nozzles differ slightly as made;
- a change to the filament's maximum volumetric speed or print temperature.

The automatic result isn't exact. Bambu reports "about 10% jitter" between runs in its own testing, and lists the cases where the measurement isn't reliable: damp filament, soft filament such as TPU (thermoplastic polyurethane), a worn or partly blocked nozzle, and a third-party hotend, which Bambu warns "may lead to inaccurate calibration results".

## Question Two: Which Tests, in Which Order?

Each calibration is a small test print that varies one setting across the model, so you can see which value prints best. Bambu Studio offers them in its **Calibration** tab. OrcaSlicer's guide gives the order to run them, "as each test builds on the results of the ones before it":

1. **Temperature** first, because it sets how runny the plastic is, and every other test depends on that.
2. **Maximum volumetric speed**, so the tests that follow don't ask more of the hotend than it can melt.
3. **Pressure advance**, before flow ratio, because Orca's guide calls it "the value most often wrong", and a tuned one makes the flow test easier to read.
4. **Flow ratio**, usually a small correction to the profile's value.
5. **Retraction**, last, since both pressure advance and flow ratio change the pressure in the nozzle.

### Temperature

Bambu describes the temperature tower as "a vertical tower containing multiple internal blocks, each with a different print temperature". Print it, then look at each block for the temperature that gives "the highest quality prints with the least number of problems (e.g., stringing, layer adhesion, warping, and bridging)". Look for all four on every block, not only the best-looking surface.

The spool's label gives the range to test. Bambu's own A1 mini presets print PLA at 220 °C and PETG HF (polyethylene terephthalate glycol-modified, high flow) at 240 °C.

### Maximum Volumetric Speed

A hotend can only melt so much plastic a second, and that limit is a volume. Bambu gives the formula for how much a line asks for:

$$
\text{volumetric speed (mm}^3\text{/s)} = \text{layer height} \times \text{line width} \times \text{speed}
$$

The formula treats the line as a rectangle. The rounded-edge model in [How FDM Printing Works](/printing/how_fdm_printing_works/#a-millimetre-of-filament-is-a-long-line) gives about 10% less, so the rectangle errs on the safe side.

<figure>
  <img src="/images/printing/calibration/flow.svg" alt="A bar chart of the volumetric flow each feature of Bambu Studio's 0.20 millimetre Standard process for the A1 mini asks for, line width times layer height times speed: outer wall and top surface 16.8 cubic millimetres per second, internal solid infill 21.0, sparse infill 24.3, and inner wall 27.0. Dashed lines mark the profile limits: 12 for Generic PLA and 21 for Bambu PLA Basic. Anything past the limit, the slicer slows down until it fits." width="760" loading="lazy">
  <figcaption>The Standard process asks for more than either profile allows on its fastest features.</figcaption>
</figure>

Each filament profile carries a **Max volumetric speed**, and Bambu's guide explains what the slicer does with it: if a feature would exceed it, "the slicer automatically adjusts by reducing the speed". On the A1 mini's Standard process, inner walls at 300 mm/s would ask for 27 mm³/s. PLA Basic's limit of 21 slows them to about 233 mm/s; Generic PLA's limit of 12 slows them to about 133 mm/s, and pulls the outer walls down from 200 mm/s to about 143. That's why a generic profile prints noticeably slower, and why measuring the real limit of a good spool is worth doing.

The test prints a tower whose flow rises with height until the hotend can't keep up. Bambu's instructions: find where "the layers start to fail, where the quality starts to drop, and how the gloss of the print changes", measure that height, and calculate:

$$
\text{maximum flow} = \text{start} + \text{height} \times \text{step}
$$

Bambu's example starts at 10 mm³/s with a step of 1 per millimetre; quality drops at 14 mm, giving 10 + 14 × 1 = **24 mm³/s**. Don't enter the edge of failure as the limit. Bambu suggests reducing it by 5 to 10%, and Orca's guide by 10 to 20%.

### Pressure Advance

Molten plastic in a nozzle is under pressure, and pressure takes time to build and to bleed away. Bambu's description: during acceleration "this lag can cause underextrusion, resulting in gaps or thin lines", and when decelerating "the residual pressure causes excess filament to ooze out, leading to blobs or stringing". Pressure advance corrects for it, pushing filament a little harder as the toolhead speeds up and easing off as it slows.

<figure>
  <img src="/images/printing/calibration/corner.svg" alt="Two illustrative graphs of a toolhead slowing into a corner and speeding up out of it. Without pressure advance, the plastic leaving the nozzle lags the toolhead's speed: it keeps flowing as the head slows, leaving a blob at the corner, and is slow to recover afterwards, leaving a thin line. With pressure advance, the extruder pushes ahead of the change, so the flow follows the speed and the corner is clean." width="760" loading="lazy">
  <figcaption>Corners are where the toolhead changes speed most, so they show a wrong K value first.</figcaption>
</figure>

The amount of correction is the **K value**. In Bambu's words, "a higher K value means more compensation", and a combination of printer and filament with a higher K "has more 'slop' or more delay to extrusion commands". Bambu's example results are small numbers: 0.015 from an automatic run, 0.03 from a manual one.

On an A1 mini, the automatic calibration is the place to start. The manual tests are for when it isn't reliable, such as TPU, or a third-party hotend. Bambu Studio's manual methods include:

- **PA Tower:** the K value rises by 0.002 for every millimetre of height. Look at the corners, find the height where they look best, and multiply: best at 15 mm gives 0.002 × 15 = **0.03**.
- **PA Pattern:** a pattern of corners, each printed with a different K. Pick the one that extrudes "full but not excessive" at the corner.

Bambu's manual guide uses the pattern method, and recommends a step of 0.002 for a finer choice of values.

### Flow Ratio

The flow ratio scales every extrusion in the file, as [First Print and Calibration](/printing/first_print/#flow-ratio) explains. The test prints a row of flat blocks, each with a different flow modifier, and the one to choose is the one with the smoothest top surface. Too much flow leaves "lines that overlap too much"; too little leaves "gaps in the printed lines".

Bambu Studio runs it in two passes:

- **Coarse:** blocks from 80% to 120% of the profile's value, in steps of 5%.
- **Fine:** blocks from 91% to 100% of a starting value, in steps of 1%.

Each result is applied as a percentage of the value it started from:

$$
\text{new flow ratio} = \text{old flow ratio} \times \frac{100 + \text{modifier}}{100}
$$

Bambu's worked example: PLA at 0.98, smoothest coarse block at +5, gives 0.98 × 105 ÷ 100 = **1.029**. The fine pass then picks −6, giving 1.029 × 94 ÷ 100 ≈ **0.967**.

When two blocks look equally good, Bambu's advice is to "avoid selecting the sample which shows slight signs of under-extrusion": on a larger print, those faint gaps grow.

### Retraction

Before every travel move, the extruder pulls the filament back slightly so the nozzle doesn't drip on the way. The retraction test prints a tower with a different retraction length at each level; the right length is the shortest one that gives a clean tower. Bambu notes that PLA and ABS (acrylonitrile butadiene styrene) ooze little, so their towers often look clean from the bottom, and in that case suggests 0.2 to 0.4 mm. A tower still stringing at the top isn't a retraction problem at all: Bambu's advice is to dry the filament and check the nozzle is installed without leaks. [Drying and Storing Filament](/printing/drying_and_storage/) covers the first.

## Question Three: How Do You Trust the Result?

A calibration measures the whole system: printer, nozzle, filament and plate together. Anything wrong with one of them ends up in the number. Bambu's checklist before calibrating flow:

- **Dry filament.** Damp filament makes "the calibration results unsuitable for use with fresh filament", in Bambu's words, so dry it first.
- **A clean nozzle and extruder.** A partial clog or dust on the drive gears skews the result. If print quality drops after calibrating, Bambu's order is to clean the extruder and nozzle before calibrating again.
- **A washed plate.** The test lines have to stick, and line tests in particular depend on a good first layer; Bambu recommends bed levelling on for the PA line test.

Then save the result to the filament profile, under a name you'll recognize. A calibration belongs to one filament on one printer and one nozzle: a new brand, nozzle or printer needs its own.

Two of the values interact. OrcaSlicer's guide notes that "pressure advance and flow ratio affect each other slightly"; if the flow ratio moved a lot, run a quick pressure advance test again.

## Where You Might Have Seen This

Bambu's own explanation of flow uses a tube of toothpaste: squeeze gently and the line is thin and neat; squeeze hard and it gets thick and messy. The same tube shows pressure advance. Squeeze, and the paste takes a moment to start; stop squeezing, and it keeps coming for a moment after. A printer's nozzle does both many times a second, at every corner.

## Practice

Five questions on the arithmetic of each test, and one on reading a result.

::::question[1. Two Passes]{collapsed}
A filament starts at a flow ratio of 1.00. The smoothest coarse block is −5; on the fine pass, starting from the coarse result, the smoothest is −2. What's the final flow ratio?

:::tip[Solution]{collapsed}
Coarse: 1.00 × 95 ÷ 100 = 0.95. Fine: 0.95 × 98 ÷ 100 = **0.931**. That's below Bambu Studio's recommended range of 0.95 to 1.05, which is a reason to check the filament is dry and the nozzle clean before trusting it.
:::
::::

::::question[2. Reading the Tower]{collapsed}
A PA Tower starts at K = 0 and rises 0.002 per millimetre. The corners look best at 9 mm. What's the K value?

:::tip[Solution]{collapsed}
0 + 0.002 × 9 = **0.018**.
:::
::::

::::question[3. The Flow Limit]{collapsed}
A max flow tower starts at 5 mm³/s and rises 0.5 per millimetre. The gloss changes and the walls start to fail at 30 mm. What's the measured limit, and what would you enter with a 10% margin?

:::tip[Solution]{collapsed}
5 + 30 × 0.5 = **20 mm³/s** measured. With a 10% margin, enter about **18 mm³/s**.
:::
::::

::::question[4. Why Is It Slow?]{collapsed}
A spool printed with Generic PLA (12 mm³/s) has its outer walls set to 200 mm/s, 0.42 mm wide and 0.2 mm tall. How fast will they print?

:::tip[Solution]{collapsed}
At 200 mm/s the wall would need 0.42 × 0.2 × 200 = 16.8 mm³/s, more than 12. The slicer slows it to 12 ÷ (0.42 × 0.2) = 12 ÷ 0.084 ≈ **143 mm/s**.
:::
::::

::::question[5. What's Automatic?]{collapsed}
Of temperature, maximum volumetric speed, pressure advance, flow ratio and retraction, which does an A1 mini measure by itself?

:::tip[Solution]{collapsed}
Only **pressure advance** (flow dynamics), with the eddy current sensor at the purge wiper. Automatic flow rate calibration is X1 only; the rest come from the profile or a manual test.
:::
::::

::::question[6. A Stringy Tower]{collapsed}
A retraction tower for PETG strings badly at every height, even at the longest retraction. What should you do next?

:::tip[Solution]{collapsed}
Not more retraction. Bambu's advice for stringing that persists at the top of the tower is to **dry the filament** and **check the nozzle** is installed without leaks. Then run the test again.
:::
::::

## Quick Recap

:::recap
- **One automatic, four from the profile**
  The A1 mini measures pressure advance (flow dynamics) by itself, with a sensor in the toolhead. Temperature, maximum volumetric speed, flow ratio and retraction come from the filament profile until you test them.
- **The order**
  Temperature, maximum volumetric speed, pressure advance, flow ratio, retraction: each test depends on the ones before it.
- **Volumetric speed**
  Layer height × line width × speed. The slicer slows any feature that would exceed the profile's limit, so a conservative generic profile prints slowly. Enter a measured limit with a 5 to 20% margin.
- **Pressure advance**
  Pressure in the nozzle lags the toolhead, so corners blob and lines thin. The K value pushes ahead of speed changes; on a tower, K = start + height × step.
- **Flow ratio**
  Pick the smoothest top surface, never one with faint gaps. New = old × (100 + modifier) ÷ 100.
- **Trust**
  Calibrate with dry filament, a clean nozzle and extruder, and a washed plate, then save the result to that filament's profile.
:::

::flashcards

## What's Next

A calibrated filament removes one whole class of failure. For the ones that remain, **[Troubleshooting Prints](/printing/troubleshooting/)** works back from what a failed print looks like to where it went wrong.

## Further Reading

**Sources**

- [Bambu Lab: Flow Dynamics Calibration](https://wiki.bambulab.com/en/software/bambu-studio/calibration_pa) — what the K value is, the A1 series' sensor method, when to recalibrate, and the manual pattern method
- [Bambu Lab: Flow Rate Calibration](https://wiki.bambulab.com/en/software/bambu-studio/calibration_flow_rate) — coarse and fine passes, reading the blocks, and the checklist before calibrating
- [Bambu Lab: Calibration (Bambu Studio)](https://wiki.bambulab.com/en/bambu-studio/Calibration) — the temperature tower, PA tower, retraction and max flowrate tests, with the formulas
- [Bambu Lab: Volumetric Speed](https://wiki.bambulab.com/en/knowledge-sharing/volumetric-speed) — the formula, the profile's limit, and why the slicer slows down to meet it
- [OrcaSlicer: Calibration Guide](https://www.orcaslicer.com/wiki/guides/calibration_guide.html) — the order to run the tests in, and why
- [Bambu Studio's filament and process presets](https://github.com/bambulab/BambuStudio/tree/9d78c04efd9d0bb9354c1b7ee547a291c5d9f50e/resources/profiles/BBL) — the flow ratios, volumetric limits, temperatures and speeds quoted here

**Related Articles**

- [First Print and Calibration: The Layer That Decides Everything](/printing/first_print/) — the start-up checks and the flow ratio
- [How FDM Printing Works](/printing/how_fdm_printing_works/) — the line of plastic all these numbers describe
- [Drying and Storing Filament](/printing/drying_and_storage/) — the first fix for a test that won't come out clean
- [Troubleshooting Prints](/printing/troubleshooting/) — from a failed print back to its cause
