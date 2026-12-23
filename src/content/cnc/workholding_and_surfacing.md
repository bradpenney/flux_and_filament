---
date: "2026-12-22 19:15"
title: "Workholding and Surfacing: Keeping the Stock Where the File Thinks It Is"
description: "A G-code file assumes the stock never moves and sits on a flat plane. Stops and clamps keep it put; surfacing the spoilboard makes the plane true."
heading: "Workholding and Surfacing"
level: Beginner
section: cnc
deck:
  file: /downloads/cnc/workholding_and_surfacing.apkg
  cards: 13
  blurb: "Stops and clamps, keeping clamps out of the toolpath, tabs and the sacrificial spoilboard, and surfacing the spoilboard flat to the machine."
  detail: "11 concept cards and 2 practice problems. They join your *Flux & Filament* deck under *CNC*, in *Machine Control*, beside the cards from any other article you've added."
---

:::about
Builds on [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) (work zero) and [CAM Basics](/cnc/cam_basics/) (heights, tabs, and why clamps aren't in the model).
:::

Partway through a job, the board shifts a millimetre sideways. The router doesn't notice: it carries on cutting at the coordinates in the file, so every cut after that moment lands a millimetre off, and the part is ruined by a pocket that runs into its outline.

A G-code file makes two promises on the stock's behalf. It assumes the stock stays exactly where work zero was set, and it assumes the stock's top surface is a flat plane at a constant Z. Neither is the machine's job to check; it has no way to. That's the idea this article follows: **workholding** keeps the first promise, and a flat, **surfaced spoilboard** under the stock keeps the second.

## Idea One: Locate, Then Hold

A bit cutting along a line pushes the board sideways with every flute's bite, so the question is what stops the board from sliding. Engineering's answer, from the design of machining fixtures, separates two jobs. Wikipedia's article on fixtures sums up the textbook view:

- **Locating** puts the work in the right position and orientation, against surfaces and pins.
- **Supporting** keeps it there against the forces of the operation, and it works in one of two ways: a **positive stop**, a fixed part that physically blocks movement, or **friction**.

For milling, the same article says, "positive stops are preferred over friction" because of the machine's vibration. A clamp pressing down holds by friction, and friction can let go. A stop block screwed to the spoilboard can't slip.

<figure>
  <img src="/images/cnc/workholding_and_surfacing/holding.svg" alt="Plan view of stock held on a spoilboard. Two stop blocks fixed to the spoilboard form an L against two edges of the board, so the board can't be pushed past them. Clamps on the other two sides press the board down and hold it by friction. The part's toolpath runs inside the board, clear of every clamp." width="900" loading="lazy">
  <figcaption>Stops against two edges, clamps on the others, and the toolpath inside them all.</figcaption>
</figure>

On a hobby router that gives a simple layout. Screw two straight strips to the spoilboard at a right angle as stops, push the board into the corner they make, and clamp it down along the other edges. The corner also locates the board: put the next board into the same corner and it sits where the last one did, which helps when a job needs the same work zero twice.

## Idea Two: Clamps Live in the Toolpath's Space

Once the board is held, the holding itself becomes something to cut around. A clamp sits on top of the stock, so it takes up both area and height, and [CAM Basics](/cnc/cam_basics/) points out that FreeCAD's model has no clamps in it: the toolpath doesn't know they're there.

Three habits keep the bit off them:

- **Place clamps outside the toolpath**, with a margin wider than the bit's radius, since the path is the bit's centre.
- **Set Clearance Height and Safe Height above the tallest clamp**, so rapid moves between cuts pass over them.
- **Trace the job before cutting.** [Running a Job](/cnc/running_a_job/) describes UGS's Outline action, which moves around the job's edge at the current Z: run it with Z above the clamps and watch the bit's path against them.

## Idea Three: A Part Cut Free Needs Something to Hold It

A profile cut all the way through ends with the part loose. The clamps hold the board around it, not the part itself, and the last few millimetres of cut can throw the freed part into the bit. [CAM Basics](/cnc/cam_basics/) covers the fix: **tabs**, short bridges left uncut, keep the part attached until it's cut free by hand.

Cutting through also means cutting a little past the stock, so the part comes out clean along its bottom edge. CNCCookbook gives an example: for 1/2-inch plywood, a cut 0.600 inch deep rather than 0.500. That extra depth goes into the board underneath, which is why a router table carries a **spoilboard**, a sacrificial sheet (often MDF, medium-density fibreboard) that exists to be cut into.

## Idea Four: Surfacing Makes the Spoilboard Flat to the Machine

Each cut-through leaves a groove in the spoilboard, and in time, as CNCCookbook puts it, the surface "isn't properly supporting the workpiece". Its guide recommends surfacing a new spoilboard too, before any grooves: a sheet laid on the table isn't automatically flat to the machine. **Surfacing** cuts a thin layer off the whole spoilboard with the machine's own motion, so the new surface is a plane at a constant Z, parallel to the travel of X and Y. Stock laid on it then sits at the same height everywhere, which matters most for the cuts that depend on depth, such as [V-carving](/cnc/v_carving/).

<figure>
  <img src="/images/cnc/workholding_and_surfacing/surfacing.svg" alt="Surfacing a spoilboard. In plan, a 28.6 mm (1-1/8 inch) cutter runs back and forth in overlapping passes, each 19 mm, two-thirds of its diameter, from the last. In section, the old surface has cut-through grooves and a slight slope; the new surface is one plane, cut just below the deepest groove and parallel to the machine's travel." width="900" loading="lazy">
  <figcaption>The cutter's own passes define the new surface, so it's flat to the machine whatever the table underneath is doing.</figcaption>
</figure>

The job needs a wide, flat-bottomed **surfacing bit**, and on the DeWalt DWP611 two limits from [Router Bits](/cnc/router_bits/) apply: a 1/4-inch shank, and the manual's maximum bit diameter of 1-3/8 inch (34.9 mm). Surfacing bits are sold within that, such as 1-1/8 inch (28.6 mm) on a 1/4-inch shank. CNCCookbook's advice for running one:

- **Take light cuts:** around 1/8 inch (3.2 mm) deep, or 1/16 inch (1.6 mm) if that's too much. Take more passes rather than a deeper cut.
- **Step over about two-thirds of the cutter's diameter** between passes, 19 mm for a 28.6 mm bit. The guide advises against both full and half diameter.
- **Arc into the cut** from the edge instead of plunging straight in, for less vibration.

In FreeCAD, the CAM workbench's **Face** operation is built for this: its documentation lists smoothing out "a rough stock surface" among its uses. Set its depth just below the deepest groove, and no deeper than it needs: every surfacing takes thickness the spoilboard won't get back.

## Where You Might Have Seen This

Surfacing a spoilboard is the router doing a thickness planer's job. CNCCookbook notes that a surfacing bit is also called a "planer bit", and that the same pass can flatten a glued-up panel, such as an end-grain cutting board, that's too wide for a planer. The difference from a planer is the reference: a planer flattens against its own bed, while the router flattens to its own X and Y travel.

## Safety: Big Bits, Clamps and Loose Parts

Workholding is a safety system as much as an accuracy one: a part that comes loose at spindle speed becomes a projectile.

:::danger[Hold Everything, and Keep Clear of the Clamps]
Check the bit's rated speed before using a large surfacing bit: its edge travels much faster than a small bit's at the same RPM, so run it no faster than its maker allows. Keep every clamp outside the toolpath and below Safe Height, and use tabs on any part cut free. Stop the job, never reach in, if something shifts while the spindle is turning.
:::

## Practice

Four questions on holding stock and surfacing the spoilboard.

::::question[1. Stops or Clamps?]{collapsed}
A board is held only by two clamps pressing down on it. Why does fixture design prefer adding a stop block, and where should it go?

:::tip[Solution]{collapsed}
Clamps hold by **friction**, and vibration can make friction let go. A **positive stop** physically blocks movement, so it can't slip; Wikipedia's fixture article notes that milling fixtures prefer positive stops for that reason. Put stops against the edges the cutting force pushes the board toward, typically two strips at a right angle forming a corner.
:::
::::

::::question[2. How Many Passes?]{collapsed}
You surface a spoilboard 600 mm wide with a 1-1/8-inch (28.6 mm) bit, stepping over two-thirds of its diameter. Roughly how many passes cover it?

:::tip[Solution]{collapsed}
Step = 28.6 × 2 ÷ 3 = 19.05 mm. The first pass covers 28.6 mm, and each pass after adds 19.05 mm: 1 + (600 − 28.6) ÷ 19.05 = 1 + 30.0 = about **31 passes**. FreeCAD's Face operation works this out for you; the arithmetic shows why a wider bit saves so much time.
:::
::::

::::question[3. How Deep to Surface?]{collapsed}
A spoilboard's deepest cut-through groove is 0.8 mm deep. How much should surfacing take off, and why not more?

:::tip[Solution]{collapsed}
A little more than **0.8 mm**, so the bottom of the deepest groove is gone, for example 1 mm, in one light pass. Every surfacing thins the spoilboard permanently, so take only what removes the damage.
:::
::::

::::question[4. The Clamp the Toolpath Didn't See]{collapsed}
A job's toolpath runs within 2 mm of a clamp, and the bit is 1/4 inch (6.35 mm). Is that clear?

:::tip[Solution]{collapsed}
**No.** The toolpath is the path of the bit's **centre**, and the bit's edge reaches 3.175 mm beyond it, past the clamp's edge. Move the clamp so the gap is more than the bit's radius, with a margin, and check with Outline before cutting.
:::
::::

## Quick Recap

:::recap
- **Two promises**
  A G-code file assumes the stock never moves and sits on a flat plane at constant Z. The machine can't check either.
- **Locate and hold**
  Stops locate the board and block it positively; clamps hold it down by friction. Milling fixtures prefer positive stops because vibration loosens friction.
- **Clamps and the path**
  Keep clamps outside the toolpath by more than the bit's radius, Clearance and Safe Height above them, and trace the job with Outline first.
- **Cut-through parts**
  Use tabs; cutting slightly past the stock is what a sacrificial spoilboard is for.
- **Surfacing**
  A wide flat bit cuts the spoilboard flat to the machine's travel: light cuts (about 1/8 inch or less), steps of about two-thirds of the diameter, an arc in. On a DWP611: 1/4-inch shank, at most 1-3/8 inch across.
:::

::flashcards

## What's Next

With the stock held and the surface true, the job is ready to run. **[Running a Job](/cnc/running_a_job/)** takes a G-code file from loaded to finished in Universal Gcode Sender: homing, zeroing, checking, starting, pausing, and stopping safely.

## Further Reading

**Official Documentation**

- [FreeCAD CAM MillFace](https://wiki.freecad.org/CAM_MillFace) — the Face operation, for surfacing stock or a spoilboard

**Deep Dives**

- [Fixture (tool) (Wikipedia)](https://en.wikipedia.org/wiki/Fixture_(tool)) — locating and supporting, positive stops and friction
- [Spoilboard Cutter (CNCCookbook)](https://www.cnccookbook.com/spoilboard-cutter) — why and how to surface a spoilboard, with depth and stepover advice

**Related Articles**

- [CAM Basics](/cnc/cam_basics/) — Clearance Height and tabs
- [Running a Job](/cnc/running_a_job/) — tracing the job's outline before cutting
- [V-Carving](/cnc/v_carving/) — the cut that depends most on a flat surface
- [A First Project](/cnc/first_project/) — sizing a board around its clamps, and tabs on a real job
- [Orientation and Supports](/printing/orientation_and_supports/) — the 3D printer's version: setting a part down on the plate
