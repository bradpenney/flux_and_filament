---
date: "2026-12-22 17:00"
title: "Slicing: How a 3D Model Becomes Walls, Infill, and G-code"
description: "What a slicer decides for every layer: walls, solid top and bottom, sparse infill, supports, and the G-code moves that lay them, in Bambu Studio's defaults."
heading: "Slicing"
level: Beginner
section: printing
deck:
  file: /downloads/printing/slicing.apkg
  cards: 16
  blurb: "How a slicer turns a model into moves: layers and outlines, walls, shells and sparse infill, the seam, support thresholds measured from horizontal, and the E in a G1 move."
  detail: "12 concept cards and 4 practice problems. They join your *Flux & Filament* deck under *3D Printing*, in *Printing Basics*, beside the cards from any other article you've added."
---

:::about
The third article in **Printing Basics**. It builds on [How FDM Printing Works](/printing/how_fdm_printing_works/) and [Filament Materials](/printing/filament_materials/); the settings are Bambu Studio's defaults for the A1 mini, read from its published profiles.
:::

A 20 mm test cube printed with Bambu Studio's default settings is about two-thirds air. It looks and feels solid, but by those settings' own numbers it holds about 2.7 cm³ of plastic in its 8 cm³, roughly 3.3 g of PLA (polylactic acid). Stranger still, nearly half of that plastic is in two thin loops around the outside, less than a millimetre thick.

Both facts are decisions, and the program that makes them is the **slicer**. A 3D model is only a description of a shape's surface; a printer needs a list of moves. In between, the slicer answers the same questions for every layer of every print:

1. **Where are the edges?** It cuts the model into layers and finds each layer's outline.
2. **What fills them?** It decides how much of each layer is solid plastic, how much is a sparse lattice, and how much is air.
3. **What holds up an overhang?** It finds the surfaces that would print onto air, and decides whether to build support under them.

Then it writes the answers out as **G-code**, the plain-text list of moves the printer runs line by line. This article walks through those three questions, then the G-code, using the settings Bambu Studio's "0.20mm Standard" profile for the A1 mini uses; the P2S's standard profile matches it in every setting used here. The cube's two-thirds of air comes out of the second question.

## Question One: Where Are the Edges?

A model arrives as a file describing its surface: usually an STL file (a mesh of small triangles) or a 3MF file (the same kind of mesh, plus colours and print settings). The slicer's first job is to turn that surface into layers.

<figure>
  <img src="/images/printing/slicing/layers.svg" alt="A cone 20 mm tall cut by horizontal planes, with three of the cuts outlined: near the base the outline is a large circle, halfway up a smaller one, and near the tip a tiny one. Beside the cone the three outlines are drawn as seen from above, labelled layer 15, layer 50 and layer 82." width="760" loading="lazy">
  <figcaption>Every layer is the outline where a flat plane cuts the model. A cone gives a stack of shrinking circles.</figcaption>
</figure>

It does this by cutting the model with a flat plane at each layer height, every 0.2 mm in the standard profile, and keeping the outline where the plane meets the surface. A 20 mm cone sliced this way becomes 100 circles, each a little smaller than the one below. A hollow shape, like a mug, gives each layer an outer outline and an inner one, and the plastic goes between them.

The **layer height** is the first setting that matters. Bambu Studio's own description of it is the whole trade in one line: "Smaller layer height means more accurate and more printing time." For the A1 mini's standard 0.4 mm nozzle, Bambu Studio's profiles run from 0.08 mm ("Extra Fine") to 0.28 mm ("Extra Draft"). The first layer has a height of its own, and Bambu Studio's note on it is that a slightly thicker first layer grips the build plate better.

## Question Two: What Fills Them?

An outline is only a boundary. The second question, and the one that decides how strong, heavy and slow a print is, is what goes inside it.

<figure>
  <img src="/images/printing/slicing/cutaway.svg" alt="A 20 mm cube cut through its middle, drawn to scale. Across the top, 5 solid layers, 1.0 mm in all; across the bottom, 3 solid layers, 0.6 mm. Down each side, a wall 0.87 mm thick made of 2 loops. Inside, vertical columns of infill about 6 mm apart, a 15 percent grid, with air between them." width="760" loading="lazy">
  <figcaption>The default cube, to scale. The outside is a thin closed shell: walls round every layer and solid layers top and bottom. The inside is mostly air, crossed by a sparse grid.</figcaption>
</figure>

Bambu Studio fills each layer in three kinds of plastic:

- **Walls** run round every outline, every layer. The standard profile uses two **wall loops**: an outer line 0.42 mm wide, the one you see and touch, and an inner one 0.45 mm wide behind it, 0.87 mm of wall in all.
- **Solid shells** close the top and bottom. The profile prints the top 5 layers and the bottom 3 solid, edge to edge. A top needs more layers than a bottom, because it's printed over sparse infill and has to bridge the gaps between infill lines before it can come out flat.
- **Sparse infill** fills the rest: a lattice, not a solid. The standard profile uses a **grid** at 15 percent density, which Bambu Studio defines as "100% means solid throughout". At 15 percent, with 0.45 mm lines, the grid's lines are about 6 mm apart.

The grid is printed the same way every layer, so in the cutaway its lines stack straight up into thin vertical walls. That's what holds the top shell up while it's being printed.

<figure>
  <img src="/images/printing/slicing/budget.svg" alt="A bar showing where the 20 mm cube's volume goes at the default settings, as an estimate: walls 15 percent, top and bottom 7 percent, infill 12 percent, air 67 percent. Below: plastic 2.7 cubic centimetres, about 3.3 grams of PLA; the two wall loops alone are 45 percent of it." width="760" loading="lazy">
  <figcaption>Estimated from the profile's settings. The walls cost the most plastic, because they're the only part that's printed solid in every layer.</figcaption>
</figure>

That's the opening puzzle answered. Add up the walls, shells and grid for a 20 mm cube with these settings and they come to about 2.7 cm³ of plastic in the cube's 8 cm³, so about two-thirds of it is air. The walls are the biggest share of the plastic, about 45 percent, because they're the only part that's solid in all 100 layers. (This is an estimate from the settings, not a slicer's output; real slicers overlap lines slightly and trim the infill path, so the slicer's own number will differ a little.)

It also explains which settings make a part stronger. Most of a printed part's strength is in its shell, so for a part that has to take a load, more walls usually help more than more infill. Doubling the infill to 30 percent in this cube adds about a third more plastic, and the grid's lines move to 3 mm apart, but the shell the load mostly bears on stays the same.

### The Seam

Each wall loop has to start and end somewhere, and that point leaves a small mark, the **seam**. Bambu Studio's setting for it is the seam position, "the start position to print each part of outer wall", and the standard profile uses **aligned**: each layer's seam is placed above the last, so the marks form one neat vertical line on the part rather than a scatter of blemishes. Rotating a part in the slicer so that line falls on a corner or the back hides it.

## Question Three: What Holds Up an Overhang?

The third question is the overhang problem from [How FDM Printing Works](/printing/how_fdm_printing_works/#overhangs-a-layer-needs-something-underneath): a layer needs plastic under it, and some surfaces have none.

Bambu Studio's support settings use a different convention from that article, which matters when reading them. The article measured an overhang from **vertical**, as Bambu's datasheets do. The slicer's **threshold angle** measures the slope of the surface up from **horizontal**: its definition is "Support will be generated for overhangs whose slope angle is below the threshold."

<figure>
  <img src="/images/printing/slicing/threshold.svg" alt="An overhanging surface drawn at 30 degrees of slope above horizontal, with a second arc showing the same surface is 60 degrees from vertical. Labels: Bambu Studio's threshold adds support below 30 degrees of slope; measured from vertical, as in the first article, that is 60 degrees, past PLA's 55 degree limit." width="760" loading="lazy">
  <figcaption>One surface, two numbers. The slicer counts slope up from horizontal; the datasheets count lean out from vertical. They always add up to 90°.</figcaption>
</figure>

The standard profile's threshold is 30° of slope, which is 60° from vertical. Anything leaning further than that gets support. That's a little more generous than PLA Basic's datasheet, which gives 55° from vertical as the limit, so a surface between 55° and 60° from vertical won't be supported by default and may print a little rough.

Two more defaults matter here. **Supports are off** in the standard profile (`enable_support` is 0), so they have to be switched on for a model that needs them. And the support type is **tree(auto)**: instead of a solid block under the overhang, the slicer grows thin branches up from the plate that spread out to hold it. "Auto" means the slicer finds the overhangs itself; the manual types only support the areas you mark.

## From Settings to G-code

Once every layer's walls, shells, infill and supports are planned, the slicer writes them out as G-code. It's the same language computer numerical control (CNC) machines run, and [Reading G-code](/cnc/reading_gcode_basics/) explains its structure; a printer adds one more letter. A CNC router's G-code comes from the same kind of planning in reverse, deciding what a cutter takes away instead of what a nozzle adds ([CAM Basics](/cnc/cam_basics/)).

Printing moves are `G1` moves, with X and Y for where the nozzle goes, F for its speed in millimetres per minute, and **E** for the extruder: how far to push the filament during the move. Using the numbers from [How FDM Printing Works](/printing/how_fdm_printing_works/), a 0.42 × 0.2 mm line needs about 1 mm of filament for every 32 mm of travel, so a straight 32 mm stretch of outer wall, at the profile's 200 mm/s, would be:

```gcode
G1 X42 Y20 E1.003 F12000 ; 32 mm of outer wall: push 1.003 mm of filament, at 200 mm/s
```

The A1 mini's start-up G-code, the block Bambu Studio puts at the front of every print, sets the extruder to relative mode with `M83`, so each E is the amount to push during that move alone. Every line of a print is some version of that sentence: go here, this fast, pushing this much.

The profile sets a speed for each kind of line, and the differences show its priorities. The outer wall, the one you see, runs at 200 mm/s; the inner wall behind it at 300 mm/s; sparse infill at 270 mm/s, still within the plastic's limit (PLA's 21 mm³/s in [Filament Materials](/printing/filament_materials/) allows about 280 mm/s for a line this size); the first layer at only 50 mm/s, so it has time to grip the plate; and travel moves, which extrude nothing, at 700 mm/s.

## Where You Might Have Seen This

A loaf of sliced bread is a slicer's first step done by hand: every slice is one layer's outline, and stacking them back up rebuilds the loaf. Corrugated cardboard is the second step: two thin flat sheets with a sparse zig-zag between them, stiff and light because almost all of it is air. A printed part with walls, shells and 15 percent infill is built on the same idea.

## Practice

These use the standard profile's settings: 0.2 mm layers, 0.45 mm infill lines, 5 top layers with a 1.0 mm minimum top thickness, a 30° support threshold, and the article's 32 mm of line per millimetre of filament.

::::question[1. Denser Infill]{collapsed}
How far apart are the grid's lines at 30 percent infill instead of 15?

:::tip[Solution]{collapsed}
Grid lines run in two directions, so at density d with lines w wide each direction's lines are 2w ÷ d apart. At 30 percent: 2 × 0.45 ÷ 0.30 = **3 mm**, half the 6 mm of the default. Doubling the density halves the spacing.
:::
::::

::::question[2. Finer Layers, Thicker Top]{collapsed}
Switch the cube to 0.12 mm layers but keep 5 top layers. How thick is the top, and what does Bambu Studio do about it?

:::tip[Solution]{collapsed}
5 × 0.12 = 0.6 mm, thinner than the profile's 1.0 mm top shell thickness. Bambu Studio's rule is that when the layers come out "thinner than top shell thickness, the top shell layers will be increased", so it prints ⌈1.0 ÷ 0.12⌉ = **9 top layers** (1.08 mm). The minimum thickness keeps a fine-layer print from getting a thin, see-through top.
:::
::::

::::question[3. Will It Get Support?]{collapsed}
With supports switched on, does a surface leaning 50° from vertical get support? One leaning 65°?

:::tip[Solution]{collapsed}
Convert to slope from horizontal: 90° − 50° = 40°, which is above the 30° threshold, so **no support**; it's within PLA's 55° limit too. 90° − 65° = 25°, below the threshold, so it **gets support**, which it needs: at 65° from vertical each line misses the one below entirely.
:::
::::

::::question[4. Write the Move]{collapsed}
Write the G-code for a straight 64 mm line of outer wall at 200 mm/s, ending at X = 74, Y = 20, with relative extrusion.

:::tip[Solution]{collapsed}
E is 64 ÷ 31.9 ≈ 2.007 mm of filament, and F is in millimetres per minute: 200 × 60 = 12,000.

```gcode
G1 X74 Y20 E2.007 F12000
```
:::
::::

::::question[5. What Does 30 Percent Cost?]{collapsed}
By the article's estimate the default cube has about 2.65 cm³ of plastic, 0.92 cm³ of it infill. How much plastic does it take at 30 percent infill, and roughly how much stronger will it be under a load on its sides?

:::tip[Solution]{collapsed}
Doubling the density doubles the infill: 2.65 + 0.92 ≈ **3.57 cm³**, about 35 percent more plastic and a longer print. It won't be anything like 35 percent stronger against a sideways load, because that load is carried mostly by the walls and shells, which haven't changed. A third wall loop is usually the better spend.
:::
::::

## Quick Recap

:::recap
- **A slicer turns surfaces into moves**
  It cuts the model into layers, fills each one, and writes G-code.
- **Every layer is an outline**
  One flat cut every 0.2 mm in the standard profile.
- **Shell outside, lattice inside**
  2 wall loops, 5 solid top and 3 bottom layers, 15 percent grid infill.
- **A default cube is about two-thirds air**
  And the walls hold about 45 percent of its plastic.
- **Support angles count from horizontal**
  The 30° threshold is 60° from vertical. Supports are off until you turn them on.
- **G-code adds E**
  G1 moves carry how much filament to push; the A1 mini runs them in relative mode.
:::

::flashcards

## What's Next

The slicer finds the overhangs, but which way up the part sits decides how many there are. **[Orientation and Supports](/printing/orientation_and_supports/)** weighs strength, supports, plate contact and clean faces, and what Bambu Studio's auto-orient does and doesn't consider.

## Further Reading

**Bambu Studio**

- [Bambu Studio's process profiles](https://github.com/bambulab/BambuStudio/tree/9d78c04efd9d0bb9354c1b7ee547a291c5d9f50e/resources/profiles/BBL/process) — "0.20mm Standard @BBL A1M" and the shared profiles it inherits from
- [Bambu Studio's setting definitions](https://github.com/bambulab/BambuStudio/blob/9d78c04efd9d0bb9354c1b7ee547a291c5d9f50e/src/libslic3r/PrintConfig.cpp) — the source of every quoted setting description

**Related Articles**

- [How FDM Printing Works](/printing/how_fdm_printing_works/) — lines, layers and overhangs, the problems slicing solves
- [Orientation and Supports](/printing/orientation_and_supports/) — choosing which way up, and the support settings that remain
- [Filament Materials](/printing/filament_materials/) — the volumetric speed limits behind the profile's speeds
- [Reading G-code](/cnc/reading_gcode_basics/) — the language the slicer writes, from the CNC side
- [CAM Basics](/cnc/cam_basics/) — the CNC router's slicer: FreeCAD planning where a cutter's centre goes
