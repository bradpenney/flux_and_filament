---
date: "2026-12-22 17:30"
title: "Orientation and Supports: Choosing Which Way Up a Part Prints"
description: "Which way up a part prints sets its strength, supports, plate contact and best faces. How to choose, what Bambu Studio's auto-orient weighs, and supports."
heading: "Orientation and Supports"
level: Beginner
section: printing
deck:
  file: /downloads/printing/orientation_and_supports.apkg
  cards: 12
  blurb: "Choosing which way up a part prints: strength, supports, plate contact and clean faces, what Bambu Studio's auto orientation weighs, and the support settings that remain."
  detail: "10 concept cards and 2 practice problems. They join your *Flux & Filament* deck under *3D Printing*, in *Printing Basics*, beside the cards from any other article you've added."
---

:::about
Builds on [How FDM Printing Works](/printing/how_fdm_printing_works/#orienting-a-part) (layer strength and overhangs) and [Slicing](/printing/slicing/#question-three-what-holds-up-an-overhang) (Bambu Studio's support threshold). The examples use a Bambu Lab A1 mini and Bambu Studio.
:::

Bambu Studio has a button that turns a part to the "best" way up on its own. Press it on a shelf bracket and it will usually choose well for printing: few overhangs, a broad base on the plate. It can't choose for the shelf. Its documentation lists what it weighs, and the load the part will carry isn't on the list.

That gap is the idea this article follows. Orientation is the one setting decided before any slicing, and it decides four things at once: where the part is strong, what needs support, how well it holds the plate, and which faces come out clean. A slicer can judge three of them; only the person printing knows the fourth. The article weighs all four, then looks at the supports that orientation can't avoid.

## Idea One: Four Things Orientation Decides

Turning a part on the plate changes four outcomes together, and they often disagree:

- **Strength.** A part is weakest between layers. [How FDM Printing Works](/printing/how_fdm_printing_works/#orienting-a-part) explains why, and the rule that follows: lay a part so its load runs along the layers.
- **Supports.** Any surface sloping less than Bambu Studio's support threshold needs support under it, which costs plastic and time and marks the face it touches.
- **Plate contact.** A broad, stable base holds the plate through the whole print. A tall part on a narrow base can be knocked loose as the nozzle moves.
- **Appearance.** The faces that touch supports, and to a lesser degree the face on the plate, come out different from the rest. A face shown to the world should face up or out.

<figure>
  <img src="/images/printing/orientation_and_supports/bracket.svg" alt="A shelf bracket, an L with two 40 mm legs, printed three ways. A: standing as it hangs, with the shelf leg sticking out at the top: the shelf leg needs support under it, and the load pulls the corner apart across the layers. B: lying on its side, the L's outline flat in every layer: no support, and the load runs along the layers. C: upside down, with the shelf leg on the plate: no support and the most contact with the plate, but the load still bends the corner across the layers." width="900" loading="lazy">
  <figcaption>B wins on strength and supports. C wins on plate contact, and a slicer looking only at printability might choose it.</figcaption>
</figure>

The shelf bracket from [How FDM Printing Works](/printing/how_fdm_printing_works/#practice) shows the trade. Lying on its side (B) is the strong way, as that article's practice question finds, and it needs no support either. But the upside-down L (C) also needs no support, and it has more of itself flat on the plate. Judged on printability alone, the two are close. Judged on the shelf, only B will do.

## Idea Two: What Auto-Orient Weighs

With the four outcomes in mind, Bambu Studio's two orientation tools make sense, along with what they leave out. **Lay on Face** offers candidate faces on the model; click one and it goes down on the plate. **Auto orientation** is, in Bambu's words, "the automatic version" of it, choosing the face itself. Its documentation lists what it compares:

- **Overhang area**, kept small, "because overhangs need support and supports can damage the interface surface".
- **Bottom area**, kept large, so the part sticks to the plate.
- **The convex hull of the bottom points**, kept large, for stability: a trapezoid, as Bambu puts it, belongs on its wide base.
- **Appearance area**, so supports stay off surfaces that will be seen.

Every item is about printing the part well. Strength isn't there, because a mesh doesn't say where its load will be. The documentation also warns that it can misjudge bridges, which need no support despite their steep angle. So auto orientation is a good first suggestion for a part that only has to look right, and a part that has to carry a load should be turned by hand, with Lay on Face if that helps.

## Idea Three: The Supports That Remain

Some parts need support whichever way up they go. Bambu's documentation describes what a support is made of, and the trade every support setting makes.

<figure>
  <img src="/images/printing/orientation_and_supports/anatomy.svg" alt="A support under an overhanging shelf. The base is sparse and holds it up from the plate. On top, the interface is a few dense layers that face the part. Between the interface and the part is a gap, the top Z distance: about 0.2 mm when the support is printed in the same filament, 0 with a dedicated support filament. A bigger gap comes off more easily but leaves the supported face rougher." width="900" loading="lazy">
  <figcaption>The gap is what lets the support come off, and it's also why the face above it is rougher than the rest of the part.</figcaption>
</figure>

A support has a sparse **base** and, on top, a few dense **interface** layers facing the part. Between the interface and the part is a gap, the **top Z distance**, and it decides how the face above the support comes out. With supports printed in the same filament as the part, Bambu advises about 0.2 mm, warning that a gap of 0 makes the support "really hard to remove". A bigger gap comes off more easily with a rougher face, and a smaller one gives a better face that is harder to remove. Only a dedicated **support filament** allows a gap of 0 with easy removal, and that needs a printer set up to switch filaments mid-print.

Two more choices from the same documentation:

- **Tree or normal.** Normal supports project the overhang straight down to the plate as a block. Tree supports grow branches up from the plate that spread out to hold the overhang, steered away from the part on the way. The standard profile uses tree supports, as [Slicing](/printing/slicing/#question-three-what-holds-up-an-overhang) notes.
- **Bridges.** A span held at both ends doesn't need support, "because the two ends of the extrusion lines are well supported". Tree supports have a **Max bridge length**; a bridge longer than that gets support only at points along it. How long a span a filament can bridge varies; for PLA Basic, Bambu's datasheet gives 30 mm.

## Idea Four: Painting Supports On and Off

When the automatic supports are almost right, Bambu Studio lets you correct them by hand instead of changing the threshold for the whole part. Its **support painting** tool marks areas on the model as **enforcers**, where support is added, or **blockers**, where it isn't. The documentation adds that, since version 1.10.0, painting enforcers on the vertical faces of tall, thin parts can help keep them from collapsing during the print. A support blocker can also be added as a shape, such as a cube, placed over the area to keep clear.

So the order of work is: choose the orientation for the part's purpose, let the slicer find the overhangs that remain, then paint in or out what it got wrong.

## Where You Might Have Seen This

Woodworkers make the same choice when they lay a part out on a board: which way the grain runs. Wood splits along its grain far more easily than it breaks across it, so a part that has to take a load is laid out with the grain running the way the load pulls. A print's layers are its grain, and choosing the orientation is choosing how to lay it out.

## Safety: Removing Supports

Supports are snapped and pried off, which is where most printing cuts happen.

:::warning[Pull Supports Away From Your Hands]
Use pliers or a flat tool, and push or pull supports away from your body and your other hand: PLA breaks into sharp edges. Wear eye protection when snapping large supports, since pieces can fly. Bambu also notes that supports are easiest to remove within a couple of hours of printing, before damp air softens and bonds some materials, especially nylons and water-soluble supports.
:::

## Practice

Four questions on choosing which way up a part prints.

::::question[1. What Auto-Orient Can't See]{collapsed}
A phone stand only has to sit on a desk and look good. A hook will hold a 2 kg bag. For which is Bambu Studio's auto orientation a sound choice, and why not the other?

:::tip[Solution]{collapsed}
**The phone stand.** Auto orientation weighs overhang area, bottom area, stability and appearance, all printability concerns, which is all the stand needs. **The hook** carries a load, and auto orientation doesn't consider strength: turn it by hand so the load runs along the layers.
:::
::::

::::question[2. The Rough Underside]{collapsed}
A PLA part's supported face comes out rough, with sagging lines. The supports are in the same PLA, with the top Z distance at 0.3 mm. What two settings could you try, and what does each cost?

:::tip[Solution]{collapsed}
**Reduce the top Z distance** toward Bambu's suggested 0.2 mm: a better face, but the support is harder to remove. **Add top interface layers**: a denser platform under the face, which Bambu says improves the supported area's quality, at the cost of a little more plastic. Better still, if the part allows, turn it so that face doesn't need support at all.
:::
::::

::::question[3. A Long Bridge]{collapsed}
A part has a 50 mm horizontal span between two walls, printed in PLA Basic with tree supports and a max bridge length of 10 mm. What does the slicer do with the span?

:::tip[Solution]{collapsed}
It's longer than the max bridge length, so Bambu Studio divides it into equal segments and supports **only the contact points** along it, not the whole underside. (PLA Basic's datasheet gives 30 mm of bridging, so the span would be too long to bridge unaided anyway.)
:::
::::

::::question[4. Which Way Up?]{collapsed}
A rectangular box with an open top, walls 2 mm thick, will hold pens on a desk. It can print open side up or open side down. Which, and why?

:::tip[Solution]{collapsed}
**Open side up.** The floor goes on the plate, so the walls rise straight up with no overhangs and need **no support**; the inside floor is a top surface and comes out clean. Open side down, the floor would be a 2 mm ceiling printed over the box's whole interior, which needs support inside it, or a bridge the full width of the box, and the inside surface would be rough.
:::
::::

## Quick Recap

:::recap
- **Four outcomes**
  Orientation sets strength, supports, plate contact and which faces come out clean, all at once.
- **Strength is yours to judge**
  Lay the part so its load runs along the layers. The slicer doesn't know where the load is.
- **Auto orientation**
  Weighs overhang area, bottom area, stability and appearance; not strength, and it can misjudge bridges. Lay on Face sets a chosen face down.
- **Support anatomy**
  A sparse base, dense interface layers, and a top Z distance gap: about 0.2 mm in the same filament, 0 only with support filament.
- **Bridges and painting**
  Spans held at both ends need no support up to the max bridge length. Paint enforcers and blockers to correct the automatic supports.
:::

::flashcards

## What's Next

With the part turned and the supports set, the file is ready to print. **[First Print and Calibration](/printing/first_print/)** covers what the A1 mini checks before its first layer, and how to judge a first print.

## Further Reading

**Official Documentation**

- [Bambu Studio: Support Structures](https://wiki.bambulab.com/en/software/bambu-studio/support) — support types and styles, top Z distance, interface layers, and max bridge length
- [Bambu Studio: Auto Orientation](https://wiki.bambulab.com/en/software/bambu-studio/auto-orientation) — what the auto-orient button weighs, and where it goes wrong
- [Bambu Studio: Lay on Face](https://wiki.bambulab.com/en/software/bambu-studio/lay-on-face) — choosing the face that goes down on the plate
- [Bambu Studio: Support Painting](https://wiki.bambulab.com/en/software/bambu-studio/support-painting) — enforcers and blockers

**Related Articles**

- [How FDM Printing Works](/printing/how_fdm_printing_works/) — why a part is weakest between layers, and overhang angles
- [Slicing](/printing/slicing/) — the support threshold, measured from horizontal
- [Designing for Print](/printing/design_for_print/) — drawing a part so it needs less support: chamfers, short bridges, split parts
- [Workholding and Surfacing](/cnc/workholding_and_surfacing/) — the CNC router's version of setting a part down: holding stock flat and still
