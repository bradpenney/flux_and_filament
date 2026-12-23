---
date: "2026-12-23 14:00"
title: "Wood and Grain: How Species, Grain and Sheet Goods Change a Cut"
description: "Grain direction and tear-out, Janka hardness and why hardwood names the tree, and what plywood and MDF do to a router bit's chip and edge."
heading: "Wood and Grain"
level: Beginner
section: cnc
deck:
  file: /downloads/cnc/wood_and_grain.apkg
  cards: 13
  blurb: "Grain direction and tear-out, Janka hardness and why hardwood names the tree, and what plywood and MDF do to a router bit's chip and edge."
  detail: "13 concept cards. They join your *Flux & Filament* deck under *CNC*, in *Materials and Cutting*, beside the cards from any other article you've added."
---

:::about
[Router Bits](/cnc/router_bits/) covers upcut, downcut and compression spirals, and [Feeds and Speeds](/cnc/feeds_and_speeds/) covers chip load. This article uses both, and adds the material they cut.
:::

Balsa, the wood of model aeroplanes, is a hardwood. Douglas fir, a softwood, takes more than nine times the force to dent. The two names describe the tree the wood came from, not how hard it is: a hardwood comes from a flowering tree, a softwood from a conifer.

That's a fair warning for this whole article. What a router bit meets in a board is decided by three things the board's name doesn't tell you: which way its fibres run past the bit, how dense and hard the species is, and whether it's solid wood at all or a manufactured sheet. Each changes the edge a cut leaves, and the chip load to start from.

Three ideas cover it:

1. **Grain is a direction.** The fibres run along a board, and a bit cutting around a part meets them at every angle.
2. **Hardness belongs to the species.** The Janka test puts a number on it, and the number doesn't follow the hardwood and softwood labels.
3. **Sheet goods trade grain for uniformity.** Plywood crosses its grain layer by layer; MDF has none in its face at all.

## Idea One: Grain Is a Direction

Wood is built from long fibres, and **grain** is the direction they run. In a sawn board they run along its length, more or less, and that direction decides how the wood behaves under a cutting edge.

Wikipedia's article on wood grain sorts a woodworking cut by the way it meets those fibres:

- **With the grain** — easy going, and a clean result.
- **Against the grain** — heavy going, and a poor result such as chipping or tear-out.
- **Across the grain** — the cut travels across the grain lines, but its plane still lies along them.
- **End grain** — at right angles to the fibres, as when trimming the end of a plank.

**Tear-out** is the failure that list warns about: instead of being sheared off cleanly, fibres are lifted and torn out of the surface, leaving a ragged pit below the line the bit was meant to leave.

:::info[Definition: Slope of the Grain]{open}
Fibres rarely run exactly parallel to a board's face. **Straight grain** runs along the piece; **cross grain** deviates from it, and the amount it deviates is the **slope of the grain**. That slope is why the same edge can cut cleanly travelling one way and tear travelling the other.
:::

A hand plane only ever travels along a board, so a woodworker can choose the clean direction. A CNC router can't: the dashed path below goes all the way around the part, so on any outline it meets the grain from every side.

<figure>
  <img src="/images/cnc/wood_and_grain/grain.svg" alt="Left: a top view of a board with its grain running left to right, and a dashed toolpath cutting a rectangular part out of it. The two long sides run along the grain; the two short sides cut end grain. Right: an edge view of a board whose fibres slope up to the cut edge. Travelling the way the fibres lean is cutting with the grain and shears them cleanly; travelling the other way gets under the fibres and can lift them, which is tear-out." width="900" loading="lazy">
  <figcaption>Around a part, two sides run along the grain and two cut end grain. Along one side, the slope of the grain makes one direction clean and the other tear.</figcaption>
</figure>

Some boards make the problem worse. Wikipedia notes that woods with straight grain are the easiest to work, and woods with **interlocked** grain, which spirals one way for some years of growth and then reverses, the most difficult. The Wood Database says the same of black walnut from the surfacing side: tear-out can be a problem on pieces with irregular or figured grain.

The levers a CNC user has are the ones the earlier articles introduced:

- **The spiral.** An upcut bit pulls fibres up at the top face, which is where a fuzzy edge comes from; a downcut or compression bit presses them down instead. [Router Bits](/cnc/router_bits/#idea-one-a-bit-is-a-spiral-that-lifts-or-presses) covers the choice.
- **The direction of cut.** Climb milling leaves a cleaner surface than conventional milling; [CAM Basics](/cnc/cam_basics/#idea-four-which-way-around-the-part) shows how a toolpath picks one.
- **The chip.** Freud's feed and speed sheet warns that too large a chip leaves a rough surface or edge. A chip inside the maker's range is the starting point for every other fix.

## Idea Two: Hardness Belongs to the Species

The hardwood and softwood labels come from botany. Wikipedia defines hardwood as wood from flowering (angiosperm) trees and softwood as wood from gymnosperm trees such as conifers, and adds that softwoods are not necessarily softer than hardwoods: the ranges of the two groups overlap.

:::info[Definition: Janka Hardness]{open}
The **Janka hardness test** measures the force needed to press a steel ball 11.28 mm in diameter halfway into a sample of wood. The diameter was chosen so the ball's widest circle has an area of one square centimetre. In the United States the result is given in **pounds-force (lbf)**. The standard sample is heartwood at 12% moisture content, free of knots.
:::

The Wood Database lists a Janka figure for each species it covers. Eight of them, chosen to span the range, show how little the labels predict:

<figure>
  <img src="/images/cnc/wood_and_grain/janka.svg" alt="A bar chart of Janka hardness in pounds-force, from The Wood Database: balsa 67, eastern white pine 380, basswood 410, Douglas fir 620, black cherry 950, black walnut 1,010, red oak 1,220 and hard maple 1,450. Balsa and basswood are hardwoods yet softer than both softwoods shown; Douglas fir, a softwood, is harder than either." width="860" loading="lazy">
  <figcaption>Brown bars are hardwoods, green bars softwoods. Balsa and basswood are hardwoods; Douglas fir out-dents both.</figcaption>
</figure>

Hardness isn't the whole story at the router, and The Wood Database's notes on working each species fill in the rest:

- **Eastern white pine** (380 lbf) is easy to work with hand and machine tools.
- **Basswood** (410 lbf) is soft, light and easy to work, and perhaps one of the most suitable woods for hand carving.
- **Balsa** (67 lbf) barely dulls a cutter, but its extremely low density, in The Wood Database's words, means fuzzy surfaces can be a problem when the cutter is dull.
- **Douglas fir** (620 lbf) typically machines well, but has a moderate blunting effect on cutters.
- **Black cherry** (950 lbf) is one of the best all-round woods to work: stable, straight-grained, and it machines well.
- **Hard maple** (1,450 lbf) has a tendency to burn when machined with high-speed cutters such as a router.

That last note is the chip-load floor from [Feeds and Speeds](/cnc/feeds_and_speeds/#idea-two-the-chip-has-a-floor-and-a-ceiling) showing up in a particular wood: a dense board punishes a bit that rubs instead of cutting.

### What Changes in the Chip

Freud's chart, the same sheet Feeds and Speeds draws on, lists starting chip loads by material as well as by bit diameter. For a quarter-inch solid carbide bit cutting as deep as its diameter, hardwood starts at 0.008 to 0.011 inch per tooth and softwood at 0.010 to 0.012. The harder group starts with the thinner chip, and the ranges overlap, as the Janka numbers do.

## Idea Three: Sheet Goods Trade Grain for Uniformity

A manufactured sheet removes some of solid wood's surprises by changing how the fibres are arranged. The two common on a hobby router are plywood and medium-density fibreboard (MDF), and they take opposite approaches.

<figure>
  <img src="/images/cnc/wood_and_grain/sheets.svg" alt="Three boards seen cut across. Solid wood shows growth rings. Plywood shows seven thin layers, the grain of each at right angles to its neighbours, with the two face layers lighter: higher-grade veneer. MDF is a uniform speckle of fibre and resin with no rings or knots." width="900" loading="lazy">
  <figcaption>Solid wood has rings and one grain direction; plywood alternates its grain; MDF has no rings at all.</figcaption>
</figure>

### Plywood

**Plywood** is thin sheets of wood, veneers, glued in a stack with each layer's grain at right angles to the next. Wikipedia calls this **cross-graining** and gives three benefits: the panel is less likely to split when nailed at its edges, it swells and shrinks less, and it is equally strong in every direction along its face. There is usually an odd number of plies, so the two outer layers run the same way and the sheet stays balanced against warping.

Two details matter at the router:

- **The faces are the best layers.** Wikipedia notes a typical panel has face veneers of a higher grade than the core. A pocket or a V-carve cuts through the face into the layers beneath, so what the bottom of a cut shows is core veneer. Baltic birch plywood, which Wikipedia describes as having a void-free core of birch plies, is the usual answer when the inside will show.
- **Every edge is part end grain.** A profile cut through plywood crosses plies whose grain runs along the cut and plies whose grain runs into it, so the edge alternates long grain and end grain from top to bottom. The top veneer is the layer an upcut spiral lifts, which is the fuzzy edge in [Router Bits' practice questions](/cnc/router_bits/#practice).

### MDF

**Medium-density fibreboard (MDF)** is wood broken down to individual fibres and pressed back into a sheet with glue. Wikipedia gives a typical recipe of 82% wood fibre, 9% urea-formaldehyde resin glue, 8% water and 1% paraffin wax, at a density usually between 600 and 800 kg/m³.

It has no knots or rings, which Wikipedia says makes it more uniform than natural wood both in cutting and in use, and its surface is hard, flat and smooth, with no grain to show through a veneer laid over it. It has its own costs:

- **It's hard on cutters.** Wikipedia says MDF dulls blades faster than many woods, and tungsten carbide cutting tools are almost mandatory because high-speed steel dulls too quickly.
- **It has a grain into the board.** Wikipedia notes that MDF has no grain in the plane of the sheet but does have one into it. A screw in the face holds well; a screw driven into the edge will generally split it, in a way that looks like the layers coming apart.
- **Water ruins it.** Low-grade MDF may swell and break when saturated with water.

### What Changes in the Chip

Freud's chart separates sheet goods from solid wood, and spreads them to either end of its range. For the same quarter-inch solid carbide bit:

<figure>
  <img src="/images/cnc/wood_and_grain/chipload.svg" alt="Freud's recommended starting chip loads for a quarter-inch solid carbide bit, cutting as deep as its diameter: MDF and particle board 0.013 to 0.017 inch per tooth, softwood 0.010 to 0.012, hardwood 0.008 to 0.011, and plywood the lowest, 0.006 to 0.009." width="860" loading="lazy">
  <figcaption>MDF starts with the thickest chip of the four, plywood with the thinnest. Same bit, same spindle.</figcaption>
</figure>

The chart doesn't say why, so this article won't guess. The practical reading is narrower: a toolpath tuned for one material isn't tuned for another, even with the same bit in the router. Change the sheet and the feed rate changes too.

### Wood Moves Across the Grain

Solid wood takes up and gives off moisture, and it changes size as it does. Wikipedia's article on wood drying gives the proportions: along the grain the change is so slight it's usually ignored, 0.1% to 0.3% from green to dry, against 2% to 10% across it. Across the grain, the change tangential to the growth rings is often about twice the change along a radius.

The Wood Database puts numbers on individual species. Hard maple shrinks 4.8% radially and 9.9% tangentially from green to oven-dry; eastern white pine 2.1% and 6.1%. Those are the full range, from fresh-cut to bone-dry. Wood bought dry moves through only part of it with the seasons, but always in the same direction: across the board, not along it.

That's the movement cross-graining tames. Wikipedia lists reduced swelling and shrinkage among its benefits, and the drying figures show why it works: each ply is glued to neighbours whose grain runs the other way, and along their grain they barely move.

## Where You Might Have Seen This

A hatchet tapped into the end of a piece of kindling splits it along its length almost by itself, and the split follows the fibres even where they wander off line. Swing the same hatchet across the piece and it dents instead. That's grain direction at its plainest: wood parts readily between its fibres and resists being cut across them, and a cutting edge that gets under the fibres lets a split run ahead of it, wherever the fibres go.

## Safety: MDF Dust and Its Glue

Every wood in this article makes fine dust at the router, and [Dust, Noise and Finishing](/cnc/dust_and_finishing/#idea-one-fine-wood-dust-is-a-health-hazard) covers why that dust is a hazard and how to capture it. MDF adds one more concern, in the glue that holds it together.

:::danger[MDF Releases Formaldehyde]
Wikipedia notes that cutting MDF releases a large quantity of dust into the air, and that its urea-formaldehyde glue slowly releases formaldehyde from the board's edges and surfaces. The International Agency for Research on Cancer classifies formaldehyde as carcinogenic to humans. Run dust collection for every MDF cut, wear a particulate respirator, and seal every face of a finished MDF piece when painting it: Wikipedia notes that wax and oil finishes are less effective at holding the formaldehyde in.
:::

## Practice

Four questions on grain, hardness and sheet goods: three from the sources above, one worked from Freud's chart.

::::question[1. One Feed for Two Sheets]{collapsed}
A job cuts parts from both plywood and MDF with one quarter-inch two-flute solid carbide bit at 16,000 RPM. Using the low end of Freud's starting range for each, what feed rate does each material call for, in millimetres a minute?

:::tip[Solution]{collapsed}
Feed rate = RPM × flutes × chip load, with 1 inch = 25.4 mm.

- **Plywood:** 0.006 inch = 0.1524 mm, so 16,000 × 2 × 0.1524 = **4,877 mm a minute**.
- **MDF:** 0.013 inch = 0.3302 mm, so 16,000 × 2 × 0.3302 = **10,566 mm a minute**.

MDF's starting feed is more than twice plywood's, so one toolpath can't suit both. Both are fast for a hobby router; if your machine can't reach them, [When the Machine Can't Keep Up](/cnc/feeds_and_speeds/#when-the-machine-cant-keep-up) gives the levers.
:::
::::

::::question[2. A Hardwood Sign]{collapsed}
Someone wants a sign that resists dents, hears that hardwoods are harder, and buys basswood because it's a hardwood. Good choice? What would you suggest from the chart?

:::tip[Solution]{collapsed}
**Not for dents.** Basswood is a hardwood by botany, but at 410 lbf it's barely harder than eastern white pine (380 lbf), and softer than Douglas fir (620 lbf), a softwood. Its strength is how easily it carves.

For dent resistance, pick by the Janka number: red oak (1,220 lbf) or hard maple (1,450 lbf) is about three times as hard. With maple, keep the chip load up, since The Wood Database notes it tends to burn under a router.
:::
::::

::::question[3. Screws in the Edge]{collapsed}
A small box is cut from 12 mm sheet stock and screwed together through the face of one panel into the edge of the next. Should it be plywood or MDF?

:::tip[Solution]{collapsed}
**Plywood.** Wikipedia notes that cross-graining makes plywood less likely to split when nailed at its edges, while MDF, with its fibres layered through its thickness, tends to split when screwed into the edge.

If it must be MDF, Wikipedia suggests coarse-thread screws (or sheet-metal screws), which hold better than fine-pitch ones.
:::
::::

::::question[4. Which Way Does It Move?]{collapsed}
A hard maple panel is 200 mm wide and 600 mm long, flat-sawn, with the grain running along its length. Using the green to oven-dry figures, which dimension can change more, and by how much at most?

:::tip[Solution]{collapsed}
- **Width, across the grain (tangential):** 9.9% of 200 mm = **19.8 mm**.
- **Length, along the grain:** at most 0.3% of 600 mm = **1.8 mm**.

The narrower dimension can move about eleven times as far. Real boards bought dry move through only part of that range, but the proportions hold: allow for movement across the grain, not along it.
:::
::::

## Quick Recap

:::recap
- **Grain**
  The direction the fibres run. With the grain cuts clean; against it chips and tears out; end grain is at right angles.
- **Slope of the grain**
  How far the fibres deviate from the face. It makes one direction along an edge clean and the other tear.
- **Hardwood and softwood**
  Flowering trees and conifers. The names don't predict hardness: balsa is a hardwood, Douglas fir out-dents it nine times over.
- **Janka hardness**
  The force to press an 11.28 mm ball halfway in, in lbf: pine 380, cherry 950, red oak 1,220, hard maple 1,450.
- **Plywood**
  Odd number of veneers, each at right angles to the next: stable and even, better faces than core. Freud's lowest starting chip load.
- **MDF**
  Fibre and resin glue, no knots or rings. Dulls high-speed steel, splits at screwed edges, swells when soaked. Freud's highest starting chip load.
- **Wood movement**
  Across the grain, 2% to 10% from green to dry; along it, 0.1% to 0.3%.
:::

::flashcards

## What's Next

The material, the bit and the chip are all chosen now. **[CAM Basics](/cnc/cam_basics/)** turns a model in FreeCAD into the toolpaths that use them, including the direction of cut that decides which side of an edge meets the grain cleanly.

## Further Reading

**Reference Data**

- [The Wood Database: Janka Hardness](https://www.wood-database.com/wood-articles/janka-hardness/) — what the test measures and how to read the numbers
- [The Wood Database: Hard Maple](https://www.wood-database.com/hard-maple/) — hardness, shrinkage and working notes for one species; each species page has the same layout
- [Freud: Router Bit Feed and Speed for CNC](https://www.freudtools.com/public/assets/freud/downloadables/freudtools-router-bit-feed-and-speed-for-cnc-20170822.pdf) — the chip load chart by material used above

**Deep Dives**

- [Wikipedia: Wood grain](https://en.wikipedia.org/wiki/Wood_grain) — straight, cross, spiral and interlocked grain, and cutting with and against it
- [Wikipedia: Plywood](https://en.wikipedia.org/wiki/Plywood) — cross-graining, ply counts and grades of face veneer
- [Wikipedia: Medium-density fibreboard](https://en.wikipedia.org/wiki/Medium-density_fibreboard) — how it's made, what it does well, and its formaldehyde
- [Wikipedia: Wood drying](https://en.wikipedia.org/wiki/Wood_drying) — why wood shrinks across the grain and hardly at all along it

**Related Articles**

- [Router Bits](/cnc/router_bits/) — the spiral that lifts or presses fibres at the top face
- [Feeds and Speeds](/cnc/feeds_and_speeds/) — chip load, and the floor that makes maple burn
- [Dust, Noise and Finishing](/cnc/dust_and_finishing/) — wood dust as a hazard, and sanding along the grain
