---
date: "2026-12-22 12:00"
title: "How FDM Printing Works: Lines, Layers, and the Bond Between"
description: "A 3D printer draws with melted plastic, one line and one layer at a time. Why that makes a part weaker standing up, and why steep overhangs droop."
heading: "How FDM Printing Works"
level: Beginner
section: printing
deck:
  file: /downloads/printing/how_fdm_printing_works.apkg
  cards: 20
  blurb: "The line, the layer and the bond: how an extruder and hotend lay plastic, why one millimetre of filament becomes 32 of line, why parts are weakest between layers, overhangs, and orienting for the load."
  detail: "16 concept cards and 4 practice problems. They join your *Flux & Filament* deck under *3D Printing*, in *Printing Basics*, beside the cards from any other article you've added."
---

:::about
The first article in **Printing Basics**. No prior knowledge required; the examples use a Bambu Lab A1 mini and Bambu's own filament datasheets.
:::

Print the same test bar twice in PETG (polyethylene terephthalate glycol-modified, a tough everyday filament), once lying flat on the build plate and once standing on its end, and pull each one until it breaks. Bambu Lab did exactly that for its PETG HF filament: the flat bar held 34 megapascals (MPa) and the standing bar broke at 23 MPa, about two-thirds as much. Same plastic, same printer, same settings, same shape. The only difference was which way up it was printed.

That gap makes sense once printing is seen as three things stacked on each other:

1. **The line.** The printer melts plastic and lays it down as one thin line, the way a piping bag lays icing.
2. **The layer.** Lines side by side make a flat layer, a fraction of a millimetre thick; layers stacked make the part.
3. **The bond.** Each layer sticks to the one below only where hot plastic meets plastic that has already cooled.

A flat bar pulled end to end stretches along its lines. A standing bar pulled end to end pulls its layers apart, so it breaks at the bonds. This article builds each of the three ideas, then uses them to explain the strength gap, why a steep overhang droops, and how to orient a part so the printer works with them instead of against them.

The process has two names. **Fused deposition modelling** (FDM) was developed in 1988 by S. Scott Crump, a co-founder of Stratasys, which still owns the trademark on the acronym FDM. The open-source RepRap project coined **fused filament fabrication** (FFF) so the same process would have a name anyone could use. Bambu's printers, and almost every desktop printer, work this way.

## Idea One: The Line

Everything a printer makes is built from one kind of mark, a line of melted plastic. The machine's only job is to make that line the right size, in the right place.

<figure>
  <img src="/images/printing/how_fdm_printing_works/machine.svg" alt="One strand of filament from spool to part. The spool, at the left, feeds 1.75 mm filament through a tube to the extruder, a pair of gears on the toolhead that push it down. Below them the hotend, an orange heater block, melts it at 190 to 230 degrees Celsius for PLA and squeezes it out of a 0.4 mm nozzle, which lays it on the part growing on the build plate." width="760" loading="lazy">
  <figcaption>One strand, four stops: the spool holds it, the extruder pushes it, the hotend melts it, and the nozzle lays it down on the part.</figcaption>
</figure>

The plastic starts as **filament**: a long, solid strand 1.75 mm across, wound on a spool. Every Bambu filament is that size, as are most others. From the spool it travels to the **extruder**, a pair of toothed gears that grip the filament and push it forward. On the A1 mini the extruder rides on the toolhead right above the hotend (a **direct-drive** extruder), so the gears push the filament only a short way to the melt. They push it a precise amount, because the extruder meters the plastic as well as feeding it: the printer controls how much plastic comes out by controlling how far those gears turn.

The gears push the solid filament into the **hotend**, a metal block with a heater and a [temperature sensor](/electronics/temperature_sensors/) in it. For PLA (polylactic acid, the most common printing plastic), Bambu's datasheet gives 190 to 230 °C. The A1 mini's hotend can reach 300 °C, which leaves room for hotter plastics. The melted plastic has only one way out, the **nozzle**: a small brass or steel tip with a hole 0.4 mm across. The A1 mini ships with a 0.4 mm stainless steel nozzle, and 0.2, 0.6 and 0.8 mm nozzles are sold for finer or faster work.

What comes out of the nozzle isn't a 0.4 mm thread. The nozzle sits a fraction of a millimetre above the surface it's printing on and presses the melt flat as it moves, so the line comes out wider than it is tall. Bambu Studio, the slicer that prepares prints for Bambu's machines, defaults to lines 0.42 mm wide and 0.2 mm tall for a 0.4 mm nozzle.

### A Millimetre of Filament Is a Long Line

Squeezing a thick strand into a thin line stretches it out a long way, and the numbers show by how much.

<figure>
  <img src="/images/printing/how_fdm_printing_works/filament_to_line.svg" alt="Drawn to the same scale: a round filament cross-section 1.75 mm across, holding 2.41 square millimetres of plastic, and beside it a tiny flattened printed line 0.42 by 0.2 mm, holding 0.075 square millimetres. Below, a 1 mm stub of filament and a bar 32 times as long, labelled 32 mm of line." width="760" loading="lazy">
  <figcaption>The plastic in 1 mm of filament fills about 32 mm of printed line. The slicer works this out for every line it plans.</figcaption>
</figure>

A circle 1.75 mm across has an area of about 2.41 square millimetres. Slicers treat a printed line as a rectangle with rounded ends, which for a 0.42 × 0.2 mm line comes to about 0.075 square millimetres. Plastic isn't created or lost on the way through the nozzle, so every millimetre of filament pushed in becomes 2.41 ÷ 0.075 ≈ 32 mm of line coming out.

That ratio is how the printer controls the size of the line. To draw 32 mm of line, the slicer tells the extruder to push 1 mm of filament while the nozzle travels 32 mm. Push too little and the line comes out thin and gappy (**under-extrusion**); push too much and it bulges into blobs (**over-extrusion**). The calibration a printer runs on a new filament is mostly about getting that one ratio right.

## Idea Two: The Layer

One line on its own is a thin bead of plastic. The second idea is how lines add up to a solid object: side by side into a layer, then layer on layer.

<figure>
  <img src="/images/printing/how_fdm_printing_works/layers.svg" alt="A part drawn as a stack of nine green slabs, much thicker than real layers. The top slab shows two loops of wall around its edge and diagonal infill lines inside. A bracket on the side marks one layer as 0.2 mm. Labels: each layer is walls round the edge, then infill inside; then the bed drops or the head rises 0.2 mm and the next one starts; a 20 mm tall part is 100 layers." width="760" loading="lazy">
  <figcaption>A part is a stack of flat slices. In each one the printer draws the outline as walls, then fills the inside.</figcaption>
</figure>

The printer draws one layer at a time, moving the nozzle across the plate in two directions, left and right (the **X axis**) and front to back (the **Y axis**). In each layer it traces the part's outline first, usually two or more loops of line called **walls** (or perimeters), because those are what you see and touch. Then it fills the inside with **infill**: solid lines for the top and bottom few layers, and a sparse pattern in between, often around 15 percent, which saves plastic and time without making the part much weaker.

When a layer is done, the printer moves up exactly one layer height, along the vertical **Z axis**, and starts the next. Some printers lower the bed and others raise the nozzle; either way the gap between them grows by one layer, 0.2 mm at the default setting. The A1 mini has the layout Bambu Studio's machine profile calls "i3", after the Prusa i3 that made it common: the bed slides front to back for Y, the toolhead slides left and right along a beam for X, and the beam climbs for Z. A CNC router uses the same three axes, and [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) covers how a machine finds zero on each of them.

That's why a print takes hours. A part 20 mm tall at 0.2 mm per layer is 100 separate layers, each one drawn line by line, and something filling the A1 mini's full 180 mm of height would be 900. Thinner layers make the sloping and curved surfaces smoother, because each step between layers is smaller, but every halving of the layer height doubles the number of layers to draw.

Layer one is special, because it goes down on the **build plate**, a removable steel sheet with a textured or smooth coating, heated so the first layer stays soft enough to grip it. How warm depends on the plastic and the plate's coating: Bambu Studio's PLA profile for the A1 mini heats a textured PEI (polyetherimide) plate to 65 °C and a smooth cool plate to only 35 °C, and the A1 mini's plate can reach 80 °C. If the first layer doesn't stick, nothing above it has anything to stand on, which is why the first layer gets more attention than any other.

## Idea Three: The Bond Between Layers

The first two ideas describe a stack of lines. The third is what turns the stack into one solid part, and it's also where that part is weakest.

Melted plastic sticks to plastic. When a fresh line comes out of the nozzle at 220 °C and lands on the layer below, its heat softens the top surface of that layer for a moment, and the long molecules of the two mix at the boundary before both cool and set. PLA turns rigid below its **glass transition temperature**, 60 °C on Bambu's datasheet, so this mixing has a short window: the moment while the new line is still hot and the old one is warm.

A line has no such seam along its length. It's one continuous strand of plastic, set in one pass. The joint between layers is always the newest, briefest bond in the part, and that is the opening puzzle answered.

<figure>
  <img src="/images/printing/how_fdm_printing_works/strength.svg" alt="Bar chart from Bambu Lab's datasheets: tensile strength of test bars printed flat and standing up. PLA Basic: 35 MPa flat, 31 MPa standing, 89 percent of flat. PETG HF: 34 MPa flat, 23 MPa standing, 68 percent. TPU 95A HF: 27.3 MPa flat, 22.3 MPa standing, 82 percent." width="760" loading="lazy">
  <figcaption>The standing bars break between layers, where the plastic bonded in a brief window; the flat bars have to break whole lines.</figcaption>
</figure>

Bambu prints standard test bars both ways for every filament it sells, and the gap appears in all of them. A bar lying flat, pulled end to end, has its lines running along the pull, so it has to break the lines themselves. A bar standing up has its layers stacked across the pull, so it only has to separate one bond. How big the gap is depends on the plastic and how well it bonds: PLA Basic keeps 89 percent of its strength standing up, TPU (thermoplastic polyurethane, the flexible one) 82 percent, and PETG HF only 68 percent.

The bond is also why cooling is a balancing act. Every printer blows air at the fresh line through a **part-cooling fan**, so it sets quickly and holds its shape. The more the fan cools it, the less heat is left to fuse it to the layer below. Bambu's PLA datasheet simply says to turn the fan on; its PETG HF sheet allows only 0 to 60 percent fan, because PETG bonds better when it stays hot a little longer.

### Overhangs: A Layer Needs Something Underneath

The same three ideas explain the other classic printing problem. A layer can only bond to plastic directly underneath it, so a wall that leans outward is printing partly onto air.

<figure>
  <img src="/images/printing/how_fdm_printing_works/overhangs.svg" alt="Five small walls drawn as stacks of printed lines at 0, 30, 45, 55 and 70 degrees from vertical. Each line steps out over the one below: 0 percent of each line is on air at 0 degrees, 27 percent at 30, 48 percent at 45, 68 percent at 55, which is boxed as PLA Basic's limit, and at 70 degrees each line misses the one below entirely." width="760" loading="lazy">
  <figcaption>The further a wall leans, the more of each line lands on nothing. Past about 55° for PLA, too little is left underneath to hold it.</figcaption>
</figure>

In a wall leaning out at an angle from vertical, each layer sits a little further out than the one under it. With 0.2 mm layers the step is 0.2 mm times the tangent of the angle, so at 45° each 0.42 mm line hangs about halfway off the line below, and at 60° more than four-fifths of it is over air. Each line needs enough plastic beneath it to bond to before it cools; with too little, it sags, and the sag gets worse with every layer. Bambu's datasheet puts PLA Basic's limit, its **maximum overhang angle**, at 55° from vertical, and PETG HF's at about 70°.

Past that angle the slicer adds **supports**: a scaffold of thin, weakly bonded lines printed under the overhang, broken off afterwards. A short horizontal span between two walls, a **bridge**, is the one exception: the printer stretches each line across the gap like a rope between two posts, and PLA Basic manages bridges of up to 30 mm that way.

## Where You Might Have Seen This

Anyone who has piped icing onto a cake has done the line part by hand. Squeeze the bag harder and the line gets fatter; move faster and it thins out. A printer's extruder and motion system are doing the same balancing, but measured to a fraction of a millimetre. Plywood is the other half: it's strong in the directions its plies run and weak where they meet, which is why it splits along its layers and almost never across them.

## Orienting a Part

The strength gap has a practical side, and it's the most useful thing in this article. Before printing anything that has to take a load, decide which way the load will pull, and lay the part down so the load runs along its layers rather than across them.

A wall hook makes the case. Printed standing up, as it hangs, the hook's weight pulls its curve open across the layers, and it snaps at a layer line. Printed lying on its side, the same curve runs along the lines, and it holds much more. The slicer will print either; only the person setting up the print knows where the load will be.

Orientation also decides how many overhangs need support, how much of the part touches the plate, and which surfaces show layer lines. These pull in different directions, and [Orientation and Supports](/printing/orientation_and_supports/) weighs them against each other.

## Safety at the Printer

A printer is a slow machine, but it runs hot, and it runs unattended for hours.

The nozzle and heater block sit at 190 °C and up, far above what burns skin, and they stay hot for minutes after a print ends. The build plate can be at 80 °C. Lift a finished part off once the plate has cooled, and keep fingers off the toolhead while the printer is running or heating. Melting plastic also releases a mixture of vapours, known as volatile organic compounds (VOCs), and ultrafine particles small enough to be breathed in like a gas. UL Research Institutes' guidance ranks the common filaments ABS (acrylonitrile butadiene styrene) highest, then nylon, then PLA, and recommends PLA where possible, a room with good fresh air (a local exhaust fan above the printer if you can), the lowest temperature the filament allows, and not hovering over a running print to watch it. Put the printer somewhere you don't sleep, and treat ventilation as part of the setup.

:::warning[Unattended Printing]
A printer that runs overnight is a heater running overnight. Keep it on a non-flammable surface, away from curtains and paper, and keep its firmware updated, since thermal-runaway protection (which shuts the heater off if the temperature reading stops making sense) lives in the firmware.
:::

## Practice

These use the article's numbers: lines 0.42 × 0.2 mm, so about 32 mm of line per millimetre of filament, and PLA at 1.24 grams per cubic centimetre (Bambu's datasheet).

::::question[1. How Long Is the Line?]{collapsed}
The slicer says a part needs 4.5 m of filament. About how long is the line the printer draws?

:::tip[Solution]{collapsed}
Every millimetre of filament becomes about 32 mm of line, so the line is about 4.5 m × 32 ≈ **144 m** long. (With the unrounded ratio, 31.9, it's 143.5 m.) That's the length the nozzle actually lays down, not counting the moves between lines where it extrudes nothing.
:::
::::

::::question[2. How Heavy Is It?]{collapsed}
What does that 4.5 m of 1.75 mm PLA weigh?

:::tip[Solution]{collapsed}
The filament's cross-section is about 2.405 mm², so 4,500 mm of it is 2.405 × 4,500 ≈ 10,820 mm³, or 10.8 cm³. At 1.24 g/cm³ that's about **13.4 g**. Slicers show both numbers, and the weight is what tells you how much of a 1 kg spool a print will use: this one would use about 1.3 percent of it.
:::
::::

::::question[3. Finer Layers]{collapsed}
A part is 36 mm tall. How many layers does it take at 0.2 mm, and at 0.12 mm? What does the finer setting buy, and what does it cost?

:::tip[Solution]{collapsed}
36 ÷ 0.2 = **180 layers**, and 36 ÷ 0.12 = **300 layers**. The finer setting makes each step between layers smaller, so curved and sloping surfaces look smoother. It costs time: two-thirds more layers, each one drawn line by line, so the print takes much longer.
:::
::::

::::question[4. Which Way Up?]{collapsed}
A shelf bracket is an L shape: one arm screws to the wall, the other holds the shelf, and the load bends it at the corner. Should it be printed with the L standing up, or lying flat on its side?

:::tip[Solution]{collapsed}
**Lying flat on its side**, so the L shape is drawn in every layer. Then the bending at the corner runs along the lines, and the part has to break whole lines to fail. Standing up, the corner's layers would be stacked across the bend, and it would split at a layer line, where PETG, for example, has only about 68 percent of its flat strength.
:::
::::

::::question[5. Will It Need Support?]{collapsed}
A PLA part has a chamfer under a ledge, leaning out 45° from vertical, and a second one at 65°. Which one can print without support?

:::tip[Solution]{collapsed}
At 45° each line hangs about 48 percent off the one below (0.2 × tan 45° ÷ 0.42), inside PLA Basic's 55° limit, so it **prints without support**. At 65° each line steps out 0.2 × tan 65° ≈ 0.43 mm, more than its own 0.42 mm width, so it misses the line below entirely: it **needs support**, or the part needs turning so that surface faces up.
:::
::::

## Quick Recap

:::recap
- **One line, metered**
  The extruder pushes filament into the hotend; the nozzle lays it as a line about 0.42 × 0.2 mm.
- **1 mm in, 32 mm out**
  Plastic in equals plastic out, so the slicer sets the line's size by how far it pushes the filament.
- **Layers stack along Z**
  Walls, then infill, then up one layer height. 20 mm at 0.2 mm is 100 layers.
- **The bond is the weak spot**
  Layers fuse only in a brief hot window. Standing bars break at 68 to 89 percent of flat ones.
- **Overhangs need plastic underneath**
  Past about 55° (PLA), each line is mostly on air. Supports or a new orientation fix it.
- **Orient for the load**
  Lay a part so the force runs along its layers, not across them.
:::

::flashcards

## What's Next

Every number in this article came from one plastic's datasheet, and each plastic sets its own. **[Filament Materials](/printing/filament_materials/)** compares PLA, PETG and TPU: the temperatures they need, the heat they survive, and which one fits which job.

## Further Reading

**Datasheets**

- [Bambu PLA Basic Technical Data Sheet](https://cdn.shopify.com/s/files/1/0584/7236/6216/files/Bambu_PLA_Basic_Technical_Data_Sheet_bf3411ce-be39-4db7-9669-1b4671d2196b.pdf?v=1734060943) — temperatures, the 55° overhang limit, and the flat and standing test results
- [Bambu PETG HF Technical Data Sheet](https://cdn.shopify.com/s/files/1/0584/7236/6216/files/Bambu_PETG_HF_Technical_Data_Sheet.pdf) — the 34 and 23 MPa bars from the opening, and its fan range
- [Bambu TPU 95A HF Technical Data Sheet](https://cdn.shopify.com/s/files/1/0584/7236/6216/files/Bambu_TPU_95A_HF_Technical_Data_Sheet.pdf) — the flexible filament's numbers
- [Bambu Lab A1 mini Technical Specifications](https://bambulab.com/en/a1-mini/tech-specs) — build volume, nozzle, and hotend and plate temperatures

**Safety**

- [3D Printer Safety: 10 Ways to Promote Healthy Indoor Air Quality — UL Chemical Insights](https://chemicalinsights.ul.org/wp-content/uploads/2026/04/3DP_Handout_Top_10_082724.pdf) — what printers release, which filaments release more, and how to place and ventilate a printer

**Deep Dives**

- [Fused Filament Fabrication — Wikipedia](https://en.wikipedia.org/wiki/Fused_filament_fabrication) — the history of FDM and FFF, Stratasys's trademark, and the RepRap project
