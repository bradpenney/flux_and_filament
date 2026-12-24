---
title: "Designing for Print: Edges, Holes, Fits and Walls That Print Well"
source: src/content/printing/design_for_print.md
---

Flux and Filament. Three D Printing, Printing Basics. Article six: Designing for Print. Edges, Holes, Fits and Walls That Print Well.

[pause 1]

A model downloaded from a library has usually been drawn by someone who knew how it would print. A part you draw yourself hasn't, and the problems show up in predictable places: a rounded edge that sags, a screw that won't go into its hole, two parts drawn to fit exactly that don't fit at all, and a wall too thin to print.

Each of these has a design rule that avoids it, and each rule comes from how a printer lays plastic. Four ideas cover most of it.

First, shape the part for the layers. Edges facing down get chamfers, not fillets, and spans stay short.

Second, holes print small. Draw them knowing that, and correct for it in the slicer.

Third, parts that fit need a gap. Nothing drawn to the exact same size slides together.

And fourth, size walls and pins in line widths. A wall is made of whole lines, and a thin pin is only walls.

A fifth section covers the same thinking for resin, where the rules are different.

## Idea one: shape the part for the layers.

The overhang rules become design rules once you're the one drawing the surfaces. A face that leans out more than about forty-five degrees from vertical needs support, and support leaves marks, so the cleanest designs avoid such faces where they can.

### Chamfers, not fillets, on edges facing down.

The most common case is the corner where an overhang meets a wall, such as the underside of a shelf. Rounding it with a fillet looks like the gentle choice, but Prusa's design guide points out the catch: oriented toward the plate, a fillet creates "a very steep overhang". Its surface starts almost horizontal where it meets the shelf, and prints onto air. A chamfer, a flat forty-five degree bevel, never leans past forty-five degrees, so every layer has half of itself on the one below. Fillets are fine on edges facing up or sideways. On edges facing down, the chamfer prints cleaner.

Edges touching the plate get a chamfer too, for a different reason. The first layer is pressed harder than the rest, which spreads it into a slight flare called elephant's foot. Hubs' design guide recommends a forty-five degree chamfer, or a radius, on edges touching the plate whenever a part's outside dimensions matter: the flare fills the chamfer, instead of sticking out past the edge.

### Short bridges, or split the part.

A span held at both ends prints without support, but it sags a little. Hubs puts the threshold for a clean bridge at under five millimetres. When a design can't avoid long spans or deep overhangs, both guides suggest splitting the part into pieces, each printed in its best orientation, and gluing them.

## Idea two: holes print small.

A hole drawn at six millimetres doesn't print at six millimetres. Hubs explains why: as the nozzle lays each line around the hole, it presses the line down onto the layer below, which spreads it sideways into the hole. The smaller the hole, the bigger the effect relative to its size. Bambu Lab's own example measured an M six test hole at five point six six millimetres, zero point two four smaller than the roughly five point nine millimetre M six screw meant to go in it.

There are two ways to deal with it.

Correct it in the slicer. Bambu Studio's X Y Hole Compensation, under Process, Quality, Precision, enlarges every hole, and only the holes. Bambu's guide notes that "the hole diameter will increase by twice the compensation value", since it moves each side of the hole outward. Their example, zero point two four millimetres undersized, takes half that: zero point one two. The calibration is per filament, and Bambu's guide walks through it with a test print and a screw.

Or drill it. Hubs' advice for a hole whose size is critical is to print it a little undersized, and drill it to size afterward.

Holes running sideways, horizontal through a wall, are a different problem: their tops are bridges or overhangs. Hubs suggests orienting the part so the important holes run vertically where you can.

## Idea three: parts that fit need a gap.

Two parts drawn to exactly the same size, a ten millimetre pin in a ten millimetre hole, won't go together. Prusa's guide is blunt: "You will probably not be able to slot together two parts with zero-tolerance dimensions." The hole prints small, the pin prints slightly large, and neither is perfectly round.

So the design includes clearance: a deliberate gap. How much depends on the part, the material, the orientation, and the printer, and Prusa says there's "no single universal value". For parts that have to move, like a hinge, Prusa gives at least zero point three millimetres as a good first measurement; a friction fit that shouldn't move needs less, found by the same test. The reliable method is a test: print a small pin and a few holes, with gaps around that value, and keep the one that fits the way you want. Prusa's guide also suggests a chamfer on the edges of parts that slot together, to lead them in. Two corrections, then, made in different places: the slicer fixes holes that print small, and the design adds the gap that moving parts need.

## Idea four: size walls and pins in line widths.

A printed wall isn't a solid of any thickness you like; it's built from whole lines. Bambu Studio's standard profile uses two wall loops, a zero point four two millimetre outer line and a zero point four five inner one: zero point eight seven millimetres in all. Prusa's guide states the limit plainly: "Walls thinner than one nozzle perimeter are not printable." A wall drawn between one and two lines wide prints poorly, so walls are best drawn as whole multiples of the line width, or comfortably thicker.

Thin pins have the same problem from the other side. Hubs notes that pins thinner than about five millimetres are printed as walls only, with no infill tying them to the rest of the part, which makes the joint weak. Its fix: add a small fillet at the base of the pin, which spreads the load, and for a pin that has to be strong, print a hole, and press in a metal pin instead.

### Circles that are polygons.

One more trap is in the export. A design program draws a smooth circle on screen, but the file it exports for printing is a mesh of flat faces, and Prusa's guide warns that a hole can print as a visible polygon. When exporting, set a fine enough resolution that a small hole has plenty of faces.

## Designing for resin.

Resin changes the rules, because the part hangs upside down from the platform, and every layer has to be peeled off the film. Kudo three D's printing guide for the Bean gives the design side of that.

Hollow large parts. Hollowing saves resin, and Kudo three D notes that it also reduces each layer's area, which lowers the peel force, shortens the print, and improves quality. It recommends a minimum wall thickness of one and a half millimetres.

Vent every hollow. A sealed hollow pulls a vacuum against the film as the platform lifts, and the guide calls the result of an unvented hollow potentially "catastrophic". It needs vent holes "close to the base", at least two millimetres across, hidden where they won't show.

And watch for cups. Any shape that forms a bowl facing the film can act like a suction cup. Kudo three D suggests reorienting, to shrink each layer's area, and turning symmetric shapes off-axis, since symmetric geometries usually have a higher separation force.

Resin parts are designed around the peel: less area per layer, and no sealed pocket to pull against. Hollowing also helps curing: a solid part takes much longer than a hollow one to cure all the way through.

## Where you might have seen this.

Injection-moulded products follow their own versions of these rules, for the same reason: they're designed around how they're made. A plastic case's screw bosses have lead-in chamfers, its lid has a clearance gap around the edge, and its walls are kept to an even thickness. A designer drawing for a printer is doing the same job, for a different process.

## Safety: test fits before loads.

A printed part that fits isn't necessarily strong enough for what it holds. Thin walls, small pins, and the weak direction between layers all fail before the plastic itself does. For anything that carries weight, or holds something above people, print a test part, load it beyond what it will see, and print the real one in the orientation that puts the load along the layers.

## Practice.

Four questions on designing parts that print and fit. Try each one before the answer.

Question one. Your test hole prints zero point three millimetres smaller in diameter than the screw it's for. What X Y Hole Compensation value should you start with?

[pause 4]

Zero point one five millimetres. Bambu Studio adds twice the compensation value to each hole's diameter, so half the shortfall closes it. Reprint the test, and adjust from there.

Question two. A hinge pin is drawn at five millimetres. What size should its hole be drawn, as a starting point?

[pause 4]

About five point three millimetres, or more: Prusa's starting point for parts that move is at least zero point three millimetres of clearance. Print a test with a few hole sizes around it, and keep the one that turns freely without wobbling.

Question three. Why might a wall drawn one point two millimetres thick print worse than one drawn at zero point eight seven, or one point seven?

[pause 5]

Walls are built from whole lines. With lines about zero point four two to zero point four five millimetres wide, zero point eight seven is exactly two wall loops; one point two leaves a gap too narrow for a third full line, which the slicer has to fill awkwardly, or leave thin. Drawing walls in whole line widths, or comfortably thicker, avoids it.

Question four. A hollowed resin figurine prints with no vent holes. What can go wrong?

[pause 4]

The sealed hollow pulls a vacuum against the film each time the platform lifts, which raises the peel force sharply; Kudo three D calls the result potentially catastrophic for the print. Add vent holes of at least two millimetres, close to the base.

## Quick recap.

Edges facing down: chamfer at forty-five degrees; a fillet starts almost horizontal, and sags. Chamfer edges on the plate to hide elephant's foot.

Bridges: under about five millimetres print cleanly; split the part, rather than print long spans.

Holes print small, because lines squeeze inward. Bambu's X Y Hole Compensation adds twice its value to each hole's diameter; or print undersized, and drill.

Clearance: nothing fits at zero gap. Prusa's start for moving parts is at least zero point three millimetres. Test, then adjust.

Walls and pins: whole line widths, two loops being zero point eight seven millimetres in Bambu's profile. Pins under about five millimetres are walls only: fillet the base, or press in metal.

And resin: hollow, with walls of at least one and a half millimetres; vent, with holes of at least two millimetres near the base; and avoid cups.

[pause 1]

That completes Printing Basics. Next comes Materials and Fixes, starting with Drying and Storing Filament: Wet Spools, Drying Settings, Dry Boxes.

That's the end of Designing for Print.
