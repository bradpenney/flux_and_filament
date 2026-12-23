---
date: "2026-12-22 21:00"
title: "V-Carving: Letters Cut to Their Width by Depth"
description: "A V-carve runs a V-bit down the middle of each shape and sets its depth from the shape's width. FreeCAD's Vcarve, the depth rule, and the widest a bit can cut."
heading: "V-Carving"
level: Beginner
section: cnc
deck:
  file: /downloads/cnc/v_carving.apkg
  cards: 12
  blurb: "Depth set by width along a shape's centre line, sharp corners, the bit's angle, the widest a V-bit can cut, and FreeCAD's Vcarve operation."
  detail: "10 concept cards and 2 practice problems. They join your *Flux & Filament* deck under *CNC*, in *CAD/CAM Workflow*, beside the cards from any other article you've added."
---

:::about
Builds on [Router Bits](/cnc/router_bits/#idea-two-the-tip-is-the-shape-of-the-cut) (a V-bit's width from its depth) and [CAM Basics](/cnc/cam_basics/) (the FreeCAD Job, Tool Controllers and heights).
:::

Cut a sign's lettering with an ordinary engraving pass and every line comes out the same width, like letters drawn with a felt pen. Cut the same letters as a **V-carve** and the strokes swell and thin the way the font draws them, and the points of the serifs come to a sharp tip. Both cuts use the same V-bit, and on most of the sign the bit follows a path down the middle of each stroke. What differs is the depth.

That's the idea this article follows: in a V-carve, **depth is width**. A V-bit's cut gets wider as it goes deeper, so a toolpath that changes its depth continuously can cut a shape of changing width in a single pass. The rest is how FreeCAD works out that depth, and the one limit no setting gets around.

## Idea One: Down the Middle, Deeper Where It's Wider

To see how a single path can fill a shape, start with the bit. [Router Bits](/cnc/router_bits/#idea-two-the-tip-is-the-shape-of-the-cut) gives a V-bit's groove width from its depth: width = 2 × depth × tan(angle ÷ 2). Turn that around and it says how deep to go for a given width:

> depth = (width ÷ 2) ÷ tan(angle ÷ 2)

For a 90° bit, tan(45°) = 1, so the depth is half the width: a 6 mm stroke needs a cut 3 mm deep. A V-carve applies that at every point along a shape. The tool's path in X and Y runs down the shape's **centre line**, and at each point the depth is set so the groove's edges just reach the shape's edges.

FreeCAD's documentation describes exactly that. Its Vcarve operation finds the centre line using a Voronoi diagram. The line it's after is what geometry calls the shape's **medial axis**: the points that have more than one closest point on the shape's edge, which are also the centres of the circles that touch the edge in two places. At each point along it, it finds the **maximum inscribed circle**, "the largest circle that can be drawn at that point and remain entirely inside the clearing area", and from that circle's radius and the cutter's tip angle it calculates the depth.

<figure>
  <img src="/images/cnc/v_carving/centreline.svg" alt="V-carving a tapered stroke, 2 mm wide at one end and 10 mm at the other. In the top view the tool's path is the stroke's centre line, and circles show the widest circle that fits at three points. In the section along the centre line, a 90-degree V-bit goes deeper as the stroke widens: 3.1 mm wide, 1.5 mm deep, 6.0 mm wide, 3.0 mm deep, 9.3 mm wide, 4.6 mm deep. Depth is half the width divided by the tangent of half the bit's angle; depths are drawn 1.5 times deeper than scale." width="900" loading="lazy">
  <figcaption>The inscribed circle's radius is half the local width, so it sets the depth directly.</figcaption>
</figure>

The same rule explains the sharp points. Where two edges meet at a corner, the largest circle that fits shrinks toward nothing, so the depth does too, and the bit rises out of the wood exactly at the corner's tip. [CAM Basics](/cnc/cam_basics/#idea-two-the-bits-centre-runs-one-radius-away) shows that a flat bit always leaves an inside corner rounded to its radius. A V-bit's point has no radius, so V-carved corners can be as sharp as the drawing.

## Idea Two: The Bit's Angle Sets How Deep It Goes

With the rule in hand, the choice of bit becomes a choice of depth. The narrower the angle, the deeper the same stroke has to go: tan(30°) is about 0.577, so a 60° bit cuts a 6 mm stroke 3 ÷ 0.577 = 5.20 mm deep, against 3.00 mm for a 90° bit.

That trade runs both ways:

- **A narrower angle** gives deeper, more shadowed letters, and more depth to spread small width changes over. It also means more wood to remove and a thinner, more fragile tip.
- **A wider angle** stays shallow, which suits thin stock and large letters.

The depth also makes a V-carve the most sensitive cut to Z zero and to the stock's flatness. Every 0.1 mm that the stock's surface sits higher or lower than Z zero changes a 90° groove's width by 0.2 mm, so the same letter carved across a board that isn't flat comes out wider on one side than the other.

## Idea Three: A Bit Can't Cut Wider Than Itself

The depth rule has a ceiling. Once a V-bit is buried up to its full diameter, going deeper only drives the straight shank into the wood; the groove can't get any wider. FreeCAD's Vcarve code stops at that depth: radius ÷ tan(angle ÷ 2), which is 6.35 mm for a 1/2-inch (12.7 mm) 90° bit.

<figure>
  <img src="/images/cnc/v_carving/bits.svg" alt="Three V-carved cross-sections, each with a V-bit half an inch (12.7 mm) across. A 90-degree bit in a 6 mm stroke reaches both edges at 3.00 mm deep. A 60-degree bit in the same stroke goes 5.20 mm deep. A 90-degree bit in an area 18 mm wide reaches its full diameter at 6.35 mm deep and stops there, cutting only 12.7 mm wide and leaving 2.65 mm uncut on each side. A V-bit can't cut wider than its own diameter." width="900" loading="lazy">
  <figcaption>The same bit, three shapes. The third asks for more width than the bit has.</figcaption>
</figure>

Since the path runs only down the centre line, an area wider than the bit's diameter is never reached at its edges: the bit runs down the middle at full depth and leaves a strip of uncut wood along each side. One setting stops it the same way. **Final Depth** caps the cut too: set it shallower than the deepest point, and the wide parts come out narrower than drawn. So before carving, compare the widest part of the design with the bit:

- If the widest stroke is narrower than the bit's diameter, V-carve it as it is.
- If not, choose a wider bit, or a design whose strokes are narrower. Large, bold block letters are a job for a flat bit's pocket, with a V-bit only for their edges.

## Idea Four: From Text to a Vcarve Operation

With the geometry settled, the FreeCAD steps are short. They use the Job and Tool Controller from [CAM Basics](/cnc/cam_basics/):

1. **Make the shapes.** Text from the Draft workbench's **ShapeString** works as it is. An imported SVG drawing has to become faces first: FreeCAD's documentation describes using Draft's Upgrade and Downgrade until each shape is a `Face`.
2. **Add a V-bit Tool Controller.** Vcarve needs a cutter with a cutting edge angle, and refuses to run without one. Set the bit's angle and diameter to the real bit's: the depth calculation uses both.
3. **Add the Vcarve operation**, choose the faces in its Base Geometry, apply, and look at the path. The operation takes one object at a time, so a drawing in several pieces needs one Vcarve each.
4. **Simulate it**, as for any toolpath, and look for the thin strips Idea Three warns about.

## Where You Might Have Seen This

Letter cutting, the craft of carving inscriptions into stone for buildings and monuments, has long made the same choices by hand. Wikipedia's article quotes its essential skill as the cutting of the lettering style "in terms of design, angle and depth of the lettering". A V-carve makes the same three choices: the design is the drawing, the angle is the bit's, and the depth follows from both.

## Safety: A Narrow Tip Breaks

V-carving mostly asks for the usual care at the machine, plus one thing specific to the bit.

:::warning[Treat the V-Bit's Point Gently]
A V-bit's tip is its thinnest, weakest part, and in a V-carve it does all the work in the narrow strokes. Use the bit maker's feed and speed for the bit, keep the stock clamped flat so a lifting board can't snag the tip, and wear eye protection: a broken carbide tip leaves the cutter at the spindle's speed.
:::

## Practice

Four questions on depth, width and the bit.

::::question[1. How Deep for a Stroke?]{collapsed}
A letter's widest stroke is 8 mm. How deep does a 90° V-bit cut there, and how deep does a 60° bit cut?

:::tip[Solution]{collapsed}
depth = (width ÷ 2) ÷ tan(angle ÷ 2).

- 90°: 4 ÷ tan(45°) = 4 ÷ 1 = **4.00 mm**.
- 60°: 4 ÷ tan(30°) = 4 ÷ 0.577 = **6.93 mm**.

The narrower bit goes almost three millimetres deeper for the same stroke.
:::
::::

::::question[2. Will It Fit the Bit?]{collapsed}
A design's widest region is 15 mm across. You have a 90° V-bit 1/2 inch (12.7 mm) in diameter. What happens to that region, and how deep does the bit go there?

:::tip[Solution]{collapsed}
The bit can only cut 12.7 mm wide. It stops at its full-diameter depth, 6.35 ÷ tan(45°) = **6.35 mm**, and leaves (15 − 12.7) ÷ 2 = **1.15 mm** uncut along each side. Use a wider bit or narrow the design.
:::
::::

::::question[3. A Board That Isn't Flat]{collapsed}
Z zero is set at one end of a board, but the board's surface is 0.3 mm lower at the far end. What happens to a 90° V-carved stroke there?

:::tip[Solution]{collapsed}
The bit goes 0.3 mm less deep into the wood than planned, and for a 90° bit the width is twice the depth, so the stroke comes out **0.6 mm narrower** at the far end. Flat stock, or a flattened spoilboard under it, keeps the widths even.
:::
::::

::::question[4. Why the Points Are Sharp]{collapsed}
Why can a V-carve leave a sharp inside corner, when a flat end mill always rounds one?

:::tip[Solution]{collapsed}
Toward a corner, the largest circle that fits between the two edges shrinks to nothing, so the V-carve's depth goes to zero and the bit's cut narrows to its **point**. A flat end mill's centre can only get one radius from each wall, so its corner is always rounded to that radius.
:::
::::

## Quick Recap

:::recap
- **Depth is width**
  depth = (width ÷ 2) ÷ tan(angle ÷ 2); for a 90° bit, half the width.
- **Down the centre line**
  FreeCAD's Vcarve follows the shape's medial axis (found with a Voronoi diagram) and sets depth from the maximum inscribed circle at each point.
- **Sharp corners**
  The circle shrinks to nothing at a corner, so the bit rises to its point: corners as sharp as the drawing.
- **Angle**
  A 60° bit cuts deeper than a 90° for the same width. Z zero and flat stock matter more than for any other cut.
- **The ceiling**
  A V-bit can't cut wider than its diameter; depth stops at radius ÷ tan(angle ÷ 2), and wider areas leave uncut strips. Final Depth caps it too.
:::

::flashcards

## What's Next

The file is written, and a V-carve depends on the stock sitting flat and still more than any other cut. **[Workholding and Surfacing](/cnc/workholding_and_surfacing/)** holds the board where work zero was set, and cuts the spoilboard flat to the machine.

## Further Reading

**Official Documentation**

- [FreeCAD CAM Vcarve](https://wiki.freecad.org/CAM_Vcarve) — the Vcarve operation, its centre-line method, and preparing SVG shapes as faces
- [FreeCAD Draft ShapeString](https://wiki.freecad.org/Draft_ShapeString) — turning text into shapes for a Vcarve

**Deep Dives**

- [Medial axis (Wikipedia)](https://en.wikipedia.org/wiki/Medial_axis) — the centre line of a shape, defined by its largest inscribed circles
- [Letter cutting (Wikipedia)](https://en.wikipedia.org/wiki/Letter_cutting) — inscriptional lettering in stone, the hand craft a V-carve imitates

**Related Articles**

- [Router Bits](/cnc/router_bits/) — V-bits, and a groove's width from its depth
- [CAM Basics](/cnc/cam_basics/) — the Job, Tool Controllers and heights every operation uses
- [Probing and Tool Changes](/cnc/probing_and_tool_changes/) — finding Z exactly, which a V-carve depends on more than any other cut
- [Workholding and Surfacing](/cnc/workholding_and_surfacing/) — flat stock on a flat spoilboard, for even line widths
- [A First Project](/cnc/first_project/) — a V-carved name sign from drawing to finished part
