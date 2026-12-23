---
date: "2026-12-22 19:00"
title: "CAM Basics: From a FreeCAD Model to Toolpaths"
description: "A model has no bit in it. CAM decides where the bit's centre travels: which side of the line, how deep each pass, which way around, and what holds the part."
heading: "CAM Basics"
level: Beginner
section: cnc
deck:
  file: /downloads/cnc/cam_basics.apkg
  cards: 14
  blurb: "Turning a FreeCAD model into toolpaths: the Job and Tool Controller, offsetting the bit's centre, depth in passes, climb and conventional milling, tags and ramps, and post-processing for GRBL."
  detail: "12 concept cards and 2 practice problems. They join your *Flux & Filament* deck under *CNC*, in *CAD/CAM Workflow*, beside the cards from any other article you've added."
---

:::about
Builds on [Router Bits](/cnc/router_bits/) and [Feeds and Speeds](/cnc/feeds_and_speeds/). The steps use FreeCAD's CAM workbench, called the Path workbench before FreeCAD 1.0; the ideas are the same in any CAM program.
:::

Draw a 50 mm square in a computer-aided design (CAD) program, send a 1/4-inch bit straight along its outline, and the part that drops out measures 43.65 mm. The bit is 6.35 mm wide, and running its centre along the line cuts half its width into each side. Every toolpath has this problem in some form, because the model describes the part, and the machine needs to be told where the bit's **centre** goes.

That's the job of CAM (computer-aided manufacturing) software, and it's the spine of this article: every setting in a CAM program is a decision about the path of the bit's centre. Which side of the line it runs on, how deep it goes on each pass, which way around the part it travels, and where it leaves material uncut so the part stays put. The article takes those decisions in that order, after setting up the two things every path needs, a job and a tool.

## Idea One: A Job Holds the Model, the Stock and the Tool

In FreeCAD, toolpaths live in the CAM workbench, and everything starts with a **Job**. A Job ties together the model of the part, the **stock** (the block of material it will be cut from, its size and shape set in the Job), and the post-processor that will write the final G-code. Operations, the individual toolpaths, are added to the Job and run in the order listed.

Each operation uses a **Tool Controller**, which is where [Feeds and Speeds](/cnc/feeds_and_speeds/) lands. A Tool Controller pairs a tool, the bit and its diameter from FreeCAD's tool library, with how to run it: spindle speed, a horizontal feed for cutting sideways, a vertical feed for plunging, and rapid speeds. The same bit can have two Tool Controllers, a fast one for roughing and a gentler one for a finishing pass.

:::warning[Type the Units With Every Feed]
FreeCAD stores speeds internally in millimetres a **second**. Its documentation warns that with the default unit schema, a feed rate typed without a unit is taken as mm/s, so `2438` becomes 2,438 mm/s, sixty times the intended feed. Type `2438 mm/min`, and consider switching the unit schema (Edit → Preferences → General) to "Metric Small Parts & CNC", which FreeCAD recommends for CAM work in metric. The post-processor converts the result to the mm a minute GRBL expects.
:::

## Idea Two: The Bit's Centre Runs One Radius Away

With a Job and a tool set up, the first operation on almost any part is the cut that frees it: a **profile**, FreeCAD's CAM Profile operation. A profile follows an outline, and two of its settings fix the problem from the opening:

- **Use Compensation** offsets the path by the tool's radius.
- **Cut Side** says which way: **Outside** to cut a part free (the bit runs around the outside of the outline), **Inside** to cut a hole or opening (it runs inside).

For the 50 mm square with a 1/4-inch bit, an outside profile runs the bit's centre around a 56.35 mm square, 3.175 mm out from each side, so the bit's edge just touches the line and the part comes out at 50 mm.

<figure>
  <img src="/images/cnc/cam_basics/offset.svg" alt="Left: a 50 mm square part with an outside profile. The dashed path is where a 1/4-inch bit's centre travels, one radius outside the part, a 56.35 mm square with rounded corners. Right: a square pocket. The bit's centre stays one radius inside the walls, so each inside corner is left rounded to the bit's radius, 3.175 mm, short of the drawn square corner." width="860" loading="lazy">
  <figcaption>Outside corners stay sharp; inside corners can never be sharper than the bit.</figcaption>
</figure>

The figure also shows the one shape a round bit can't make: a sharp **inside** corner. Its centre can only get within one radius of each wall, so every inside corner comes out rounded to the bit's radius, 3.175 mm for a 1/4-inch bit. That's usually fine, until a square-cornered part has to fit into the pocket. FreeCAD's **Dogbone** dressup handles that case: it adds a small overcut into each inside corner so a square part can seat.

## Idea Three: Depth Comes in Passes

The offset fixes where the bit goes in X and Y. Z comes next, because a bit can't cut the full depth of most parts in one go: [Feeds and Speeds](/cnc/feeds_and_speeds/) showed that bit makers' charts assume a cut no deeper than the bit's diameter. Every FreeCAD operation has the same set of heights and depths:

- **Clearance Height** and **Safe Height** — how high the bit lifts to travel between cuts, clear of clamps and of the stock. Rapid (`G0`) moves are only allowed above Safe Height.
- **Start Depth** and **Final Depth** — the top and bottom of the cut. With Z zero on top of the stock, Start Depth is 0 and Final Depth is negative.
- **Step Down** — how deep each pass goes. A 12 mm deep profile with a 3 mm Step Down cuts four passes.
- **Finish Depth** — an optional thin last pass, for a cleaner floor.

A cut that clears a whole area, such as a recess for an [inlay](/cnc/pockets_and_inlays/), needs one more setting. FreeCAD's **Pocket Shape** operation clears a pocket in rows, and its **Step Over** is how far apart they are, as a percent of the bit's diameter. A smaller step over leaves a cleaner floor at the cost of more passes. The **Adaptive** operation takes a different approach: it varies the path so the amount of bit in the material never exceeds a set maximum, which keeps the load on the bit even where an ordinary pocket would bury it in a corner.

## Idea Four: Which Way Around the Part

Depth settled, the next decision is direction. With the spindle turning clockwise seen from above (the `M3` from [Reading G-code](/cnc/reading_gcode_basics/)), a bit cutting along a wall can travel either way, and the two ways cut differently:

- **Climb milling** — each flute enters the material at full chip thickness and thins out as it leaves. The edge doesn't rub, so it leaves a cleaner surface and dulls more slowly. The catch is that climb milling puts larger loads on the machine.
- **Conventional milling** — each flute enters at zero thickness and slides along the surface before it bites. The rubbing leaves a poorer finish and wears the edge, but the load on the machine is gentler.

<figure>
  <img src="/images/cnc/cam_basics/climb.svg" alt="Two top views of a bit cutting along the edge of the stock, spindle clockwise. Climb: the bit travels with the stock on its right, and each flute enters the material at full chip thickness, thinning to zero; around an outside profile that is clockwise. Conventional: the bit travels the other way, with the stock on its left, and each flute starts at zero thickness, rubbing before it bites; around an outside profile that is counterclockwise." width="860" loading="lazy">
  <figcaption>The amber band is one flute's chip. Climb meets the thick end first; conventional starts thin and rubs.</figcaption>
</figure>

FreeCAD's Profile sets this with **Direction**, clockwise or counterclockwise around the part, and its Pocket with **Cut Mode**. With a clockwise spindle, climb is clockwise around an outside profile and counterclockwise around an inside one. Wikipedia's milling article notes that climb milling's extra load is why it's used mainly on machines built to take up play in their drives. A hobby router's drive has some, so cut a test both ways in scrap and keep the direction that leaves the better wall without chatter.

## Idea Five: Keep the Part Where It Is

The last two decisions are about the start and end of each cut, which is where parts get damaged. Both are **dressups** in FreeCAD, modifications added to an existing operation:

- **Tags** (the Tag dressup) leave small bridges of uncut material along a profile. FreeCAD's documentation explains why: without them, a part that isn't fixed down "is liable to fly off the machine uncontrollably as the final cut is made." The tags are broken off by hand afterward and filed or sanded flat. FreeCAD spaces them evenly, starting from the longest edge, and they can be moved to where they're easiest to clean up.
- **Ramp entry** (the RampEntry dressup) brings the bit down into the material along a slope, a zigzag or a helix instead of plunging straight down. A straight plunge makes the bit's tip do all the cutting, like a drill; a ramp shares the work along the flutes. Whichever way it enters, the plunge feed is set lower than the cutting feed: the chart in ToolsToday's guide lists ramp and plunge feeds at half.

## From Toolpaths to a File

When every operation is in place, two checks come before any G-code. FreeCAD's CAM Simulator plays the job back, cutting the stock on screen. And FreeCAD's documentation is explicit that operations know nothing about clamps: check that no path passes through one, or model the clamps so the simulator shows the collision.

Then **Post Process** writes the file. The post-processor translates FreeCAD's internal toolpaths into one controller's dialect; for GRBL, choose the `grbl` post-processor in the Job's output settings. Open the result and read its skeleton the way [Reading G-code](/cnc/reading_gcode_basics/) describes: units and work offset at the top, `M3` with the spindle speed you set, the cuts, `M5` at the end.

## Where You Might Have Seen This

A 3D printer's [slicer](/printing/slicing/) is CAM for a printer: it takes a model, decides where the nozzle's centre travels layer by layer, and writes G-code. A CNC router's CAM program runs the same job in reverse. The slicer plans the material it adds; CAM plans what it takes away.

## Safety: Check the Path Before It Cuts

Two of the decisions above fail violently, not just cosmetically.

:::danger[A Freed Part Can Be Thrown]
A part cut completely free on its last pass can catch the spinning bit and be thrown across the shop, or wedge against it and snap it. Use tags, or another way of holding the part such as screws through waste areas, on every through-cut, and watch the final pass from outside the bit's line of fire.
:::

A rapid move at the wrong height is the other: a Safe Height below the top of a clamp sends the bit through it at full speed. Check heights against the tallest thing on the bed, and simulate before every new job.

## Practice

::::question[1. A Round Part]{collapsed}
You cut a 40 mm diameter disc with an outside profile and a 1/4-inch (6.35 mm) bit, compensation on. What diameter circle does the bit's centre trace?

:::tip[Solution]{collapsed}
The centre runs one radius, 3.175 mm, outside the outline all the way round, so the circle's diameter grows by two radii, one bit diameter: 40 + 6.35 = **46.35 mm**.
:::
::::

::::question[2. The Shrunken Part]{collapsed}
A part designed as a 50 mm square comes off the machine at 43.65 mm. The bit was 1/4 inch. What happened in CAM?

:::tip[Solution]{collapsed}
The bit's centre ran along the drawn line, so it cut half its width, 3.175 mm, into each side: 50 − 2 × 3.175 = 43.65 mm. Compensation was off, or the cut side was set to Inside on a part that needed Outside. Turn on **Use Compensation** with **Cut Side: Outside** and the centre moves out to a 56.35 mm square.
:::
::::

::::question[3. Counting Passes]{collapsed}
A profile cuts through 18 mm stock to a Final Depth of −18.5 mm (0.5 mm into the spoilboard) with a Step Down of 4 mm. How many passes, and how deep is the last one?

:::tip[Solution]{collapsed}
18.5 ÷ 4 = 4.6, so **five passes**: four of 4 mm reach −16 mm, and the fifth takes the last **2.5 mm** to −18.5 mm. CAM fills in the short last pass itself.
:::
::::

::::question[4. Climbing Inside a Hole]{collapsed}
You're cutting a round hole with an inside profile and want climb milling, spindle clockwise. Which Direction do you choose, and why is it the opposite of an outside profile?

:::tip[Solution]{collapsed}
**Counterclockwise.** Climb milling needs the stock on the bit's right as it travels. Around an outside profile the stock is inside the path, which puts it on the right when travelling clockwise. In a hole, the stock surrounds the path, which puts it on the right when travelling counterclockwise.
:::
::::

## Quick Recap

:::recap
- **Job and Tool Controller**
  The Job holds model, stock and post-processor; the Tool Controller holds the bit, spindle speed and feeds, with units typed in.
- **Compensation**
  The bit's centre runs one radius outside a part's outline or inside a hole's. Inside corners come out rounded to the bit's radius.
- **Depth**
  Cuts go down in Step Down passes from Start Depth to Final Depth; rapids stay above Safe Height. Pockets clear in rows set by Step Over.
- **Direction**
  Climb meets the thick end of the chip first: cleaner, harder on the machine. With a clockwise spindle, clockwise around outside profiles, counterclockwise inside.
- **Holding and entering**
  Tags keep a freed part from being thrown; ramps spread the entry along the flutes instead of loading the tip.
:::

::flashcards

## What's Next

A profile or pocket cuts at a fixed depth. **[V-Carving](/cnc/v_carving/)** turns that around, running a V-bit down the middle of each shape and varying its depth so the groove's width follows the drawing.

## Further Reading

**Official Documentation**

- [FreeCAD CAM Workbench](https://wiki.freecad.org/CAM_Workbench) — the Job, operations, dressups, heights and depths, and the units note
- [FreeCAD CAM Profile](https://wiki.freecad.org/CAM_Profile) — Cut Side, Use Compensation and Direction
- [FreeCAD CAM DressupTag](https://wiki.freecad.org/CAM_DressupTag) — holding tags and their settings
- [FreeCAD CAM Post](https://wiki.freecad.org/CAM_Post) — what a post-processor does, and choosing one

**Deep Dives**

- [Milling (Wikipedia): Conventional versus climb milling](https://en.wikipedia.org/wiki/Milling_(machining)#Conventional_milling_versus_climb_milling) — how the chip forms in each direction, and why climb loads the machine more

**Related Articles**

- [Feeds and Speeds](/cnc/feeds_and_speeds/) — the spindle speed and feed rates that go into a Tool Controller
- [Router Bits](/cnc/router_bits/) — the bit whose radius every offset is built from
- [V-Carving](/cnc/v_carving/) — an operation whose depth changes along the path
- [Workholding and Surfacing](/cnc/workholding_and_surfacing/) — the clamps the model doesn't know about, and the spoilboard under the stock
- [A First Project](/cnc/first_project/) — a Profile, a Vcarve and their dressups worked through on one job
- [Slicing](/printing/slicing/) — the same planning job for a 3D printer, in 3D Printing
