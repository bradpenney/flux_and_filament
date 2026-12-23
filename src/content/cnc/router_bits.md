---
date: "2026-12-22 18:00"
title: "Router Bits: Choosing the Cutter for the Cut"
description: "Upcut, downcut or compression; flat, ball or V: how a bit's helix and tip decide where chips go, which face stays clean, and what shape the cut takes."
heading: "Router Bits"
level: Beginner
section: cnc
deck:
  file: /downloads/cnc/router_bits.apkg
  cards: 13
  blurb: "Upcut, downcut and compression spirals and which face each keeps clean, flat, ball and V tips, a V-bit's width from its depth, and why stick-out and diameter decide how far a bit bends."
  detail: "11 concept cards and 2 practice problems. They join your *Flux & Filament* deck under *CNC*, in *Materials and Cutting*, beside the cards from any other article you've added."
---

:::about
No prior machining knowledge required. [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) explains the X, Y and Z this article refers to.
:::

A CNC router never touches the stock: the bit does. Two bits of the same diameter, in the same machine, running the same G-code, can leave one board with a crisp top edge and another with a fringe of torn fibres, because the spiral around each bit points a different way. The shape of the bit's tip decides something else again: whether the bottom of a cut comes out flat, rounded, or as a sharp V.

So a bit has two jobs, and this article takes them in order. First, its **flutes** decide where the chips go, and with them which face of the cut stays clean. Second, its **tip** decides the shape the cut leaves behind. A short section on holding the bit in the collet follows, because a well-chosen bit still cuts badly when it bends.

## Idea One: A Bit Is a Spiral That Lifts or Presses

Before the spiral directions make sense, the parts of a bit need names. Seen from the side, a router bit has two sections:

- The **shank**, the smooth cylinder at the top, is what the router grips. Its diameter has to match the **collet**, the slotted sleeve inside the router's nose that squeezes the shank when its nut is tightened.
- The **flutes** are the spiral grooves cut into the lower part. Each flute has a sharp **cutting edge** along one side; the groove itself is the channel that carries chips away. Most bits for a hobby router have one, two or three flutes.

:::info[Definition: Flute]{open}
A **flute** is one helical groove running up a cutter, with a cutting edge along it. "Flute" and "tooth" are often used interchangeably, because almost every cutter has one cutting edge per flute. More flutes means more cutting edges taking a share of each revolution, and less room in each groove for chips.
:::

Because the flutes are helical, each cutting edge slices into the wood gradually instead of striking along its whole length at once, which runs smoother and quieter than a straight-fluted bit. The helix also acts like a screw conveyor. Which way it carries the chips depends on which way it winds, and that's the difference between the three spiral types:

- **Upcut** — the helix lifts chips up and out of the cut, the way a twist drill brings shavings up out of a hole. Clearing chips is its strength. The same upward pull lifts wood fibres at the top surface, so the top edge can come out fuzzy or torn, especially on veneered plywood.
- **Downcut** — the helix winds the other way and pushes fibres and chips down into the cut. The top edge comes out crisp, and the downward push helps keep small parts from lifting. The cost is that chips pack into the groove below the bit instead of leaving it, so a downcut suits shallow cuts better than deep slots.
- **Compression** — upcut flutes at the tip and downcut flutes above them. The two halves push fibres toward the middle of the board's thickness, so both faces of a through-cut stay clean. It only works once the cut is deep enough to engage the downcut section: a shallow first pass touches only the upcut tip, and the bit behaves like an upcut.

<figure>
  <img src="/images/cnc/router_bits/spirals.svg" alt="Three spiral bits cutting through a board, seen from the side. The upcut lifts chips up and out of the cut and can fuzz the top edge. The downcut pushes chips down into the cut, leaves a clean top edge and holds small parts down. The compression bit has upcut flutes at its tip and downcut flutes above, so chips are squeezed toward the middle and both faces stay clean once the cut reaches past the upcut section." width="860" loading="lazy">
  <figcaption>The helix is a conveyor: it decides where the chips go, and which face of the cut keeps its fibres.</figcaption>
</figure>

Choosing between them starts with one question: which face of this part will anyone look at? For a sign carved into the top of a board, a downcut keeps the lettering's edges crisp. For a deep pocket, where the chips have nowhere to go but up, an upcut clears them. For a part cut out of plywood with both faces on show, a compression bit, with a first pass deep enough to reach its downcut flutes.

Flute count is the second choice. More flutes take smaller bites each and can leave a finer finish, but each groove has less room for chips. Two flutes is the usual balance in wood. How the number of flutes changes the right feed rate is a calculation of its own, covered in [Feeds and Speeds](/cnc/feeds_and_speeds/).

## Idea Two: The Tip Is the Shape of the Cut

The flutes deal with chips; the end of the bit is what the bottom of the cut looks like, because a router can only leave a surface shaped like its own tip. Three tips cover most hobby work:

- **Flat end** (also called a square end mill): a flat bottom with sharp corners. It cuts flat-bottomed pockets, square-shouldered slots, and straight walls when cutting a part out. Every bit in the spiral figure above has one.
- **Ball nose**: a hemispherical tip. Swept back and forth in closely spaced passes, it carves smoothly curved 3D surfaces, the way moulds and relief carvings are made. Each pass leaves a shallow scallop between itself and the next, and closer passes leave smaller scallops.
- **V-bit**: a cone, sold by its included angle (60° and 90° are common). It cuts V-shaped grooves for lettering, chamfers along an edge, and V-carving, where the machine varies the depth to make a groove wider or narrower.

The V-bit is the one that surprises people, because its width isn't fixed. A cone cut deeper leaves a wider groove, so the depth you choose is also the line width you get:

> width = 2 × depth × tan(angle ÷ 2)

A 90° bit has a half-angle of 45°, and tan 45° = 1, so its groove is exactly twice as wide as it is deep: 2 mm deep makes a 4 mm line. A 60° bit makes a narrower line at the same depth, 2.31 mm at 2 mm deep.

<figure>
  <img src="/images/cnc/router_bits/vbit.svg" alt="Grooves cut by a 60 degree and a 90 degree V-bit at 1, 2 and 3 mm deep, drawn to scale. The 60 degree bit leaves 1.15, 2.31 and 3.46 mm wide grooves; the 90 degree bit leaves 2, 4 and 6 mm." width="900" loading="lazy">
  <figcaption>Drawn to scale. A V-bit's depth and its line width are the same setting.</figcaption>
</figure>

That's also why the Z zero from [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) matters more with a V-bit than with any other. Set Z zero 0.5 mm too high on a 90° bit and every line in a sign comes out 1 mm narrower than designed.

## Idea Three: A Bit That Bends Cuts Badly

With the right flutes and the right tip chosen, the last thing between the bit and a clean cut is how it's held. A bit sticking out of the collet is a cantilever, a beam fixed at one end and loaded at the other, and the side force of cutting bends it. Beam theory gives the tip's deflection under a side load as proportional to the cube of the length and inversely proportional to the fourth power of the diameter. Double the stick-out and the bit bends eight times as far; halve the diameter and it bends sixteen times as far.

<figure>
  <img src="/images/cnc/router_bits/stickout.svg" alt="Relative deflection under the same side force: a quarter-inch bit 15 mm out of the collet bends 1 unit; 30 mm out, 8 units; an eighth-inch bit 15 mm out, 16 units." width="860" loading="lazy">
  <figcaption>The same force, three ways of holding a bit. Length is cubed, diameter is to the fourth power.</figcaption>
</figure>

A bit that bends cuts a wall that wanders, chatters (vibrates against the cut, leaving ripples), and snaps sooner. The habits that follow from the beam formula:

- **Use the shortest stick-out that reaches the depth.** The DeWalt DWP611 manual says to insert the shank as far as it will go, then pull it out about 1/16 inch (1.6 mm) before tightening, so the shank isn't bottomed against the collet's end.
- **Use the largest diameter the job allows.** A 1/8-inch bit is often needed for fine detail, but it is sixteen times as flexible as a 1/4-inch bit at the same stick-out, so it needs gentler cuts.
- **Match the shank to the collet.** The DWP611's manual specifies 1/4-inch shanks for its standard collet; a 1/8-inch bit needs a collet made for 1/8-inch shanks, never a smaller bit wedged into a larger collet.
- **Tighten only with a bit in place.** The same manual warns that tightening the collet nut without a bit can damage the collet.

## Where You Might Have Seen This

A twist drill is an upcut spiral: the shavings climb out of the hole along the flutes, which is why a drill clears its own hole. And anyone who has cut plywood with a handsaw has seen the fibres tear on the side where the teeth exit; a spiral bit tears fibres the same way, on the face its helix pulls them toward.

## Safety: The Bit Is the Fastest Thing in the Shop

A router bit turns at tens of thousands of revolutions a minute: the DWP611's dial runs from about 16,000 to 27,000 RPM (revolutions per minute).

:::danger[A Bit Must Be Rated for the Router's Speed]
Freud's CNC guidance warns that router bits run faster than their rated speed can break and fly apart. Check that a bit's maximum speed is at least the router's top speed (the DWP611 manual asks for bits rated for at least 27,000 RPM), and never use a bit larger than the router allows: 1-3/8 inch (34.9 mm) for the DWP611.
:::

Carbide is hard and brittle, so a bit that snaps leaves in pieces rather than bending. Wear eye protection whenever the spindle turns, and unplug the router before changing a bit.

## Practice

::::question[1. Sign Lettering]{collapsed}
You're carving lettering 3 mm deep into the top of a pine board, and the edges of the letters need to stay crisp. Upcut, downcut or compression, and why?

:::tip[Solution]{collapsed}
**Downcut.** Only the top face matters here, and a downcut pushes fibres down into the cut, so the edges of the letters stay crisp. The cut is shallow, so its weakness, chips packing into the groove, doesn't have much depth to pack into. An upcut would lift the fibres at exactly the edge you care about, and a compression bit would act as an upcut, since a 3 mm cut barely reaches past its upcut tip.
:::
::::

::::question[2. The Fuzzy Plywood Cut-Out]{collapsed}
A part cut out of 12 mm plywood with a compression bit comes out with a clean bottom face but a fuzzy top edge. The toolpath cut it in four passes of 3 mm each. What went wrong?

:::tip[Solution]{collapsed}
The first pass, the one that cuts the top face, was only 3 mm deep, so it engaged only the bit's **upcut** tip. For that pass the compression bit behaved like an upcut and lifted the top fibres. The fix is a first pass deep enough to reach the downcut flutes (check the bit's upcut length), so the top face is always cut by the downcut section.
:::
::::

::::question[3. A V-Bit Line Width]{collapsed}
You want a 3 mm wide V-groove. How deep do you cut with a 90° bit, and how deep with a 60° bit?

:::tip[Solution]{collapsed}
Rearrange width = 2 × depth × tan(angle ÷ 2) to depth = width ÷ (2 × tan(angle ÷ 2)).

- **90°:** tan 45° = 1, so depth = 3 ÷ 2 = **1.5 mm**.
- **60°:** tan 30° ≈ 0.577, so depth = 3 ÷ 1.155 ≈ **2.6 mm**.

The narrower bit has to go deeper for the same line width.
:::
::::

::::question[4. Half the Stick-Out]{collapsed}
A 1/4-inch bit sticks 30 mm out of the collet and chatters along a wall. You push it in until only 20 mm sticks out. Roughly how much less does it bend under the same side force?

:::tip[Solution]{collapsed}
Deflection goes as the cube of the stick-out, so the ratio is (20 ÷ 30)³ = (2 ÷ 3)³ = 8 ÷ 27 ≈ 0.30. The bit bends **about 30% as far**, less than a third, from shortening it by a third. That's why the shortest stick-out that reaches the depth is the first thing to try against chatter.
:::
::::

## Quick Recap

:::recap
- **Upcut**
  Lifts chips out; clears deep cuts well; can fuzz the top edge.
- **Downcut**
  Pushes fibres and chips down; crisp top edge, holds small parts down; packs chips, so best for shallow cuts.
- **Compression**
  Upcut tip, downcut body; both faces clean once the first pass reaches the downcut flutes.
- **Tips**
  Flat for flat bottoms and walls, ball nose for curved 3D surfaces, V-bit for grooves whose width is set by depth: width = 2 × depth × tan(angle ÷ 2).
- **Holding it**
  Deflection goes as stick-out cubed and diameter to the fourth: shortest stick-out, largest diameter, shank matched to collet.
:::

::flashcards

## What's Next

A bit cuts cleanly only at the right combination of spindle speed and feed rate. **[Feeds and Speeds](/cnc/feeds_and_speeds/)** shows how to work that combination out from one number on the bit maker's chart, the chip load.

## Further Reading

**Bit Makers and Guides**

- [Woodsmith: A Look at Spiral Flute Router Bits](https://www.woodsmith.com/article/a-look-at-spiral-flute-router-bits) — upcut, downcut and compression bits, and why a compression bit's first pass has to reach its downcut flutes
- [Whiteside Router Bits](https://whitesiderouterbits.com/) — a bit maker's catalogue, with spirals, compression bits, ball noses and V-bits side by side

**Reference Data**

- [DeWalt DWP611 Instruction Manual](https://www.manualslib.com/manual/879147/Dewalt-Dwp611.html) — the speed selection chart, installing a bit, and the collet and shank limits
- [Milling cutter (Wikipedia)](https://en.wikipedia.org/wiki/Milling_cutter) — flutes, helix angle, and ball-nose cutters, from the machining side
- [Deflection (engineering) (Wikipedia)](https://en.wikipedia.org/wiki/Deflection_(engineering)) — the cantilever formula behind the stick-out rule

**Related Articles**

- [Feeds and Speeds](/cnc/feeds_and_speeds/) — how flute count, spindle speed and feed rate combine into the chip each flute takes
- [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) — setting the Z zero a V-bit's line width depends on
- [Probing and Tool Changes](/cnc/probing_and_tool_changes/) — finding Z again after every bit change
- [V-Carving](/cnc/v_carving/) — the V-bit's width rule run continuously along a shape
