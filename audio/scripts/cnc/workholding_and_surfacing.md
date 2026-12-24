---
title: "Workholding and Surfacing: Keeping the Stock Where the File Thinks It Is"
source: src/content/cnc/workholding_and_surfacing.md
---

Flux and Filament. C N C, Machine Control. Article one: Workholding and Surfacing. Keeping the Stock Where the File Thinks It Is.

[pause 1]

Partway through a job, the board shifts a millimetre sideways. The router doesn't notice: it carries on cutting at the coordinates in the file, so every cut after that moment lands a millimetre off, and the part is ruined by a pocket that runs into its outline.

A G-code file makes two promises on the stock's behalf. It assumes the stock stays exactly where work zero was set, and it assumes the stock's top surface is a flat plane, at a constant Z. Neither is the machine's job to check; it has no way to. That's the idea this article follows: workholding keeps the first promise, and a flat, surfaced spoilboard under the stock keeps the second.

## Idea one: locate, then hold.

A bit cutting along a line pushes the board sideways with every flute's bite, so the question is what stops the board from sliding. Engineering's answer, from the design of machining fixtures, separates two jobs.

Locating puts the work in the right position and orientation, against surfaces and pins.

And supporting keeps it there against the forces of the operation. It works in one of two ways: a positive stop, a fixed part that physically blocks movement, or friction.

For milling, positive stops are preferred over friction, because of the machine's vibration. A clamp pressing down holds by friction, and friction can let go. A stop block screwed to the spoilboard can't slip.

On a hobby router, that gives a simple layout. Screw two straight strips to the spoilboard at a right angle, as stops, push the board into the corner they make, and clamp it down along the other edges, with the part's toolpath running inside the board, clear of every clamp. The corner also locates the board: put the next board into the same corner, and it sits where the last one did, which helps when a job needs the same work zero twice.

## Idea two: clamps live in the toolpath's space.

Once the board is held, the holding itself becomes something to cut around. A clamp sits on top of the stock, so it takes up both area and height, and FreeCAD's model has no clamps in it: the toolpath doesn't know they're there.

Three habits keep the bit off them.

Place clamps outside the toolpath, with a margin wider than the bit's radius, since the path is the bit's centre.

Set Clearance Height and Safe Height above the tallest clamp, so rapid moves between cuts pass over them.

And trace the job before cutting. Universal G-code Sender's Outline action moves around the job's edge at the current Z: run it with Z above the clamps, and watch the bit's path against them.

## Idea three: a part cut free needs something to hold it.

A profile cut all the way through ends with the part loose. The clamps hold the board around it, not the part itself, and the last few millimetres of cut can throw the freed part into the bit. The fix is tabs: short bridges left uncut, that keep the part attached until it's cut free by hand.

Cutting through also means cutting a little past the stock, so the part comes out clean along its bottom edge. C N C Cookbook gives an example: for half-inch plywood, a cut six hundred thousandths of an inch deep, rather than five hundred. That extra depth goes into the board underneath, which is why a router table carries a spoilboard: a sacrificial sheet, often M D F, that exists to be cut into.

## Idea four: surfacing makes the spoilboard flat to the machine.

Each cut-through leaves a groove in the spoilboard, and in time, as C N C Cookbook puts it, the surface "isn't properly supporting the workpiece". Its guide recommends surfacing a new spoilboard too, before any grooves: a sheet laid on the table isn't automatically flat to the machine. Surfacing cuts a thin layer off the whole spoilboard with the machine's own motion, so the new surface is a plane at a constant Z, parallel to the travel of X and Y. Stock laid on it then sits at the same height everywhere, which matters most for the cuts that depend on depth, such as V-carving. The cutter's own passes define the new surface, so it's flat to the machine, whatever the table underneath is doing.

The job needs a wide, flat-bottomed surfacing bit, and on the DeWalt D W P six eleven, two limits apply: a quarter-inch shank, and the manual's maximum bit diameter of one and three-eighths inches. Surfacing bits are sold within that, such as one and an eighth inches, on a quarter-inch shank. C N C Cookbook's advice for running one:

Take light cuts: around an eighth of an inch deep, or a sixteenth if that's too much. Take more passes, rather than a deeper cut.

Step over about two-thirds of the cutter's diameter between passes: nineteen millimetres for a twenty-eight point six millimetre bit. The guide advises against both full and half diameter.

And arc into the cut from the edge, instead of plunging straight in, for less vibration.

In FreeCAD, the CAM workbench's Face operation is built for this: its documentation lists smoothing out "a rough stock surface" among its uses. Set its depth just below the deepest groove, and no deeper than it needs: every surfacing takes thickness the spoilboard won't get back.

## Where you might have seen this.

Surfacing a spoilboard is the router doing a thickness planer's job. A surfacing bit is also called a "planer bit", and the same pass can flatten a glued-up panel, such as an end-grain cutting board, that's too wide for a planer. The difference from a planer is the reference: a planer flattens against its own bed, while the router flattens to its own X and Y travel.

## Safety: big bits, clamps, and loose parts.

Workholding is a safety system as much as an accuracy one: a part that comes loose at spindle speed becomes a projectile.

Hold everything, and keep clear of the clamps. Check the bit's rated speed before using a large surfacing bit: its edge travels much faster than a small bit's at the same R P M, so run it no faster than its maker allows. Keep every clamp outside the toolpath and below Safe Height, and use tabs on any part cut free. If something shifts while the spindle is turning, stop the job; never reach in.

## Practice.

Four questions on holding stock, and surfacing the spoilboard. Try each one before the answer.

Question one. A board is held only by two clamps pressing down on it. Why does fixture design prefer adding a stop block, and where should it go?

[pause 4]

Clamps hold by friction, and vibration can make friction let go. A positive stop physically blocks movement, so it can't slip; milling fixtures prefer positive stops for that reason. Put stops against the edges the cutting force pushes the board toward: typically two strips at a right angle, forming a corner.

Question two. You surface a spoilboard six hundred millimetres wide with a one and an eighth inch bit, twenty-eight point six millimetres, stepping over two-thirds of its diameter. Roughly how many passes cover it?

[pause 6]

The step is two-thirds of twenty-eight point six: about nineteen millimetres. The first pass covers twenty-eight point six millimetres, and each pass after adds nineteen: about thirty-one passes. FreeCAD's Face operation works this out for you; the arithmetic shows why a wider bit saves so much time.

Question three. A spoilboard's deepest cut-through groove is zero point eight millimetres deep. How much should surfacing take off, and why not more?

[pause 4]

A little more than zero point eight millimetres, so the bottom of the deepest groove is gone: for example, one millimetre, in one light pass. Every surfacing thins the spoilboard permanently, so take only what removes the damage.

Question four. A job's toolpath runs within two millimetres of a clamp, and the bit is a quarter inch, six point three five millimetres. Is that clear?

[pause 4]

No. The toolpath is the path of the bit's centre, and the bit's edge reaches three point one seven five millimetres beyond it, past the clamp's edge. Move the clamp so the gap is more than the bit's radius, with a margin, and check with Outline before cutting.

## Quick recap.

Two promises: a G-code file assumes the stock never moves, and sits on a flat plane at a constant Z. The machine can't check either.

Locate and hold: stops locate the board and block it positively; clamps hold it down by friction. Milling fixtures prefer positive stops, because vibration loosens friction.

Clamps and the path: keep clamps outside the toolpath by more than the bit's radius, Clearance and Safe Height above them, and trace the job with Outline first.

Cut-through parts: use tabs. Cutting slightly past the stock is what a sacrificial spoilboard is for.

And surfacing: a wide flat bit cuts the spoilboard flat to the machine's travel, with light cuts, about an eighth of an inch or less, steps of about two-thirds of the diameter, and an arc in.

[pause 1]

With the stock held and the surface true, the job is ready to run. Next comes Running a Job: From Loaded File to Finished Cut in U G S.

That's the end of Workholding and Surfacing.
