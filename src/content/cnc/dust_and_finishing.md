---
date: "2026-12-23 16:30"
title: "Dust, Noise and Finishing: The Work Around a CNC Cut"
description: "Why router dust is a health and fire hazard, capturing and cleaning it, the noise limit a long job runs into, and sanding and finishing a routed part."
heading: "Dust, Noise and Finishing"
level: Beginner
section: cnc
deck:
  file: /downloads/cnc/dust_and_finishing.apkg
  cards: 12
  blurb: "Why fine wood dust is a health and fire hazard, capturing and cleaning it, the noise limit, and sanding and finishing."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *CNC*, in *A First Project*, beside the cards from any other article you've added."
---

:::about
The second article in **[A First Project](/cnc/a_first_project/)**, after [the V-carved sign](/cnc/first_project/), which ends with the sign still on its tabs. It applies to every job in the CNC section.
:::

A router turns a board into a part and a pile of dust, and the dust is the part most people think about least. A V-carve and a profile like the ones in [A First Project](/cnc/first_project/) cut away a good share of the board, and most of it leaves the bit as fine chips and dust. On top of that comes the noise of a router running for as long as the job takes, and, once the part is cut, sanding that makes more dust still.

This article covers the work around the cut. Four ideas:

1. **Fine wood dust is a health hazard.** Routing and sanding make the finest, and the finest is what does harm.
2. **Capture it at the source, and clean without raising it.** Extraction at the bit, a HEPA vacuum, and never compressed air.
3. **Dust can burn.** Fine dust is fuel, and a cloud of it can do worse.
4. **Noise has a time limit.** Every 3 dB louder halves how long you can listen safely.

A last section finishes the part: sanding through the grits, and the finish.

## Idea One: Fine Wood Dust Is a Health Hazard

The Canadian Centre for Occupational Health and Safety (CCOHS) states it plainly: wood dust is classed as carcinogenic to humans (Group 1) by the International Agency for Research on Cancer, causing cancer of the nasal cavity, the sinuses and the upper throat. It's also linked to irritation of the eyes, nose and throat, to dermatitis, and to effects on the lungs, including reduced lung capacity, allergic reactions and occupational asthma.

How much of a problem a job makes depends on the dust. CCOHS notes that the fine dust from shaping, routing and sanding is associated with higher exposure, that hardwoods generally produce more dust than softwoods, and that dry wood produces more. Species matter too. Among the woods in CCOHS's table:

- **Pine** — skin irritation, contact dermatitis, rhinitis, asthma.
- **Maple** — rhinitis, asthma.
- **Oak** — nasal cancer.
- **Western red cedar** — asthma, allergic contact dermatitis, and a sensitizer: an allergy that can build with repeated exposure. Its exposure limit is half that of other woods.

The exposure isn't only while cutting. CCOHS points out that dust becomes airborne again when it's cleaned off surfaces and equipment, including when the bag of a dust extractor is emptied.

## Idea Two: Capture It at the Source, and Clean Without Raising It

The most effective dust control removes the dust where it's made, before it reaches the air you breathe. For woodworking, CCOHS's first recommendation is local exhaust ventilation with high-efficiency particulate air (HEPA) filters, designed for the equipment in use, routers included. On a hobby CNC router, that means a hood around the bit connected to a vacuum or dust extractor with a HEPA filter, so the dust is drawn away as the bit throws it out.

Cleaning up is the other half, and CCOHS's guidance is specific:

- **Use a HEPA vacuum or wet methods**, wiping surfaces with a damp rag or mop, so the dust isn't put back into the air.
- **Never use compressed air** to blow dust off equipment, furniture or clothing.
- **Wash up** when the job's done: hands and face before eating or drinking, and dusty clothes washed.
- **Wear respiratory protection when appropriate.** CCOHS lists NIOSH-approved particulate respirators (the US National Institute for Occupational Safety and Health) in its recommendations.

Clearing dust from the cut matters for another reason: [Feeds and Speeds](/cnc/feeds_and_speeds/#safety-heat-is-the-hazard) warns that a bit rubbing instead of cutting heats up, and fine dust around it can smoulder.

## Idea Three: Dust Can Burn

That smoulder is a reminder that wood dust is fuel. CCOHS lists wood among the combustible dusts, materials that, finely divided, can catch fire and explode. Its "dust pentagon" sets out what each needs.

<figure>
  <img src="/images/cnc/dust_and_finishing/pentagon.svg" alt="The dust pentagon from CCOHS. Fuel (the dust itself), oxygen (the air) and an ignition source (a spark or a hot bit) make the fire triangle. A dust explosion adds two more: dispersion, dust suspended in the air, and confinement, as in a bin, a duct or a room. Flash fires can happen without confinement." width="900" loading="lazy">
  <figcaption>A layer of dust needs three things to burn. A cloud of it, confined, has all five.</figcaption>
</figure>

A fire needs the first three: fuel, oxygen and an ignition source. A dust explosion adds **dispersion**, the dust suspended in air, and **confinement**, an enclosed space where pressure can build. CCOHS adds that the first explosion shakes loose dust that has settled nearby, which then ignites in a second explosion that's often worse. A hobby shop isn't a sawmill, but the practical lesson scales down: don't let dust build up on surfaces and in the machine, empty the extractor before it's full, and keep sparks and heat away from where dust collects.

## Idea Four: Noise Has a Time Limit

A router running for the length of a job is a long noise exposure, and hearing damage depends on both how loud and how long. Canadian limits are set as a **criterion level**, the steady level permitted for a full eight-hour day, and an **exchange rate**, how quickly the allowed time shrinks as the level rises. CCOHS's table gives Nova Scotia's as 85 dBA with a 3 dBA exchange rate: every 3 dB louder halves the time.

<figure>
  <img src="/images/cnc/dust_and_finishing/noise.svg" alt="Bars of the maximum daily noise exposure at a criterion level of 85 dBA with a 3 dBA exchange rate, as in Nova Scotia: 85 dBA for 8 hours, 88 for 4 hours, 91 for 2 hours, 94 for 1 hour, 97 for 30 minutes and 100 for 15 minutes. Every 3 decibels louder halves the time." width="900" loading="lazy">
  <figcaption>At 100 dBA, the whole day's allowance is used up in a quarter of an hour.</figcaption>
</figure>

CCOHS explains why the 3 dB rule is the logical one: a sound 3 dB louder carries twice the energy, so half the time gives the same dose. The [Decibels](/radio/decibels/) article in Radio works through that same factor of two. The practical upshot for a router is to wear hearing protection for the whole job, not only when it seems loud, since a long job at a moderate level can add up to more than a short loud one.

## Finishing the Part

With the dust under control, the part from [A First Project](/cnc/first_project/#idea-four-off-the-machine) still needs its tabs sanded flush and its surfaces finished. Wikipedia's wood finishing article describes the method: a **sanding schedule** that starts coarse enough to remove defects and works through finer grits, each removing the scratches of the one before.

<figure>
  <img src="/images/cnc/dust_and_finishing/grits.svg" alt="Six squares of wood, sanded at 80, 100, 120, 150, 180 and 220 grit, each with finer scratches than the last. Wikipedia's typical sanding schedule runs 80, 100, 120, 150, then 180 and sometimes 220, along the grain; each grit removes the scratches the one before left." width="900" loading="lazy">
  <figcaption>Start where the surface needs it: a smooth, freshly routed face can begin finer than 80.</figcaption>
</figure>

A typical schedule, sanding along the grain, runs 80, 100, 120, 150 and then 180, sometimes 220; Wikipedia notes the exact steps are trial and error, depending on the wood and the finish. Two details depend on the finish:

- **Oil finishes show scratches.** Wikipedia notes that oil tends to highlight sanding scratches, which is why sanding to a higher grit is worth it under an oil finish.
- **Water-based finishes raise the grain.** Sanding leaves tiny ridges and slivers of wood that swell and stand up when wetted, leaving a fuzzy surface. The fix is to wet the surface with water first, let it dry, and sand lightly before finishing.

On a V-carved sign, keep sanding off the lettering itself: the crisp edges and sharp points are what the V-carve was for, and sandpaper rounds them quickly.

### Oily Rags Can Catch Fire on Their Own

Rags used to apply an oil finish are a fire hazard as they dry. Wikipedia's linseed oil article explains why: the oil hardens by reacting with oxygen, the reaction gives off heat, and a rag spreads the oil over a large surface where that heat can build until the rag ignites, with no spark involved. Never leave oily rags crumpled in a pile or a bin, and follow the finish's label for how to dry and dispose of them.

## Where You Might Have Seen This

Any cabinet shop or school wood shop is built around the same controls: ducted dust collection at each machine, a rule against blowing benches off with an air hose, hearing protection signs at the saws, and a metal can with a lid for oily rags.

## Safety: The Short List

The habits, in one place:

- **Extract at the bit** with a HEPA-filtered vacuum or extractor, and run it for every cut.
- **Clean with the vacuum or a damp cloth**, never compressed air, and empty the extractor before it's full.
- **Protect your lungs** with a particulate respirator when extraction can't keep up, and especially when sanding.
- **Protect your hearing** for the whole job.
- **Keep dust from building up**, and keep heat and sparks away from it.
- **Deal with oily rags** at once, as the finish's label directs.

## Practice

Four questions on dust, noise and finishing.

::::question[1. The Quick Clean-Up]{collapsed}
After a job, the machine's rails are covered in fine dust. What's wrong with blowing it off with compressed air, and what should you use?

:::tip[Solution]{collapsed}
**Compressed air puts the fine dust back into the air you breathe**, and CCOHS says not to use it. Use a HEPA vacuum, or wipe with a damp cloth.
:::
::::

::::question[2. A Longer Job]{collapsed}
A job takes 2 hours, and the router measures 94 dBA where you stand. Under an 85 dBA, 3 dBA rule, how long could you be exposed without hearing protection?

:::tip[Solution]{collapsed}
94 dBA is 9 dB over 85, three halvings of 8 hours: **1 hour**. A 2-hour job at that level is twice the day's allowance, so wear hearing protection throughout.
:::
::::

::::question[3. Fuzzy After the Finish]{collapsed}
A sign sanded to 180 grit comes out fuzzy after a water-based finish. What happened, and how is it prevented next time?

:::tip[Solution]{collapsed}
**Grain raising.** The water swelled the sanding ridges and lifted slivers of wood. Wet the surface with water first, let it dry, and sand lightly before applying the finish.
:::
::::

::::question[4. The Rag in the Bin]{collapsed}
Why is a crumpled rag from an oil finish, dropped in a wastebasket, a fire risk?

:::tip[Solution]{collapsed}
**The oil hardens by reacting with oxygen, and the reaction gives off heat.** Spread over a rag's large surface and trapped in a pile, the heat can build until the rag ignites on its own: spontaneous combustion.
:::
::::

## Quick Recap

:::recap
- **Wood dust**
  IARC Group 1 carcinogen (nasal cancer); also irritation, dermatitis, asthma. Routing and sanding make the fine dust that matters.
- **Species**
  Hardwoods and dry wood make more dust. Western red cedar is a sensitizer, with half the exposure limit.
- **Capture and clean**
  Extract at the bit with HEPA filtration; clean with a HEPA vacuum or a damp cloth; never compressed air.
- **Combustible dust**
  Fire needs fuel, oxygen, ignition; an explosion adds dispersion and confinement. Don't let dust build up.
- **Noise**
  Nova Scotia: 85 dBA for 8 hours, halved for every 3 dB more. Hearing protection for the whole job.
- **Finishing**
  Sand along the grain, about 80 → 180 or 220. Oil shows scratches; water raises grain, so wet, dry and sand lightly first.
- **Oily rags**
  Can ignite on their own as they dry. Never leave them crumpled.
:::

::flashcards

## What's Next

That's the end of the CNC section's path, from the two zeros to a finished part. The machine's starting point is still where every job begins: **[Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/)** covers homing and work zero.

## Further Reading

**Health and Safety**

- [CCOHS: Wood Dust](https://www.ccohs.ca/oshanswers/chemicals/wood_dust.html) — health effects, species, controls, cleaning and exposure limits
- [CCOHS: Combustible Dust](https://www.ccohs.ca/oshanswers/chemicals/combustible_dust.html) — the dust pentagon and primary and secondary explosions
- [CCOHS: Noise, Occupational Exposure Limits in Canada](https://www.ccohs.ca/oshanswers/phys_agents/exposure_can.html) — criterion levels and exchange rates by province

**Finishing**

- [Wikipedia: Wood finishing](https://en.wikipedia.org/wiki/Wood_finishing) — sanding schedules, grain raising, and kinds of finish
- [Wikipedia: Linseed oil](https://en.wikipedia.org/wiki/Linseed_oil) — why oily rags can ignite

**Related Articles**

- [A First Project](/cnc/first_project/) — the sign this article finishes
- [Feeds and Speeds](/cnc/feeds_and_speeds/) — the rubbing bit that heats up in fine dust
- [Decibels](/radio/decibels/) — why 3 dB is a factor of two, in Radio
