---
date: "2026-12-23 13:30"
title: "Designing for Print: Edges, Holes, Fits and Walls That Print Well"
description: "Drawing your own parts for a 3D printer: chamfers over fillets, holes that print small, clearance for parts that move, walls in line widths, and hollow resin."
heading: "Designing for Print"
level: Beginner
section: printing
deck:
  file: /downloads/printing/design_for_print.apkg
  cards: 12
  blurb: "Chamfers over fillets, holes that print small, clearance for parts that move, walls in line widths, and hollow resin parts."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *3D Printing*, in *Printing Basics*, beside the cards from any other article you've added."
---

:::about
The last article in **Printing Basics**, for when the models start being your own. It builds on [How FDM Printing Works](/printing/how_fdm_printing_works/#overhangs-a-layer-needs-something-underneath) (overhangs), [Slicing](/printing/slicing/) (walls and line widths) and [Orientation and Supports](/printing/orientation_and_supports/), and for resin, [How Resin Printing Works](/printing/how_resin_printing_works/).
:::

A model downloaded from a library has usually been drawn by someone who knew how it would print. A part you draw yourself hasn't, and the problems show up in predictable places: a rounded edge that sags, a screw that won't go into its hole, two parts drawn to fit exactly that don't fit at all, a wall too thin to print.

Each of these has a design rule that avoids it, and each rule comes from how a printer lays plastic, which the earlier articles explain. Four ideas cover most of it:

1. **Shape the part for the layers.** Edges facing down get chamfers, not fillets, and spans stay short.
2. **Holes print small.** Draw them knowing that, and correct for it in the slicer.
3. **Parts that fit need a gap.** Nothing drawn to the exact same size slides together.
4. **Size walls and pins in line widths.** A wall is made of whole lines, and a thin pin is only walls.

A fifth section covers the same thinking for resin, where the rules are different.

## Idea One: Shape the Part for the Layers

The overhang rules from [How FDM Printing Works](/printing/how_fdm_printing_works/#overhangs-a-layer-needs-something-underneath) become design rules once you're the one drawing the surfaces. A face that leans out more than about 45° from vertical needs support, and support leaves marks, so the cleanest designs avoid such faces where they can.

### Chamfers, Not Fillets, on Edges Facing Down

The most common case is the corner where an overhang meets a wall, such as the underside of a shelf. Rounding it with a fillet looks like the gentle choice, but Prusa's design guide points out the catch: oriented toward the plate, a fillet "create[s] a very steep overhang". Its surface starts almost horizontal where it meets the shelf. A **chamfer**, a flat 45° bevel, never leans past 45°, so every layer has half of itself on the one below.

<figure>
  <img src="/images/printing/design_for_print/edges.svg" alt="Two sections of a shelf printed upward from the plate. On the left the shelf's underside meets the column with a rounded fillet: near the shelf, the fillet's surface is almost horizontal and prints onto air. On the right the same corner is a 45 degree chamfer: every layer sits half on the one below, and it prints without support." width="900" loading="lazy">
  <figcaption>Fillets are fine on edges facing up or sideways. On edges facing down, the chamfer prints cleaner.</figcaption>
</figure>

Edges touching the plate get a chamfer too, for a different reason. The first layer is pressed harder than the rest, which spreads it into a slight flare called **elephant's foot**. Hubs' design guide recommends a 45° chamfer or a radius on edges touching the plate whenever a part's outside dimensions matter: the flare fills the chamfer instead of sticking out past the edge.

### Short Bridges, or Split the Part

A span held at both ends prints without support, as [Orientation and Supports](/printing/orientation_and_supports/#idea-three-the-supports-that-remain) explains, but it sags a little. Hubs puts the threshold for a clean bridge at under 5 mm. When a design can't avoid long spans or deep overhangs, both guides suggest splitting the part into pieces, each printed in its best orientation, and gluing them.

## Idea Two: Holes Print Small

A hole drawn at 6 mm doesn't print at 6 mm. Hubs explains why: as the nozzle lays each line around the hole, it presses the line down onto the layer below, which spreads it sideways into the hole. The smaller the hole, the bigger the effect relative to its size. Bambu Lab's own example measured an M6 test hole at 5.66 mm, 0.24 mm smaller than the roughly 5.9 mm M6 screw meant to go in it.

<figure>
  <img src="/images/printing/design_for_print/fits.svg" alt="Left: Bambu Lab's measured example, an M6 test hole printed at 5.66 millimetres against a screw about 5.9 across, 0.24 small, because the nozzle presses each line outward into the hole. Bambu Studio's XY Hole Compensation adds twice its value to every hole's diameter. Right: a pin inside a hole with a gap around it, drawn exaggerated; for parts that move, Prusa suggests starting at 0.3 millimetres of clearance and testing." width="900" loading="lazy">
  <figcaption>Two corrections, made in different places: the slicer fixes holes that print small; the design adds the gap that moving parts need.</figcaption>
</figure>

There are two ways to deal with it:

- **Correct it in the slicer.** Bambu Studio's **XY Hole Compensation** (Process → Quality → Precision) enlarges every hole, and only the holes. Bambu's guide notes that "the hole diameter will increase by twice the compensation value", since it moves each side of the hole outward. Their example, 0.24 mm undersized, takes half that: 0.12 mm. The calibration is per filament, and Bambu's guide walks through it with a test print and a screw.
- **Drill it.** Hubs' advice for a hole whose size is critical is to print it a little undersized and drill it to size afterward.

Holes running sideways, horizontal through a wall, are a different problem: their tops are bridges or overhangs. Hubs suggests orienting the part so the important holes run vertically where you can, and [Orientation and Supports](/printing/orientation_and_supports/) covers the trade-offs of turning a part.

## Idea Three: Parts That Fit Need a Gap

Two parts drawn to exactly the same size, a 10 mm pin in a 10 mm hole, won't go together. Prusa's guide is blunt: "You will probably not be able to slot together two parts with zero-tolerance dimensions." The hole prints small, the pin prints slightly large, and neither is perfectly round.

So the design includes **clearance**, a deliberate gap. How much depends on the part, the material, the orientation and the printer, and Prusa says there's "no single 'universal' value". For parts that have to move, like a hinge, Prusa gives **at least 0.3 mm** as a good first measurement; a friction fit that shouldn't move needs less, found by the same test. The reliable method is a test: print a small pin and a few holes with gaps around that value, and keep the one that fits the way you want. Prusa's guide also suggests a chamfer on the edges of parts that slot together, to lead them in.

## Idea Four: Size Walls and Pins in Line Widths

A printed wall isn't a solid of any thickness you like; it's built from whole lines. [Slicing](/printing/slicing/#question-two-what-fills-them) gives Bambu Studio's standard profile: two wall loops, a 0.42 mm outer line and a 0.45 mm inner one, 0.87 mm in all. Prusa's guide states the limit plainly: "Walls thinner than one nozzle perimeter are not printable." A wall drawn between one and two lines wide prints poorly, so walls are best drawn as whole multiples of the line width, or comfortably thicker.

Thin pins have the same problem from the other side. Hubs notes that pins thinner than about 5 mm are printed as walls only, with no infill tying them to the rest of the part, which makes the joint weak. Its fix: add a small fillet at the base of the pin, which spreads the load, and for a pin that has to be strong, print a hole and press in a metal pin instead.

### Circles That Are Polygons

One more trap is in the export. A design program draws a smooth circle on screen, but the file it exports for printing is a mesh of flat faces, and Prusa's guide warns that a hole can print as a visible polygon. When exporting, set a fine enough resolution that a small hole has plenty of faces.

## Designing for Resin

Resin changes the rules, because the part hangs upside down from the platform and every layer has to be peeled off the film, as [How Resin Printing Works](/printing/how_resin_printing_works/#question-two-why-does-the-part-grow-upside-down) explains. Kudo3D's printing guide for the Bean gives the design side of that:

- **Hollow large parts.** Hollowing saves resin, and Kudo3D notes that it also reduces each layer's area, which lowers the peel force, shortens the print and improves quality. It recommends a **minimum wall thickness of 1.5 mm**.
- **Vent every hollow.** A sealed hollow pulls a vacuum against the film as the platform lifts, and the guide calls the result of an unvented hollow potentially "catastrophic". It needs vent holes "close to the base", at least **2 mm** across, hidden where they won't show.
- **Watch for cups.** Any shape that forms a bowl facing the film can act like a suction cup. Kudo3D suggests reorienting to shrink each layer's area, and turning symmetric shapes off-axis, since symmetric geometries usually have a higher separation force.

<figure>
  <img src="/images/printing/design_for_print/resin.svg" alt="A hollowed resin part hanging upside down from the build platform on supports, above the vat's film. Its walls are at least 1.5 millimetres thick, Kudo3D's minimum, around an empty inside that saves resin and peeling force. Two vent holes at least 2 millimetres across go through the part's base, which hangs nearest the platform, so the hollow can't hold a vacuum." width="900" loading="lazy">
  <figcaption>Resin parts are designed around the peel: less area per layer, and no sealed pocket to pull against.</figcaption>
</figure>

Hollowing also helps curing: as [How Resin Printing Works](/printing/how_resin_printing_works/#question-three-what-happens-after-the-print) notes from the same guide, a solid part takes much longer than a hollow one to cure all the way through.

## Where You Might Have Seen This

Injection-moulded products follow their own versions of these rules, for the same reason: they're designed around how they're made. A plastic case's screw bosses have lead-in chamfers, its lid has a clearance gap around the edge, and its walls are kept to an even thickness. A designer drawing for a printer is doing the same job for a different process.

## Safety: Test Fits Before Loads

A printed part that fits isn't necessarily strong enough for what it holds. Thin walls, small pins and the weak direction between layers all fail before the plastic itself does. For anything that carries weight or holds something above people, print a test part, load it beyond what it will see, and print the real one in the orientation that puts the load along the layers, as [How FDM Printing Works](/printing/how_fdm_printing_works/#orienting-a-part) describes.

## Practice

Four questions on designing parts that print and fit.

::::question[1. Compensation]{collapsed}
Your test hole prints 0.30 mm smaller in diameter than the screw it's for. What XY Hole Compensation value should you start with?

:::tip[Solution]{collapsed}
**0.15 mm.** Bambu Studio adds twice the compensation value to each hole's diameter, so half the shortfall closes it. Reprint the test and adjust from there.
:::
::::

::::question[2. A Hinge]{collapsed}
A hinge pin is drawn at 5.0 mm. What size should its hole be drawn, as a starting point?

:::tip[Solution]{collapsed}
**About 5.3 mm or more:** Prusa's starting point for parts that move is at least 0.3 mm of clearance. Print a test with a few hole sizes around it and keep the one that turns freely without wobbling.
:::
::::

::::question[3. A 1.2 mm Wall]{collapsed}
Why might a wall drawn 1.2 mm thick print worse than one drawn at 0.87 mm or 1.7 mm?

:::tip[Solution]{collapsed}
**Walls are built from whole lines.** With lines about 0.42 to 0.45 mm wide, 0.87 mm is exactly two wall loops; 1.2 mm leaves a gap too narrow for a third full line, which the slicer has to fill awkwardly or leave thin. Drawing walls in whole line widths, or comfortably thicker, avoids it.
:::
::::

::::question[4. The Sealed Figurine]{collapsed}
A hollowed resin figurine prints with no vent holes. What can go wrong?

:::tip[Solution]{collapsed}
**The sealed hollow pulls a vacuum against the film** each time the platform lifts, which raises the peel force sharply; Kudo3D calls the result potentially catastrophic for the print. Add vent holes of at least 2 mm close to the base.
:::
::::

## Quick Recap

:::recap
- **Edges facing down**
  Chamfer at 45°; a fillet starts almost horizontal and sags. Chamfer edges on the plate to hide elephant's foot.
- **Bridges**
  Under about 5 mm print cleanly; split the part rather than print long spans.
- **Holes**
  Print small because lines squeeze inward. Bambu's XY Hole Compensation adds twice its value to each hole's diameter; or print undersized and drill.
- **Clearance**
  Nothing fits at zero gap. Prusa's start for moving parts: at least 0.3 mm. Test, then adjust.
- **Walls and pins**
  Whole line widths (two loops: 0.87 mm in Bambu's profile). Pins under about 5 mm are walls only: fillet the base, or press in metal.
- **Resin**
  Hollow with walls of at least 1.5 mm; vent with holes of at least 2 mm near the base; avoid cups.
:::

::flashcards

## What's Next

That completes Printing Basics. **[Materials and Fixes](/printing/materials_and_fixes/)** is next: keeping filament dry, the engineering filaments for parts that face heat and weather, and diagnosing prints that fail.

## Further Reading

**Design Guides**

- [Prusa: Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135) — overhangs, chamfers, wall thickness, tolerances and splitting parts
- [Hubs: How to design parts for FDM 3D printing](https://www.hubs.com/knowledge-base/how-design-parts-fdm-3d-printing/) — bridges, vertical holes, elephant's foot, pins and hole orientation
- [Bambu Lab: XY Hole / Contour Compensation](https://wiki.bambulab.com/en/software/bambu-studio/xy-hole-contour-compensation) — why holes print small and how to calibrate the correction
- [Kudo3D: Bean Printing Guide v1.1](https://www.dropbox.com/s/khlvgefbmk0j4ew/Bean%20Printing%20Guide%20v1.1.pdf?dl=0) — hollowing, wall thickness, vent holes and the forces on a resin print

**Related Articles**

- [How FDM Printing Works](/printing/how_fdm_printing_works/) — why overhangs droop and parts are weak between layers
- [Slicing](/printing/slicing/) — the line widths and wall loops a design is built from
- [Orientation and Supports](/printing/orientation_and_supports/) — choosing which way up the part prints
