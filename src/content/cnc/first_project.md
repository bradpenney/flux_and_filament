---
date: "2026-12-23 10:30"
title: "A First Project: A V-Carved Name Sign From Drawing to Finished Part"
description: "One job end to end: a V-carved name sign cut free on tabs. The order of cuts, two bits in two files, the numbers worked out, and the run at the machine."
heading: "A First Project"
level: Beginner
section: cnc
deck:
  file: /downloads/cnc/first_project.apkg
  cards: 12
  blurb: "A V-carved name sign end to end: the order of cuts, two bits in two files, the numbers, the run and the finish."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *CNC*, in *A First Project*, beside the cards from any other article you've added."
---

:::about
The first article in **[A First Project](/cnc/a_first_project/)**. Puts the whole CNC section to work on one job. It leans hardest on [CAM Basics](/cnc/cam_basics/), [V-Carving](/cnc/v_carving/), [Workholding and Surfacing](/cnc/workholding_and_surfacing/), [Running a Job](/cnc/running_a_job/) and [Probing and Tool Changes](/cnc/probing_and_tool_changes/), and links back to each step rather than repeating it.
:::

A routed name sign, the kind on a cottage door or a house-number post, is a good first job because it needs almost everything a small CNC router does and nothing exotic. Lettering is V-carved into the face, then the outline is cut all the way through to free the sign from the board. That's two bits, two kinds of toolpath, a cut through the full thickness, and a part that has to stay put until the end.

Each step below has its own article. This one is about how they fit together on a real job, and the decisions that only show up when they do. Four ideas carry it:

1. **The order is planned first.** The cut that frees the part goes last, and everything that holds the board is placed around it.
2. **Each bit gets its own numbers and its own file.** The feeds come from the bit maker's chart, and GRBL's lack of tool changes means one file per bit.
3. **At the machine, the zeros are set once and Z is found twice.** X and Y never move between bits; Z is probed again for each.
4. **Off the machine, the tabs are the last cut.** They're broken and sanded flush by hand.

## Idea One: Plan the Order Around the Last Cut

Before anything is drawn, the job's order is fixed by one fact: once the outline is cut through, the sign is held only by its tabs. Every other cut has to happen while the board is still whole and clamped.

So the V-carve runs first and the profile runs last. The V-carve is also the cut most sensitive to the stock moving or sitting unevenly: [V-Carving](/cnc/v_carving/#idea-two-the-bits-angle-sets-how-deep-it-goes) shows that every 0.1 mm the surface sits off Z zero changes a 90° groove's width by 0.2 mm. A board flat on a surfaced spoilboard, as [Workholding and Surfacing](/cnc/workholding_and_surfacing/#idea-four-surfacing-makes-the-spoilboard-flat-to-the-machine) describes, is the starting point.

<figure>
  <img src="/images/cnc/first_project/plan.svg" alt="The job seen from above. A 300 by 140 millimetre board, 18 millimetres thick, with work zero at its front-left corner and Z zero on its top. A 200 by 80 millimetre sign is centred on it with its lettering in the middle, V-carved first. A dashed path runs 3.175 millimetres outside the sign: the centre of the quarter-inch bit for the outside profile. Four tabs on the long sides hold the sign after the last pass. Clamps hold each end of the board, 23.6 millimetres clear of the bit's outer edge." width="900" loading="lazy">
  <figcaption>The board is bigger than the sign on purpose: the margin is where the clamps go.</figcaption>
</figure>

The board is then sized for the holding, not only for the sign. The example here is a 200 × 80 mm sign from an 18 mm pine board 300 × 140 mm. The outside profile's path runs one bit radius out, 3.175 mm for a 1/4-inch bit, so the bit's outer edge reaches 6.35 mm beyond the sign: at 256.35 mm on the right. Clamps on the board's ends, starting at 280 mm, sit 23.6 mm clear of that edge. [Workholding and Surfacing](/cnc/workholding_and_surfacing/#idea-two-clamps-live-in-the-toolpaths-space) asks for a margin wider than the bit's radius; this is several times that.

## Idea Two: Two Bits, Two Files

With the order fixed, the job is built in FreeCAD's CAM workbench, CAM being computer-aided manufacturing: the part of the software that turns a drawing into toolpaths. One Job holds both operations, as [CAM Basics](/cnc/cam_basics/#idea-one-a-job-holds-the-model-the-stock-and-the-tool) sets out, with the stock set to the board's real size.

### The V-Carve

The lettering comes first. It's text from the Draft workbench's ShapeString, cut with FreeCAD's Vcarve operation and a 90° V-bit 12.7 mm (1/2 inch) across, following the steps in [V-Carving](/cnc/v_carving/#idea-four-from-text-to-a-vcarve-operation). The choice that matters is the font. A 90° bit cuts a stroke to half its width in depth, and can't cut a stroke wider than its own 12.7 mm diameter. A bold font with strokes up to 8 mm wide keeps the deepest cut to 4 mm, well inside the bit, with no strips left uncut down the middle. The V-bit's Tool Controller takes its feed and speed from its own maker's chart.

### The Profile

The outline comes second. It's an outside Profile with compensation on, using a 1/4-inch two-flute upcut spiral. Upcut because the chips have to climb out of a slot 18 mm deep, which [Router Bits](/cnc/router_bits/#idea-one-a-bit-is-a-spiral-that-lifts-or-presses) calls the upcut's strength; the cost is some fuzz along the sign's top edge, which sanding removes. Its flutes have to be longer than the 18.5 mm cut.

Its feed comes from the chart, worked the way [Feeds and Speeds](/cnc/feeds_and_speeds/#idea-three-working-it-out-from-the-chart) does it:

1. **Chip load.** Amana Tool's chart for its two-flute spiral plunge bits gives 0.005 to 0.007 inch per tooth for a 1/4-inch bit in softwood or hardwood: 0.127 to 0.178 mm.
2. **Spindle speed.** The DWP611 at dial 1, about 16,000 RPM.
3. **Multiply.** 16,000 × 2 × 0.127 mm = **4,064 mm a minute** at the low end of the chip load.
4. **Plunge.** The same chart gives ramp-down feed as the feed rate divided by the number of flutes: 4,064 ÷ 2 = **2,032 mm a minute**.

Depth is set for the chart too, which assumes a cut no deeper than the bit's diameter, 6.35 mm. A Step Down of 4 mm to a Final Depth of −18.5 mm stays inside that, and puts the last 0.5 mm into the spoilboard so the bottom edge comes out clean. That's five passes:

<figure>
  <img src="/images/cnc/first_project/section.svg" alt="A side section through the profile cut. The 18 millimetre board sits on the spoilboard with Z zero on its top. The slot the quarter-inch bit cuts, 6.35 millimetres wide, between the sign and the waste, is cut in five passes: Z minus 4, minus 8, minus 12, minus 16, and minus 18.5, the last 0.5 millimetres into the spoilboard. On the sign's top, a V-carved stroke 8 millimetres wide and 4 millimetres deep was cut first." width="900" loading="lazy">
  <figcaption>Four full passes and a short fifth. The V-carve on top was cut before any of them.</figcaption>
</figure>

Two dressups finish the profile, both from [CAM Basics](/cnc/cam_basics/#idea-five-keep-the-part-where-it-is): **Tags**, four tabs moved to the long sides where they're easiest to sand, and a **Ramp entry**, so the bit eases into the wood instead of plunging. Direction is the last setting: climb leaves the cleaner wall but loads a light machine harder, so [CAM Basics](/cnc/cam_basics/#idea-four-which-way-around-the-part) suggests cutting a scrap test both ways first.

Clearance Height and Safe Height go above the tallest clamp, so that rapid moves pass over them.

### Writing the Files

Last comes the output. GRBL can't change tools, and treats `M6` as an unsupported command. So the Job's **Order Output By** is set to **Tool** with **Split Output** on, as [Probing and Tool Changes](/cnc/probing_and_tool_changes/#idea-four-one-file-per-bit) describes, and the `grbl` post-processor writes two files: one for the V-bit, one for the spiral. Run the CAM Simulator on the whole job before posting it, and open each file to check that it starts with the units and work offset and runs `M3` with the speed you set.

## Idea Three: At the Machine

With two files written, the work moves to the machine. This is the sequence, with each step's details in the article linked.

1. **Clamp the board** at its ends, flat on the spoilboard.
2. **Home** (`$H`), so machine zero is known ([Running a Job](/cnc/running_a_job/#idea-two-home-then-zero)).
3. **Zero X and Y** at the board's front-left corner, where the Job's origin is. These zeros are set once for the whole job.
4. **Fit the V-bit and probe Z** on the touch plate, then take the clip off ([Probing and Tool Changes](/cnc/probing_and_tool_changes/#idea-three-g382-and-setting-z-from-the-plate)).
5. **Check the first file** without cutting: look at it in the visualizer, send it through GRBL's `$C` check mode, raise Z above the clamps and trace the Outline, and for a new file, an air run with the spindle off ([Running a Job](/cnc/running_a_job/#idea-three-check-the-file-without-cutting)).
6. **Run the V-carve.** Set the dial, start the spindle at its switch, and start the job.
7. **Change bits.** Raise Z well clear, stop the spindle at its switch, and fit the 1/4-inch spiral. Don't touch X or Y.
8. **Probe Z again** for the new bit, and take the clip off.
9. **Check and run the profile**, the same way as the first file.

Step 7 is where a two-bit job usually goes wrong. Zeroing X and Y again for the second bit, even by a millimetre, moves the outline relative to the lettering, and the sign comes out off-centre. Only Z belongs to the bit; X and Y belong to the board.

## Idea Four: Off the Machine

With the profile done, the sign is still in the board, held by its four tabs. Unclamp the board, cut or break the tabs, and sand each stub flush with the edge. Sand the top edge where the upcut lifted fibres, and lightly sand the face, keeping clear of the V-carve's crisp edges and points: a V-carve's corners are part of the lettering.

## Where You Might Have Seen This

Routed wooden signs are everywhere once you look: cottage and house names, house numbers on a post at the end of a lane, the trail markers and campsite signs in parks. Many are V-carved letters in a plain board, the same two-bit job as this one.

## Safety: Check Before Each File, Not Once

The safety habits from the earlier articles apply twice on a two-bit job, once for each file. The touch plate's clip comes off before the spindle starts, every time Z is probed ([Probing and Tool Changes](/cnc/probing_and_tool_changes/#safety-the-clip-comes-off-before-the-spindle-starts)). Each file is checked before it runs, because the second file's toolpath passes closer to the clamps than the first. Stay at the machine for the profile's last pass: that's when a tab that's too thin can let the part move. Wear eye protection throughout.

## Practice

Four questions on the job's numbers and order.

::::question[1. The Top of the Chart]{collapsed}
What feed rate goes with the high end of the chart's chip load, 0.178 mm, at the same 16,000 RPM?

:::tip[Solution]{collapsed}
feed rate = RPM × flutes × chip load = 16,000 × 2 × 0.178 mm = **5,696 mm a minute** (5,690 using the exact 0.1778 mm). The low end, 4,064, is the better start on a light machine.
:::
::::

::::question[2. Profile First?]{collapsed}
Why not cut the profile first and the lettering second?

:::tip[Solution]{collapsed}
**Once the profile is cut, the sign is held only by its tabs.** The V-carve would then be cut into a part that can flex or shift, and a V-carve's width changes with every fraction of a millimetre of height. The cut that frees the part goes last.
:::
::::

::::question[3. After the Bit Change]{collapsed}
After the V-carve, you fit the 1/4-inch spiral. Which zeros do you set again?

:::tip[Solution]{collapsed}
**Only Z.** The new bit sticks out of the collet a different amount, so Z is probed again. X and Y belong to the board; setting them again would shift the outline relative to the lettering.
:::
::::

::::question[4. Clamps Moved In]{collapsed}
The board is shorter, and the right-hand clamp now starts at 265 mm. With the sign's right edge at 250 mm and a 1/4-inch bit, how much clearance is left?

:::tip[Solution]{collapsed}
The bit's centre runs 3.175 mm out, at 253.175 mm, and its outer edge another 3.175 mm beyond, at 256.35 mm. The clamp starts at 265, so **8.65 mm clear**. That's still more than the bit's radius, but leaves little room for a clamp that sits slightly off where you measured it.
:::
::::

## Quick Recap

:::recap
- **Order**
  The cut that frees the part goes last; the V-carve runs while the board is whole and clamped.
- **Board size**
  Bigger than the part, so clamps sit outside the bit's outer edge, one radius beyond the path.
- **Profile numbers**
  1/4-inch two-flute upcut at 16,000 RPM: 4,064 mm a minute from Amana's 0.127 mm chip load, ramp at half, Step Down 4 mm to −18.5 mm in five passes.
- **Two files**
  GRBL can't change tools: Order Output By Tool with Split Output gives one file per bit.
- **Zeros**
  X and Y once, at the board's corner; Z probed again for every bit.
- **Each file checked**
  Visualizer, `$C`, Outline above the clamps, and an air run for a new file.
- **Tabs**
  Break or cut them, sand flush, and sand the upcut's fuzz from the top edge.
:::

::flashcards

## What's Next

The sign is cut, and the shop is full of dust. **[Dust, Noise and Finishing](/cnc/dust_and_finishing/)** covers what that dust does to lungs and how it burns, the noise limit a long job runs into, and sanding and finishing the sign.

## Further Reading

**Reference Data**

- [Amana Tool: 2 Flute Solid Carbide Spiral Plunge for Solid Wood](https://cdn.shopify.com/s/files/1/1558/5651/files/Solid-Carbide-Spiral-Plunge-Solid-Wood-v5.pdf) — the 1/4-inch chip loads and the ramp-down formula used here
- [DeWalt DWP611 Instruction Manual](https://www.manualslib.com/manual/879147/Dewalt-Dwp611.html) — the dial settings and their speeds

**Related Articles**

- [CAM Basics](/cnc/cam_basics/) — the Job, Profile, heights and dressups
- [V-Carving](/cnc/v_carving/) — the depth rule and the widest stroke a V-bit can cut
- [Workholding and Surfacing](/cnc/workholding_and_surfacing/) — clamps, tabs and a flat spoilboard
- [Running a Job](/cnc/running_a_job/) — homing, zeroing and checking a file
- [Probing and Tool Changes](/cnc/probing_and_tool_changes/) — finding Z again for each bit
