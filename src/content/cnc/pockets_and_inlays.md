---
date: "2026-12-24 02:00"
title: "Pockets and Inlays: Clearing an Area, and Fitting One Wood Into Another"
description: "Clearing a pocket with FreeCAD's Pocket Shape, why a flat inlay can't fit at its corners, and how a V-carve inlay's sloped walls make a tight one."
heading: "Pockets and Inlays"
level: Intermediate
section: cnc
deck:
  file: /downloads/cnc/pockets_and_inlays.apkg
  cards: 12
  blurb: "Clearing a pocket, why a flat inlay's corners clash, and the V-carve inlay's walls and gaps."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *CNC*, in *CAD/CAM Workflow*, beside the cards from any other article you've added."
---

:::about
Follows [V-Carving](/cnc/v_carving/) in the CAD/CAM Workflow topic, and builds on [CAM Basics](/cnc/cam_basics/): the bit's centre running one radius from the line, depth in passes, Step Over, and ramp entry. The pocket settings are FreeCAD's, from its CAM source code; the inlay settings use the terms of Vectric's VCarve Inlay toolpath.
:::

A **pocket** is a recess with a floor: the bit clears everything inside a boundary down to a depth. An **inlay** fills a pocket with a piece of a different wood, glued in and cut flush, so a dark walnut letter sits in a pale maple board. The pocket is the easy half. The hard half is the fit: the inlay has to fill the pocket to its edges, with no gap showing at the surface.

Three ideas cover it:

1. **Clearing a pocket.** A pattern of passes, a step over between them, and a finishing pass along the wall.
2. **A round bit can't make a sharp inlay.** Every inside corner is rounded to the bit's radius, so a flat-bottomed plug and pocket clash at their corners unless the drawing is rounded to match.
3. **The V-carve inlay.** Cut both halves with the same V-bit, and the sloping walls meet and wedge tight, sharp corners and all.

## Idea One: Clearing a Pocket

FreeCAD's **Pocket Shape** operation clears the area inside the shapes you select, down to the Final Depth, in the Step Down passes that [CAM Basics](/cnc/cam_basics/#idea-three-depth-comes-in-passes) describes. On each pass the bit's centre follows a **Clearing Pattern**:

<figure>
  <img src="/images/cnc/pockets_and_inlays/patterns.svg" alt="Two plan views of the same rounded-rectangle pocket. On the left, ZigZag: the bit's centre runs straight rows back and forth across the pocket, each row one step over from the last, then a dashed finishing pass runs once around the wall. On the right, Offset: the bit's centre runs rings that follow the wall shape inward, each one step over inside the last." width="900" loading="lazy">
  <figcaption>Two of FreeCAD's clearing patterns. Schematic: the rows and rings are drawn wider apart than a real path.</figcaption>
</figure>

- **Offset** — rings that follow the boundary inward, each one step over inside the last. It's Pocket Shape's default. **Start At** chooses whether the rings start at the centre or the edge.
- **ZigZag** — straight rows, back and forth, at an **Angle** you set. Because the bit reverses on every row, the rows alternate between climb and conventional cutting.
- **Line** and **Grid** — parallel rows, or two sets of rows crossed.
- **No clearing** — no pattern at all, for when only a finishing pass is wanted.

**Step Over** is the distance between neighbouring rows or rings, as a percent of the bit's diameter; Pocket Shape's default is 50%. **Cut Mode** chooses climb or conventional, as for a profile. What the patterns leave rough is the wall, where the rows end. **Finishing Passes** adds a pass around the wall that, in FreeCAD's description, "clears the stock left over from tool deflection", and **Finishing Offset** sets how much the clearing passes leave for it.

Two more settings matter for a pocket. A big bit clears an area fastest, but it can't reach into a corner tighter than its own radius. **Use Rest Machining** "skips machining regions that have already been cleared by previous operations", so a second Pocket Shape with a smaller bit cuts only the corners the first couldn't reach. And a pocket starts in solid wood, so it needs the ramp entry from [CAM Basics](/cnc/cam_basics/#idea-five-keep-the-part-where-it-is): a straight plunge puts the bit's whole load on its tip.

## Idea Two: A Round Bit Can't Make a Sharp Inlay

A round bit rounds every **inside** corner to its own radius, as [CAM Basics](/cnc/cam_basics/#idea-two-the-bits-centre-runs-one-radius-away) shows: 3.175 mm for a 1/4-inch bit. Outside corners are another matter. A profile cut around the outside of a shape leaves its outside corners sharp, because the bit only has to pass around them.

That's the trouble with a flat-bottomed inlay, a straight-walled plug in a straight-walled pocket. The pocket's corners are inside corners, so they come out rounded. The plug's matching corners are outside corners, so they come out sharp, and the plug won't drop in:

<figure>
  <img src="/images/cnc/pockets_and_inlays/corners.svg" alt="Plan views. On the left, a square pocket cut with an end mill: its four inside corners are rounded to the bit's radius, shown by a dashed circle in one corner. On the right, a square plug cut around its outside, with sharp corners. A dashed red outline of the plug laid over the pocket overlaps the wood at all four rounded corners, so the plug can't drop in." width="900" loading="lazy">
  <figcaption>The pocket's corners are rounded; the plug's are sharp. They meet the wood at every corner.</figcaption>
</figure>

The same happens the other way round. A notch cut into the plug is an inside corner and comes out rounded, while the point of wood it should fit around, in the pocket, comes out sharp. There are two ways out:

- **Round the drawing.** Give every corner in the design, inside and outside, a radius at least as big as the bit's, and both halves come out the same shape. Then size the fit: a plug cut to exactly the pocket's size is too tight to press in, and FreeCAD's **Extra Offset** shifts an operation's path by a set amount to leave room. Expect a test piece or two to find the right amount.
- **Use a V-bit instead.** Its point can reach into a corner, as [V-Carving](/cnc/v_carving/#idea-one-down-the-middle-deeper-where-its-wider) explains, and its sloped walls change how the fit works.

## Idea Three: The V-Carve Inlay

A V-carve inlay cuts the pocket as a V-carve into the base board, and cuts the plug as its mirror image, standing up from the face of a second board. Vectric's VCarve Inlay toolpath, in its VCarve Pro and Aspire programs, generates both halves from one design, and its help page names the settings that any CAM program has to get right for one.

<figure>
  <img src="/images/cnc/pockets_and_inlays/vinlay.svg" alt="Three cross-sections of a V-carve inlay cut with a 60 degree V-bit. 1: the pocket in the base board, a groove with walls sloping at the bit's angle down to a flat floor at the Pocket Depth. 2: the plug, a ridge with the same wall angle standing up from the inlay board, its shape the mirror image of the pocket. 3: the inlay board flipped and the ridge pressed into the pocket: the sloping walls meet, leaving a Glue Gap between the ridge's top and the pocket floor and a Surface Clearance between the two boards. A dashed line slightly above the base board's surface marks where the inlay board is cut off before planing or sanding flush." width="900" loading="lazy">
  <figcaption>The plug is the pocket turned inside out. It stops when the walls meet, short of the floor.</figcaption>
</figure>

- **The same V-bit for both.** Vectric says it plainly: "Both Pocket and Plug must use the same VBit to fit together correctly." The walls have to slope at the same angle to meet along their length.
- **Pocket Depth** — the deepest the pocket goes. Narrow strokes come to a point before they reach it, exactly as in a V-carve; wider areas stop at this depth with a flat floor. Vectric's **clearance tools** clear those floors with an end mill, leaving an allowance at the walls for the V-bit to finish.
- **Glue Gap** — the space left between the top of the plug and the bottom of the pocket when the two are pressed together. It must be more than zero and less than the Pocket Depth; Vectric gives 0.02 to 0.2 mm (0.001 to 0.01 inch) as common values.
- **Surface Clearance** — the gap between the two boards once the plug is in. A bigger gap leaves less of the inlay board to cut away later; a smaller one keeps the plug's board thicker and sturdier.

The glue gap is what makes the joint tight. The plug stops when its sloping walls meet the pocket's, not when it hits the floor, so pressing it in closes the walls hard against each other. And a small error in size changes how deep the plug sits rather than leaving a gap at the surface.

With a 60° bit, each wall moves 0.577 mm sideways for every millimetre of depth (tan 30°, from [Router Bits](/cnc/router_bits/)). A pocket 5 mm deep is therefore 2 × 5 × 0.577 ≈ 5.8 mm wider at the surface than at its floor. A stroke narrower than 5.8 mm comes to a point before 5 mm and is V-carved all the way, with no flat floor to clear.

Once the glue is set, the inlay board stands proud of the base by the surface clearance plus its own thickness. Cut it off a little above the base, then plane or sand the two flush, and the inlay is left level with the surface.

## Where You Might Have Seen This

Inlay is far older than routers. Wikipedia describes it as inserting pieces of contrasting material into depressions in a base, normally flush with it: in decorative furniture, and on musical instruments, as decoration and as markings. **Marquetry** is its close relative, patterns made from pieces of veneer laid onto a surface rather than set into it. A router with a V-bit does in an afternoon what those crafts cut by hand with a knife and chisel.

## Safety: The Plug Comes Off a Saw

An inlay adds one step the rest of the CNC section doesn't have: cutting the inlay board off the base once the glue sets, usually on a bandsaw or table saw. That's a step at a different machine with its own rules, and the glued-up board is often small, so use a push stick or a sled to keep hands clear of the blade. At the router, a pocket clears far more wood than a V-carve or a profile, so it makes more of the dust that [Dust, Noise and Finishing](/cnc/dust_and_finishing/) covers.

## Practice

Four questions on corners, slopes and gaps.

::::question[1. The Square That Won't Go In]{collapsed}
A 40 mm square pocket and a 40 mm square plug are both cut with a 1/4-inch end mill: the pocket with Pocket Shape, the plug with an outside profile. The plug won't go in. Why, and what changes to the drawing would fix it?

:::tip[Solution]{collapsed}
The pocket's corners are **inside** corners, rounded to the bit's radius, **3.175 mm**. The plug's are **outside** corners, which an outside profile leaves sharp. Round all four corners in the drawing to at least 3.175 mm, so both pieces come out the same, then leave a little room with Extra Offset so it presses in.
:::
::::

::::question[2. A Point or a Floor?]{collapsed}
A V-carve inlay uses a 60° bit and a 5 mm Pocket Depth. Which parts of a design get a flat floor: a 4 mm wide stroke, or an 8 mm wide one?

:::tip[Solution]{collapsed}
The groove is **5.8 mm** wider at the surface than at 5 mm down (2 × 5 × tan 30°). A **4 mm** stroke comes to a point at 4 ÷ 1.155 ≈ 3.5 mm, before the Pocket Depth, so it's V-carved all the way. The **8 mm** stroke reaches 5 mm while still 8 − 5.8 = 2.2 mm wide, so it has a flat floor, cleared by the end mill.
:::
::::

::::question[3. No Glue Gap]{collapsed}
Someone sets the Glue Gap to zero, so the plug's top is meant to land exactly on the pocket's floor. Why does Vectric require it to be more than zero?

:::tip[Solution]{collapsed}
With no gap, the plug can **bottom out** on the floor before its walls meet the pocket's, and then pressing harder can't close the walls. Any small error leaves a gap at the surface. With a gap, the walls always meet first, so pressing it in closes them tight.
:::
::::

::::question[4. Clearing Fast, Then the Corners]{collapsed}
A large pocket with tight inside corners is cleared with a 1/4-inch bit. How would you finish the corners without cutting the whole pocket again with a smaller bit?

:::tip[Solution]{collapsed}
Add a second Pocket Shape with a smaller bit and turn on **Use Rest Machining**, which skips regions already cleared by previous operations. The small bit then cuts only the corners the big bit couldn't reach.
:::
::::

## Quick Recap

:::recap
- **A pocket**
  A boundary cleared to a depth. Pocket Shape, in Step Down passes, with a ramp in.
- **Clearing patterns**
  Offset (the default), ZigZag, Line, Grid. ZigZag rows alternate climb and conventional.
- **Step Over and finishing**
  Step Over is a percent of the bit's diameter, 50% by default. A finishing pass cleans the wall.
- **Rest machining**
  A second, smaller bit cuts only what the first couldn't reach.
- **Corners**
  Inside corners round to the bit's radius; outside corners stay sharp. A flat inlay needs every corner rounded in the drawing.
- **V-carve inlay**
  Same V-bit for both halves. The plug is the pocket mirrored; the sloped walls meet and wedge tight.
- **The two gaps**
  Glue Gap at the floor (0.02–0.2 mm); Surface Clearance between the boards. Cut off and plane flush.
:::

::flashcards

## What's Next

The files are written, and an inlay depends on both boards sitting flat and still, at the same Z zero, as much as any V-carve does. **[Workholding and Surfacing](/cnc/workholding_and_surfacing/)** holds the board where work zero was set, and cuts the spoilboard flat to the machine.

## Further Reading

**Official Documentation**

- [FreeCAD Pocket source (PocketBase.py)](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/CAM/Path/Op/PocketBase.py) — the clearing patterns, Step Over, Cut Mode, finishing passes and rest machining, with their descriptions
- [FreeCAD CAM Pocket Shape](https://wiki.freecad.org/CAM_Pocket_Shape) — the operation's wiki page
- [Vectric: VCarve Inlay Toolpath](https://docs.vectric.com/docs/V12.5/VCarvePro/ENU/Help/form/VCarve%20Inlay%20Toolpath/index.html) — the Pocket Depth, Glue Gap and Surface Clearance, and the one-V-bit rule

**Reference**

- [Wikipedia: Inlay](https://en.wikipedia.org/wiki/Inlay) — the craft, in furniture and on instruments
- [Wikipedia: Marquetry](https://en.wikipedia.org/wiki/Marquetry) — patterns in veneer

**Related Articles**

- [CAM Basics](/cnc/cam_basics/) — offsets, depth in passes, Step Over and ramp entry
- [V-Carving](/cnc/v_carving/) — depth as width, and how a V-bit reaches a sharp corner
- [Router Bits](/cnc/router_bits/) — end mills, V-bits and their angles
