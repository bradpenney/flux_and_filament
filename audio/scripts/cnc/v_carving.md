---
title: "V-Carving: Letters Cut to Their Width by Depth"
source: src/content/cnc/v_carving.md
---

Flux and Filament. C N C, CAD and CAM Workflow. Article two: V-Carving. Letters Cut to Their Width by Depth.

[pause 1]

Cut a sign's lettering with an ordinary engraving pass, and every line comes out the same width, like letters drawn with a felt pen. Cut the same letters as a V-carve, and the strokes swell and thin the way the font draws them, and the points of the serifs come to a sharp tip. Both cuts use the same V-bit, and on most of the sign, the bit follows a path down the middle of each stroke. What differs is the depth.

That's the idea this article follows: in a V-carve, depth is width. A V-bit's cut gets wider as it goes deeper, so a toolpath that changes its depth continuously can cut a shape of changing width in a single pass. The rest is how FreeCAD works out that depth, and the one limit no setting gets around.

## Idea one: down the middle, deeper where it's wider.

To see how a single path can fill a shape, start with the bit. A V-bit's groove width is two, times the depth, times the tangent of half the angle. Turn that around, and it says how deep to go for a given width: the depth is half the width, divided by the tangent of half the angle.

For a ninety degree bit, the tangent of forty-five is one, so the depth is half the width: a six millimetre stroke needs a cut three millimetres deep. A V-carve applies that at every point along a shape. The tool's path in X and Y runs down the shape's centre line, and at each point, the depth is set so the groove's edges just reach the shape's edges.

FreeCAD's documentation describes exactly that. Its Vcarve operation finds the centre line using a Voronoi diagram. The line it's after is what geometry calls the shape's medial axis: the points that have more than one closest point on the shape's edge, which are also the centres of the circles that touch the edge in two places. At each point along it, it finds the maximum inscribed circle, "the largest circle that can be drawn at that point and remain entirely inside the clearing area", and from that circle's radius, and the cutter's tip angle, it calculates the depth.

Take a tapered stroke, two millimetres wide at one end and ten at the other. A ninety degree bit goes deeper as the stroke widens: where it's three point one millimetres wide, the cut is one and a half millimetres deep; at six millimetres wide, three deep; and at nine point three wide, four point six deep. The inscribed circle's radius is half the local width, so it sets the depth directly.

The same rule explains the sharp points. Where two edges meet at a corner, the largest circle that fits shrinks toward nothing, so the depth does too, and the bit rises out of the wood exactly at the corner's tip. A flat bit always leaves an inside corner rounded to its radius. A V-bit's point has no radius, so V-carved corners can be as sharp as the drawing.

## Idea two: the bit's angle sets how deep it goes.

With the rule in hand, the choice of bit becomes a choice of depth. The narrower the angle, the deeper the same stroke has to go. The tangent of thirty degrees is about zero point five seven seven, so a sixty degree bit cuts a six millimetre stroke five point two oh millimetres deep, against three for a ninety degree bit.

That trade runs both ways. A narrower angle gives deeper, more shadowed letters, and more depth to spread small width changes over. It also means more wood to remove, and a thinner, more fragile tip. A wider angle stays shallow, which suits thin stock and large letters.

The depth also makes a V-carve the most sensitive cut to Z zero, and to the stock's flatness. Every tenth of a millimetre that the stock's surface sits higher or lower than Z zero changes a ninety degree groove's width by two tenths of a millimetre. So the same letter, carved across a board that isn't flat, comes out wider on one side than the other.

## Idea three: a bit can't cut wider than itself.

The depth rule has a ceiling. Once a V-bit is buried up to its full diameter, going deeper only drives the straight shank into the wood; the groove can't get any wider. FreeCAD's Vcarve code stops at that depth: the radius, over the tangent of half the angle. That's six point three five millimetres for a half-inch, ninety degree bit.

Picture three cross-sections, each with that half-inch V-bit. A ninety degree bit in a six millimetre stroke reaches both edges at three millimetres deep. A sixty degree bit in the same stroke goes five point two millimetres deep. And a ninety degree bit in an area eighteen millimetres wide reaches its full diameter at six point three five millimetres deep, and stops there: cutting only twelve point seven millimetres wide, and leaving two point six five millimetres uncut on each side.

Since the path runs only down the centre line, an area wider than the bit's diameter is never reached at its edges: the bit runs down the middle at full depth, and leaves a strip of uncut wood along each side. One setting stops it the same way. Final Depth caps the cut too: set it shallower than the deepest point, and the wide parts come out narrower than drawn. So before carving, compare the widest part of the design with the bit.

If the widest stroke is narrower than the bit's diameter, V-carve it as it is.

If not, choose a wider bit, or a design whose strokes are narrower. Large, bold block letters are a job for a flat bit's pocket, with a V-bit only for their edges.

## Idea four: from text to a Vcarve operation.

With the geometry settled, the FreeCAD steps are short. They use the Job and Tool Controller from CAM Basics.

One: make the shapes. Text from the Draft workbench's ShapeString works as it is. An imported S V G drawing has to become faces first, using Draft's Upgrade and Downgrade, until each shape is a face.

Two: add a V-bit Tool Controller. Vcarve needs a cutter with a cutting edge angle, and refuses to run without one. Set the bit's angle and diameter to the real bit's: the depth calculation uses both.

Three: add the Vcarve operation, choose the faces in its base geometry, apply, and look at the path. The operation takes one object at a time, so a drawing in several pieces needs one Vcarve each.

And four: simulate it, as for any toolpath, and look for the thin strips idea three warns about.

## Where you might have seen this.

Letter cutting, the craft of carving inscriptions into stone for buildings and monuments, has long made the same choices by hand. Its essential skill has been described as cutting the lettering style "in terms of design, angle and depth of the lettering". A V-carve makes the same three choices: the design is the drawing, the angle is the bit's, and the depth follows from both.

## Safety: a narrow tip breaks.

V-carving mostly asks for the usual care at the machine, plus one thing specific to the bit.

Treat the V-bit's point gently. A V-bit's tip is its thinnest, weakest part, and in a V-carve, it does all the work in the narrow strokes. Use the bit maker's feed and speed for the bit, keep the stock clamped flat, so a lifting board can't snag the tip, and wear eye protection: a broken carbide tip leaves the cutter at the spindle's speed.

## Practice.

Four questions on depth, width, and the bit. Try each one before the answer.

Question one. A letter's widest stroke is eight millimetres. How deep does a ninety degree V-bit cut there, and how deep does a sixty degree bit cut?

[pause 5]

Half the width, over the tangent of half the angle. For ninety degrees: four over one, four millimetres. For sixty degrees: four over zero point five seven seven, about six point nine three millimetres. The narrower bit goes almost three millimetres deeper, for the same stroke.

Question two. A design's widest region is fifteen millimetres across. You have a ninety degree V-bit, half an inch, twelve point seven millimetres, in diameter. What happens to that region, and how deep does the bit go there?

[pause 5]

The bit can only cut twelve point seven millimetres wide. It stops at its full-diameter depth, six point three five millimetres, and leaves fifteen minus twelve point seven, over two: one point one five millimetres uncut along each side. Use a wider bit, or narrow the design.

Question three. Z zero is set at one end of a board, but the board's surface is three tenths of a millimetre lower at the far end. What happens to a ninety degree V-carved stroke there?

[pause 4]

The bit goes three tenths of a millimetre less deep into the wood than planned, and for a ninety degree bit, the width is twice the depth, so the stroke comes out six tenths of a millimetre narrower at the far end. Flat stock, or a flattened spoilboard under it, keeps the widths even.

Question four. Why can a V-carve leave a sharp inside corner, when a flat end mill always rounds one?

[pause 4]

Toward a corner, the largest circle that fits between the two edges shrinks to nothing, so the V-carve's depth goes to zero, and the bit's cut narrows to its point. A flat end mill's centre can only get one radius from each wall, so its corner is always rounded to that radius.

## Quick recap.

Depth is width: the depth is half the width, over the tangent of half the angle. For a ninety degree bit, it's half the width.

Down the centre line: FreeCAD's Vcarve follows the shape's medial axis, found with a Voronoi diagram, and sets the depth from the maximum inscribed circle at each point.

Sharp corners: the circle shrinks to nothing at a corner, so the bit rises to its point, and corners come out as sharp as the drawing.

The angle: a sixty degree bit cuts deeper than a ninety for the same width. Z zero and flat stock matter more than for any other cut.

And the ceiling: a V-bit can't cut wider than its diameter. The depth stops at the radius over the tangent of half the angle, and wider areas leave uncut strips. Final Depth caps it too.

[pause 1]

A V-carve can also cut half of a joint. Next comes Pockets and Inlays: Clearing an Area, and Fitting One Wood Into Another.

That's the end of V-Carving.
