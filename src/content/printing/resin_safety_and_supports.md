---
date: "2026-12-24 07:00"
title: "Resin Supports and Safety: Holding the Part, Protecting Your Skin"
description: "Where a resin part's supports go and how to check them before printing, then reading a resin's safety data sheet: sensitizers, gloves, spills and waste."
heading: "Resin Supports and Safety"
level: Intermediate
section: printing
deck:
  file: /downloads/printing/resin_safety_and_supports.apkg
  cards: 12
  blurb: "Where a resin part's supports go, finding missing ones in the slices, and reading a resin's SDS."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *3D Printing*, in *Resin Printing*, beside the cards from any other article you've added."
---

:::about
The second article in **Resin Printing**, after [How Resin Printing Works](/printing/how_resin_printing_works/), which explains the peel, the finishing steps and the basic handling rules. This article goes further into both. The supports advice comes from Kudo3D's Bean Printing Guide; the safety detail from Photocentric's safety data sheet for its LCD printer resin, and from the Canadian Centre for Occupational Health and Safety (CCOHS).
:::

Kudo3D's printing guide for the Bean says that adding supports "is subjective and discretionary," and that no software is "intelligent enough to add support automatically without some judgment." A slicer's automatic supports are a starting point, then. The other judgement a resin printer asks for is about the resin itself, which the [first article](/printing/how_resin_printing_works/#safety-with-resin) introduced: a liquid that can cause a lasting allergy.

Three questions cover both:

1. **Where do the supports go?** Under every point that would otherwise print in mid-air, in an orientation that keeps each layer small.
2. **How do you check them before printing?** In the sliced layers, where a missing support shows up as a white dot with nothing under it.
3. **How do you keep resin off your skin?** By reading its safety data sheet, which says what the resin does and what to wear, and how to clean up.

## Question One: Where Do the Supports Go?

A resin part grows downward from the platform, so every layer has to hang from the one before it. A point on the part that faces down, with nothing printed above it yet, has nothing to hang from: the guide calls these **local minima**, "upside-down hills or tips," and each needs a support.

The supports also do a second job. Most models, the guide says, need them "to isolate the shrinkage from the thin base": resin shrinks as it cures, and a part printed flat on the platform would pull against it. So the slicer lifts the part at least 5 mm, and the manual says 5 to 10 mm, over a base only 0.25 to 0.3 mm thick.

<figure>
  <img src="/images/printing/resin_safety_and_supports/supports.svg" alt="A part shaped like a tilted head, as a slicer shows it: lifted 5 to 10 millimetres above the build platform on a row of supports that stand on a thin base 0.25 to 0.3 millimetres thick. The supports meet the part's underside with small pointed tips, thicker where they're longer. The chin, the lowest point, is circled: every low point needs a support. Tilting the part shrinks its largest layers and breaks its symmetry. The printer hangs all of this upside down." width="900" loading="lazy">
  <figcaption>The slicer shows the part right way up; the printer builds it hanging from the platform.</figcaption>
</figure>

### Orientation Comes First

Supports follow from orientation, and the guide calls orientation "a balance" of stability, the number and place of supports, and the size and shape of each layer. Its rules of thumb:

- **Keep it steady.** Put the broad end toward the platform: for a pyramid, the base rather than the tip.
- **Keep the largest layer small.** A smaller layer takes less force to peel off the film, the reason [How Resin Printing Works](/printing/how_resin_printing_works/#the-peel) gives for tilting a part.
- **Break the symmetry.** A symmetric shape can trap more suction, and the same pattern printed on the same spot again and again wears the film and screen fastest.
- **Fewer supports, out of sight.** Each support leaves a mark when it's cut off, so use as few as hold the part, and put their tips on faces nobody looks at.

### Sizing a Support

The guide's rules for the supports themselves pull two ways:

- **Strong enough.** A support that bends during printing leaves horizontal lines on the surface, and a tip too weak lets the part come off its supports. Longer supports need to be thicker; short ones can be thinner. The guide gives mesh supports as a good example of supports that hold steady.
- **Small enough.** A tip larger than it needs to be leaves a large scar where it's cut away.

Not every support can stand on the platform. Some have to start on the part itself, below a feature that overhangs it; the guide's example is a chin. And the steeper an overhang, the more supports it needs, depending on how hard the resin is.

## Question Two: How Do You Check Them Before Printing?

A slicer turns the part into one image per layer, white where the light will cure resin. The guide's check is to look through those images: on a complicated surface, "missing supports can be identified by white dots that are not connected to a prior slice."

<figure>
  <img src="/images/printing/resin_safety_and_supports/islands.svg" alt="Three consecutive slice images, white where the layer cures on black. Layers 120 and 121 show only the part's main section. Layer 122 adds a small white dot to one side, with nothing under it in the layers before: an island, which would cure attached to nothing and needs a support." width="900" loading="lazy">
  <figcaption>A dot that appears with nothing in the layer before is an island: it would cure onto nothing.</figcaption>
</figure>

This article calls such a spot an **island**: when that layer cures, the dot has nothing above it on the part to attach to. Add a support under it and slice again.

The same look through the layers catches two other problems:

- **Cups.** Shrinkage can bend cured layers into a bowl, and a bowl facing the film acts as a suction cup, another form of the vacuum force the first article describes. Reorienting the part, the guide's answer to most separation problems, is the fix, and it notes that harder resins are less prone to it. A hollow part with no vent does the same thing on a larger scale, and [Designing for Print](/printing/design_for_print/#designing-for-resin) covers the vent holes it needs.
- **Fine tips.** The smallest support tips hold least, and the guide suggests longer exposure for the tips and for "the first 10 layers attaching to those tips."

## Question Three: How Do You Keep Resin Off Your Skin?

Every resin comes with a **safety data sheet** (SDS), a document in numbered sections, sixteen on the one below, that lists the product's hazards, first aid, spill clean-up and disposal. In Canada, the Workplace Hazardous Materials Information System (WHMIS) regulations require workers to be told what the products they use can do and how to work with them safely, and CCOHS's advice is to read the SDS for ingredients that can cause an allergy. It's the place to start at home too.

Resins differ, so the example here is one SDS, Photocentric's for its LCD printer resin. Its hazard statements, each a code beginning with H, and the precautions the same sheet gives:

<figure>
  <img src="/images/printing/resin_safety_and_supports/label.svg" alt="An exclamation-mark hazard pictogram, the one used for skin sensitizers, beside four hazard statements from one LCD resin's safety data sheet, each with the precaution the sheet gives. H315, causes skin irritation: gloves, and wash with plenty of soap and water. H317, may cause an allergic skin reaction: gloves every time. H319, causes serious eye irritation: safety glasses, and rinse for 15 minutes and see a doctor. H412, harmful to aquatic life: never down a drain." width="900" loading="lazy">
  <figcaption>Four hazard statements from one resin's SDS, each with the precaution the sheet gives.</figcaption>
</figure>

### Why H317 Matters Most

H317, "May cause an allergic skin reaction," marks a **skin sensitizer**. CCOHS describes how the allergy develops. The chemical gets into the outer layer of the skin and combines with the skin's own proteins, and over four days to three weeks the immune system learns to recognise it, with no sign of damage. Someone can handle a sensitizer for "a lifetime or only a few days" before that happens. After it has happened, each new contact brings itching, redness, swelling or blisters, usually starting within 12 hours, worst after three or four days, and easing over about a week. The sensitization "may remain with the individual throughout life," and the remedy CCOHS gives is to avoid the substance from then on.

That's why a splash that does nothing today still matters: the cost is an allergy to a hobby's main material. CCOHS also notes that skin already damaged, by cuts or by irritation, lets allergens in more easily, and H315 says this resin irritates.

### Gloves, and Their Limits

The first article gives UL Research Institutes' advice: nitrile or neoprene chemical-resistant gloves. CCOHS adds the limit: "No glove material will remain impervious to a specific chemical forever." A chemical works its way through intact glove material over time, the **breakthrough time**, which can be seconds for some chemicals and days for others. So a glove with resin on it is a glove to change, not to keep working in, and a resin-covered glove shouldn't touch a phone, a door handle or your face.

### When It Goes Wrong

The Photocentric SDS's own instructions:

- **On skin:** take off contaminated clothing and wash "immediately with plenty of soap and water."
- **In an eye:** "Bathe the eye with running water for 15 minutes. Consult a doctor." The sheet asks for safety glasses and an eye bath to hand.
- **Spilled:** "Absorb into dry earth or sand," then into "a closable, labelled salvage container for disposal," and keep it out of drains.
- **Disposal:** through a disposal service, under local rules; for a household, that's the municipal hazardous-waste collection the [first article](/printing/how_resin_printing_works/#safety-with-resin) mentions. H412 is why: the resin harms aquatic life, so none of it goes down a sink, including the wash alcohol it's dissolved in.

## Where You Might Have Seen This

The exclamation-mark pictogram and the "May cause an allergic skin reaction" line are on products well beyond resin. CCOHS's list of materials behind allergic skin reactions at work includes epoxy and polyester resins for painters, epoxy for mechanics and jewellers, and methacrylates for dental technicians. The same SDS habit applies to two-part epoxies and many glues.

## Practice

Four questions on supports and on resin's hazards.

::::question[1. The Low Points]{collapsed}
A figure is to print standing upright with its arms held out sideways. Which parts need supports, and why can't the slicer leave them out?

:::tip[Solution]{collapsed}
The **underside of each arm**, and any other point facing down with nothing below it: the hands, the chin. Each is a local minimum. Printed without a support, its first layer would cure attached to nothing, an island, and stick to the film instead of the part.
:::
::::

::::question[2. The Thick Base]{collapsed}
Why not skip the supports and print a solid block straight onto the platform with a thick base?

:::tip[Solution]{collapsed}
Resin **shrinks as it cures**, and a thick base shrinks enough to **peel the part off the platform**. The guide uses a base of 0.25 to 0.3 mm and supports to isolate the part from that shrinkage. A solid block also has a large layer area, which raises the separation force at every peel.
:::
::::

::::question[3. Reading the Sheet]{collapsed}
A new resin's SDS lists H317 and H319. What do they mean, and what do you wear?

:::tip[Solution]{collapsed}
**H317**: may cause an allergic skin reaction, a sensitizer, so **chemical-resistant gloves** every time it's handled. **H319**: causes serious eye irritation, so **safety glasses**, with water at hand to rinse for 15 minutes.
:::
::::

::::question[4. No Reaction Yet]{collapsed}
Someone has spilled resin on their hands a few times without any rash, and concludes they aren't sensitive to it. What does CCOHS say?

:::tip[Solution]{collapsed}
That proves nothing. Sensitization takes **four days to three weeks** with **no visible sign**, and someone can handle a sensitizer for "a lifetime or only a few days" before it happens. Once it does, the allergy **may last for life**. Gloves every time.
:::
::::

## Quick Recap

:::recap
- **Local minima**
  Every point facing down with nothing above it needs a support, or it prints as an island.
- **Lift and base**
  The part sits 5 to 10 mm up on supports over a 0.25–0.3 mm base, so shrinkage can't peel it off.
- **Orientation**
  Steady, small layers, symmetry broken, few supports, tips on hidden faces.
- **Support size**
  Longer ones thicker; tips strong enough to hold, small enough not to scar.
- **Check the slices**
  A white dot unconnected to the layer before is a missing support. Watch for cups and unvented hollows.
- **SDS**
  Numbered sections: hazards, first aid, spills, disposal. Read it for each resin.
- **H317**
  Skin sensitizer: the allergy builds unseen over days to weeks and can last for life.
- **Gloves**
  Nitrile or neoprene; no glove keeps a chemical out forever, so change one that's been splashed.
- **Accidents**
  Skin: soap and plenty of water. Eye: rinse 15 minutes, see a doctor. Spill: absorb, bag, label; never a drain.
:::

::flashcards

## What's Next

This completes Resin Printing for now. For designing parts that print well on either kind of printer, including hollowing and venting for resin, see **[Designing for Print](/printing/design_for_print/)**.

## Further Reading

**Sources**

- [Kudo3D Bean Printing Guide v1.1](https://www.dropbox.com/s/khlvgefbmk0j4ew/Bean%20Printing%20Guide%20v1.1.pdf?dl=0) — orientation, supports, checking the slices, and the forces on a layer
- [Photocentric 3D printer resin SDS (PDF)](https://info.sculpteo.com/hubfs/Material%20documentation/Ultracur3D%C2%AE%20EPD%201006/Safety-Data-Sheet-Photopolymer-3D-Printer-LCD-Resin.pdf) — hazard statements, first aid, spills and disposal for one LCD resin
- [CCOHS: Allergic Contact Dermatitis](https://www.ccohs.ca/oshanswers/diseases/allergic_derm.html) — how sensitization develops, and WHMIS's skin sensitizer class
- [CCOHS: Glove Selection](https://www.ccohs.ca/oshanswers/prevention/ppe/gloves.html) — permeation, breakthrough time, and why no glove is impervious forever

**Related Articles**

- [How Resin Printing Works](/printing/how_resin_printing_works/) — the peel, the finishing steps, and the first rules for handling resin
- [Orientation and Supports](/printing/orientation_and_supports/) — the same questions on a filament printer
- [Designing for Print](/printing/design_for_print/) — hollowing and venting a resin part
