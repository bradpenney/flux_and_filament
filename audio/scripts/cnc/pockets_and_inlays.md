---
title: "Pockets and Inlays: Clearing an Area, and Fitting One Wood Into Another"
source: src/content/cnc/pockets_and_inlays.md
---

Flux and Filament. C N C, CAD and CAM Workflow. Article three: Pockets and Inlays. Clearing an Area, and Fitting One Wood Into Another.

[pause 1]

A pocket is a recess with a floor: the bit clears everything inside a boundary, down to a depth. An inlay fills a pocket with a piece of a different wood, glued in and cut flush, so a dark walnut letter sits in a pale maple board. The pocket is the easy half. The hard half is the fit: the inlay has to fill the pocket to its edges, with no gap showing at the surface. The pocket settings here are FreeCAD's, from its CAM source code; the inlay settings use the terms of Vectric's V Carve Inlay toolpath.

Three ideas cover it.

First, clearing a pocket: a pattern of passes, a step over between them, and a finishing pass along the wall.

Second, a round bit can't make a sharp inlay. Every inside corner is rounded to the bit's radius, so a flat-bottomed plug and pocket clash at their corners, unless the drawing is rounded to match.

And third, the V-carve inlay. Cut both halves with the same V-bit, and the sloping walls meet and wedge tight, sharp corners and all.

## Idea one: clearing a pocket.

FreeCAD's Pocket Shape operation clears the area inside the shapes you select, down to the Final Depth, in Step Down passes. On each pass, the bit's centre follows a clearing pattern.

Offset: rings that follow the boundary inward, each one step over inside the last. It's Pocket Shape's default, and a Start At setting chooses whether the rings start at the centre or the edge.

ZigZag: straight rows, back and forth, at an angle you set. Because the bit reverses on every row, the rows alternate between climb and conventional cutting.

Line and Grid: parallel rows, or two sets of rows crossed.

And No clearing: no pattern at all, for when only a finishing pass is wanted.

Step Over is the distance between neighbouring rows or rings, as a percent of the bit's diameter; Pocket Shape's default is fifty percent. Cut Mode chooses climb or conventional, as for a profile. What the patterns leave rough is the wall, where the rows end. Finishing Passes adds a pass around the wall that, in FreeCAD's description, "clears the stock left over from tool deflection", and Finishing Offset sets how much the clearing passes leave for it.

Two more settings matter for a pocket. A big bit clears an area fastest, but it can't reach into a corner tighter than its own radius. Use Rest Machining "skips machining regions that have already been cleared by previous operations", so a second Pocket Shape with a smaller bit cuts only the corners the first couldn't reach. And a pocket starts in solid wood, so it needs a ramp entry: a straight plunge puts the bit's whole load on its tip.

## Idea two: a round bit can't make a sharp inlay.

A round bit rounds every inside corner to its own radius: three point one seven five millimetres for a quarter-inch bit. Outside corners are another matter. A profile cut around the outside of a shape leaves its outside corners sharp, because the bit only has to pass around them.

That's the trouble with a flat-bottomed inlay, a straight-walled plug in a straight-walled pocket. The pocket's corners are inside corners, so they come out rounded. The plug's matching corners are outside corners, so they come out sharp, and the plug won't drop in: it meets the wood at every corner.

The same happens the other way round. A notch cut into the plug is an inside corner, and comes out rounded, while the point of wood it should fit around, in the pocket, comes out sharp. There are two ways out.

Round the drawing. Give every corner in the design, inside and outside, a radius at least as big as the bit's, and both halves come out the same shape. Then size the fit: a plug cut to exactly the pocket's size is too tight to press in, and FreeCAD's Extra Offset shifts an operation's path by a set amount, to leave room. Expect a test piece or two to find the right amount.

Or use a V-bit instead. Its point can reach into a corner, as V-Carving explains, and its sloped walls change how the fit works.

## Idea three: the V-carve inlay.

A V-carve inlay cuts the pocket as a V-carve into the base board, and cuts the plug as its mirror image, standing up from the face of a second board. Vectric's V Carve Inlay toolpath, in its V Carve Pro and Aspire programs, generates both halves from one design, and its help page names the settings that any CAM program has to get right for one.

Picture it in three steps, with a sixty degree V-bit. First, the pocket in the base board: a groove, with walls sloping at the bit's angle, down to a flat floor at the pocket depth. Second, the plug: a ridge with the same wall angle, standing up from the inlay board, its shape the mirror image of the pocket. Third, the inlay board flipped over, and the ridge pressed into the pocket. The sloping walls meet, leaving a glue gap between the ridge's top and the pocket floor, and a surface clearance between the two boards. The plug is the pocket turned inside out, and it stops when the walls meet, short of the floor.

The same V-bit for both. Vectric says it plainly: "Both Pocket and Plug must use the same V Bit to fit together correctly." The walls have to slope at the same angle, to meet along their length.

Pocket Depth: the deepest the pocket goes. Narrow strokes come to a point before they reach it, exactly as in a V-carve; wider areas stop at this depth, with a flat floor. Vectric's clearance tools clear those floors with an end mill, leaving an allowance at the walls for the V-bit to finish.

Glue Gap: the space left between the top of the plug and the bottom of the pocket, when the two are pressed together. It must be more than zero, and less than the pocket depth; Vectric gives two hundredths to two tenths of a millimetre as common values.

And Surface Clearance: the gap between the two boards once the plug is in. A bigger gap leaves less of the inlay board to cut away later; a smaller one keeps the plug's board thicker and sturdier.

The glue gap is what makes the joint tight. The plug stops when its sloping walls meet the pocket's, not when it hits the floor, so pressing it in closes the walls hard against each other. And a small error in size changes how deep the plug sits, rather than leaving a gap at the surface.

With a sixty degree bit, each wall moves zero point five seven seven millimetres sideways for every millimetre of depth. A pocket five millimetres deep is therefore about five point eight millimetres wider at the surface than at its floor. A stroke narrower than five point eight millimetres comes to a point before five millimetres, and is V-carved all the way, with no flat floor to clear.

Once the glue is set, the inlay board stands proud of the base, by the surface clearance plus its own thickness. Cut it off a little above the base, then plane or sand the two flush, and the inlay is left level with the surface.

## Where you might have seen this.

Inlay is far older than routers. It means inserting pieces of contrasting material into depressions in a base, normally flush with it: in decorative furniture, and on musical instruments, as decoration and as markings. Marquetry is its close relative: patterns made from pieces of veneer laid onto a surface, rather than set into it. A router with a V-bit does in an afternoon what those crafts cut by hand, with a knife and chisel.

## Safety: the plug comes off a saw.

An inlay adds one step the rest of the C N C section doesn't have: cutting the inlay board off the base once the glue sets, usually on a bandsaw or table saw. That's a step at a different machine with its own rules, and the glued-up board is often small, so use a push stick or a sled to keep hands clear of the blade. At the router, a pocket clears far more wood than a V-carve or a profile, so it makes more of the dust that Dust, Noise and Finishing covers.

## Practice.

Four questions on corners, slopes, and gaps. Try each one before the answer.

Question one. A forty millimetre square pocket and a forty millimetre square plug are both cut with a quarter-inch end mill: the pocket with Pocket Shape, the plug with an outside profile. The plug won't go in. Why, and what changes to the drawing would fix it?

[pause 5]

The pocket's corners are inside corners, rounded to the bit's radius, three point one seven five millimetres. The plug's are outside corners, which an outside profile leaves sharp. Round all four corners in the drawing to at least that radius, so both pieces come out the same, then leave a little room with Extra Offset, so it presses in.

Question two. A V-carve inlay uses a sixty degree bit and a five millimetre pocket depth. Which parts of a design get a flat floor: a four millimetre wide stroke, or an eight millimetre wide one?

[pause 6]

The groove is five point eight millimetres wider at the surface than at five millimetres down. A four millimetre stroke comes to a point at about three and a half millimetres, before the pocket depth, so it's V-carved all the way. The eight millimetre stroke reaches five millimetres while still two point two millimetres wide, so it has a flat floor, cleared by the end mill.

Question three. Someone sets the glue gap to zero, so the plug's top is meant to land exactly on the pocket's floor. Why does Vectric require it to be more than zero?

[pause 4]

With no gap, the plug can bottom out on the floor before its walls meet the pocket's, and then pressing harder can't close the walls. Any small error leaves a gap at the surface. With a gap, the walls always meet first, so pressing it in closes them tight.

Question four. A large pocket with tight inside corners is cleared with a quarter-inch bit. How would you finish the corners, without cutting the whole pocket again with a smaller bit?

[pause 4]

Add a second Pocket Shape with a smaller bit, and turn on Use Rest Machining, which skips regions already cleared by previous operations. The small bit then cuts only the corners the big bit couldn't reach.

## Quick recap.

A pocket: a boundary, cleared to a depth, with Pocket Shape, in Step Down passes, with a ramp in.

Clearing patterns: Offset, the default; ZigZag; Line; and Grid. ZigZag rows alternate climb and conventional.

Step Over and finishing: Step Over is a percent of the bit's diameter, fifty percent by default, and a finishing pass cleans the wall.

Rest machining: a second, smaller bit cuts only what the first couldn't reach.

Corners: inside corners round to the bit's radius; outside corners stay sharp. A flat inlay needs every corner rounded in the drawing.

The V-carve inlay: the same V-bit for both halves. The plug is the pocket mirrored, and the sloped walls meet and wedge tight.

And the two gaps: the glue gap at the floor, two hundredths to two tenths of a millimetre, and the surface clearance between the boards. Cut off, and plane flush.

[pause 1]

That completes the CAD and CAM workflow. An inlay depends on both boards sitting flat and still, at the same Z zero. Next comes Machine Control, starting with Workholding and Surfacing: Keeping the Stock Where the File Thinks It Is.

That's the end of Pockets and Inlays.
