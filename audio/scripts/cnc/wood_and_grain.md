---
title: "Wood and Grain: How Species, Grain and Sheet Goods Change a Cut"
source: src/content/cnc/wood_and_grain.md
---

Flux and Filament. C N C, Materials and Cutting. Article three: Wood and Grain. How Species, Grain and Sheet Goods Change a Cut.

[pause 1]

Balsa, the wood of model aeroplanes, is a hardwood. Douglas fir, a softwood, takes more than nine times the force to dent. The two names describe the tree the wood came from, not how hard it is: a hardwood comes from a flowering tree, a softwood from a conifer.

That's a fair warning for this whole article. What a router bit meets in a board is decided by three things the board's name doesn't tell you: which way its fibres run past the bit, how dense and hard the species is, and whether it's solid wood at all, or a manufactured sheet. Each changes the edge a cut leaves, and the chip load to start from.

Three ideas cover it.

First, grain is a direction. The fibres run along a board, and a bit cutting around a part meets them at every angle.

Second, hardness belongs to the species. The Janka test puts a number on it, and the number doesn't follow the hardwood and softwood labels.

And third, sheet goods trade grain for uniformity. Plywood crosses its grain layer by layer; M D F has none in its face at all.

## Idea one: grain is a direction.

Wood is built from long fibres, and grain is the direction they run. In a sawn board, they run along its length, more or less, and that direction decides how the wood behaves under a cutting edge.

Woodworking sorts a cut by the way it meets those fibres. With the grain: easy going, and a clean result. Against the grain: heavy going, and a poor result, such as chipping or tear-out. Across the grain: the cut travels across the grain lines, but its plane still lies along them. And end grain: at right angles to the fibres, as when trimming the end of a plank.

Tear-out is the failure that list warns about. Instead of being sheared off cleanly, fibres are lifted and torn out of the surface, leaving a ragged pit below the line the bit was meant to leave.

A definition. Fibres rarely run exactly parallel to a board's face. Straight grain runs along the piece; cross grain deviates from it, and the amount it deviates is the slope of the grain. That slope is why the same edge can cut cleanly travelling one way, and tear travelling the other.

A hand plane only ever travels along a board, so a woodworker can choose the clean direction. A C N C router can't. A toolpath goes all the way around the part, so on any outline, it meets the grain from every side: around a rectangle, two sides run along the grain, and two cut end grain. Along one side, the slope of the grain makes one direction clean, and the other tear.

Some boards make the problem worse. Woods with straight grain are the easiest to work, and woods with interlocked grain, which spirals one way for some years of growth and then reverses, the most difficult. The Wood Database says the same of black walnut: tear-out can be a problem on pieces with irregular or figured grain.

The levers a C N C user has are the ones the earlier articles introduced.

The spiral. An upcut bit pulls fibres up at the top face, which is where a fuzzy edge comes from; a downcut or compression bit presses them down instead.

The direction of cut. Climb milling leaves a cleaner surface than conventional milling; CAM Basics shows how a toolpath picks one.

And the chip. Freud's feed and speed sheet warns that too large a chip leaves a rough surface or edge. A chip inside the maker's range is the starting point for every other fix.

## Idea two: hardness belongs to the species.

The hardwood and softwood labels come from botany. Hardwood is wood from flowering, angiosperm, trees, and softwood is wood from gymnosperm trees, such as conifers. Softwoods are not necessarily softer than hardwoods: the ranges of the two groups overlap.

A definition. The Janka hardness test measures the force needed to press a steel ball, eleven point two eight millimetres in diameter, halfway into a sample of wood. The diameter was chosen so the ball's widest circle has an area of one square centimetre. In the United States, the result is given in pounds-force. The standard sample is heartwood at twelve percent moisture content, free of knots.

The Wood Database lists a Janka figure for each species it covers. Eight of them, chosen to span the range, show how little the labels predict, in pounds-force: balsa, sixty-seven. Eastern white pine, three hundred and eighty. Basswood, four hundred and ten. Douglas fir, six hundred and twenty. Black cherry, nine hundred and fifty. Black walnut, one thousand and ten. Red oak, twelve hundred and twenty. And hard maple, fourteen hundred and fifty. Balsa and basswood are hardwoods, yet softer than both softwoods shown; Douglas fir, a softwood, out-dents them both.

Hardness isn't the whole story at the router, and The Wood Database's notes on working each species fill in the rest.

Eastern white pine is easy to work with hand and machine tools.

Basswood is soft, light, and easy to work, and perhaps one of the most suitable woods for hand carving.

Balsa barely dulls a cutter, but its extremely low density means fuzzy surfaces can be a problem when the cutter is dull.

Douglas fir typically machines well, but has a moderate blunting effect on cutters.

Black cherry is one of the best all-round woods to work: stable, straight-grained, and it machines well.

And hard maple has a tendency to burn when machined with high-speed cutters, such as a router.

That last note is the chip-load floor from Feeds and Speeds, showing up in a particular wood: a dense board punishes a bit that rubs instead of cutting.

## What changes in the chip.

Freud's chart lists starting chip loads by material, as well as by bit diameter. For a quarter-inch solid carbide bit, cutting as deep as its diameter, hardwood starts at eight to eleven thousandths of an inch per tooth, and softwood at ten to twelve. The harder group starts with the thinner chip, and the ranges overlap, as the Janka numbers do.

## Idea three: sheet goods trade grain for uniformity.

A manufactured sheet removes some of solid wood's surprises, by changing how the fibres are arranged. The two common on a hobby router are plywood and medium-density fibreboard, M D F, and they take opposite approaches. Seen cut across, solid wood shows growth rings, and one grain direction. Plywood shows thin layers, the grain of each at right angles to its neighbours, with the two face layers lighter: a higher-grade veneer. And M D F is a uniform speckle of fibre and resin, with no rings or knots.

## Plywood.

Plywood is thin sheets of wood, veneers, glued in a stack, with each layer's grain at right angles to the next. This is called cross-graining, and it has three benefits: the panel is less likely to split when nailed at its edges, it swells and shrinks less, and it's equally strong in every direction along its face. There's usually an odd number of plies, so the two outer layers run the same way, and the sheet stays balanced against warping.

Two details matter at the router.

The faces are the best layers. A typical panel has face veneers of a higher grade than the core. A pocket or a V-carve cuts through the face into the layers beneath, so what the bottom of a cut shows is core veneer. Baltic birch plywood, which has a void-free core of birch plies, is the usual answer when the inside will show.

And every edge is part end grain. A profile cut through plywood crosses plies whose grain runs along the cut, and plies whose grain runs into it, so the edge alternates long grain and end grain from top to bottom. The top veneer is the layer an upcut spiral lifts: the fuzzy edge from Router Bits.

## M D F.

Medium-density fibreboard is wood broken down to individual fibres, and pressed back into a sheet with glue. A typical recipe is eighty-two percent wood fibre, nine percent urea-formaldehyde resin glue, eight percent water, and one percent paraffin wax, at a density usually between six and eight hundred kilograms per cubic metre.

It has no knots or rings, which makes it more uniform than natural wood, both in cutting and in use, and its surface is hard, flat, and smooth, with no grain to show through a veneer laid over it. It has its own costs.

It's hard on cutters. M D F dulls blades faster than many woods, and tungsten carbide cutting tools are almost mandatory, because high-speed steel dulls too quickly.

It has a grain into the board. M D F has no grain in the plane of the sheet, but does have one into it. A screw in the face holds well; a screw driven into the edge will generally split it, in a way that looks like the layers coming apart.

And water ruins it. Low-grade M D F may swell and break when saturated with water.

## What changes in the chip, for sheets.

Freud's chart separates sheet goods from solid wood, and spreads them to either end of its range. For the same quarter-inch solid carbide bit: M D F and particle board, thirteen to seventeen thousandths of an inch per tooth. Softwood, ten to twelve. Hardwood, eight to eleven. And plywood the lowest, six to nine. M D F starts with the thickest chip of the four, plywood with the thinnest: same bit, same spindle.

The chart doesn't say why, so this article won't guess. The practical reading is narrower: a toolpath tuned for one material isn't tuned for another, even with the same bit in the router. Change the sheet, and the feed rate changes too.

## Wood moves across the grain.

Solid wood takes up and gives off moisture, and it changes size as it does. Along the grain, the change is so slight it's usually ignored: a tenth to three tenths of a percent, from green to dry, against two to ten percent across it. Across the grain, the change tangential to the growth rings is often about twice the change along a radius.

The Wood Database puts numbers on individual species. Hard maple shrinks four point eight percent radially, and nine point nine percent tangentially, from green to oven-dry; eastern white pine, two point one and six point one. Those are the full range, from fresh-cut to bone-dry. Wood bought dry moves through only part of it with the seasons, but always in the same direction: across the board, not along it.

That's the movement cross-graining tames. Each ply is glued to neighbours whose grain runs the other way, and along their grain, they barely move.

## Where you might have seen this.

A hatchet tapped into the end of a piece of kindling splits it along its length almost by itself, and the split follows the fibres, even where they wander off line. Swing the same hatchet across the piece, and it dents instead. That's grain direction at its plainest: wood parts readily between its fibres, and resists being cut across them, and a cutting edge that gets under the fibres lets a split run ahead of it, wherever the fibres go.

## Safety: M D F dust, and its glue.

Every wood in this article makes fine dust at the router, and Dust, Noise and Finishing covers why that dust is a hazard, and how to capture it. M D F adds one more concern, in the glue that holds it together.

M D F releases formaldehyde. Cutting M D F releases a large quantity of dust into the air, and its urea-formaldehyde glue slowly releases formaldehyde from the board's edges and surfaces. The International Agency for Research on Cancer classifies formaldehyde as carcinogenic to humans. Run dust collection for every M D F cut, wear a particulate respirator, and seal every face of a finished M D F piece when painting it, since wax and oil finishes are less effective at holding the formaldehyde in.

## Practice.

Four questions on grain, hardness, and sheet goods. Try each one before the answer.

Question one. A job cuts parts from both plywood and M D F, with one quarter-inch two-flute solid carbide bit, at sixteen thousand R P M. Using the low end of Freud's starting range for each, what feed rate does each material call for, in millimetres a minute?

[pause 7]

The feed rate is the R P M, times the flutes, times the chip load, with an inch being twenty-five point four millimetres. Plywood: six thousandths of an inch is zero point one five two four millimetres, so sixteen thousand times two times that is about four thousand eight hundred and seventy-seven millimetres a minute. M D F: thirteen thousandths is zero point three three oh two millimetres, so about ten thousand five hundred and sixty-six millimetres a minute. M D F's starting feed is more than twice plywood's, so one toolpath can't suit both. Both are fast for a hobby router; if your machine can't reach them, Feeds and Speeds gives the levers.

Question two. Someone wants a sign that resists dents, hears that hardwoods are harder, and buys basswood, because it's a hardwood. Good choice? What would you suggest from the chart?

[pause 5]

Not for dents. Basswood is a hardwood by botany, but at four hundred and ten pounds-force, it's barely harder than eastern white pine, at three eighty, and softer than Douglas fir, a softwood, at six twenty. Its strength is how easily it carves. For dent resistance, pick by the Janka number: red oak or hard maple is about three times as hard. With maple, keep the chip load up, since it tends to burn under a router.

Question three. A small box is cut from twelve millimetre sheet stock, and screwed together through the face of one panel into the edge of the next. Should it be plywood or M D F?

[pause 4]

Plywood. Cross-graining makes plywood less likely to split when nailed at its edges, while M D F, with its fibres layered through its thickness, tends to split when screwed into the edge. If it must be M D F, coarse-thread screws, or sheet-metal screws, hold better than fine-pitch ones.

Question four. A hard maple panel is two hundred millimetres wide and six hundred long, flat-sawn, with the grain running along its length. Using the green to oven-dry figures, which dimension can change more, and by how much at most?

[pause 6]

The width, across the grain: nine point nine percent of two hundred millimetres is nineteen point eight millimetres. The length, along the grain: at most three tenths of a percent of six hundred millimetres, one point eight millimetres. The narrower dimension can move about eleven times as far. Real boards bought dry move through only part of that range, but the proportions hold: allow for movement across the grain, not along it.

## Quick recap.

Grain: the direction the fibres run. With the grain cuts clean; against it chips and tears out; end grain is at right angles.

The slope of the grain: how far the fibres deviate from the face. It makes one direction along an edge clean, and the other tear.

Hardwood and softwood: flowering trees and conifers. The names don't predict hardness: balsa is a hardwood, and Douglas fir out-dents it nine times over.

Janka hardness: the force to press an eleven point two eight millimetre ball halfway in, in pounds-force. Pine three eighty, cherry nine fifty, red oak twelve twenty, and hard maple fourteen fifty.

Plywood: an odd number of veneers, each at right angles to the next. Stable and even, with better faces than core, and Freud's lowest starting chip load.

M D F: fibre and resin glue, with no knots or rings. It dulls high-speed steel, splits at screwed edges, and swells when soaked. Freud's highest starting chip load.

And wood movement: across the grain, two to ten percent from green to dry; along it, a tenth to three tenths of a percent.

[pause 1]

That completes Materials and Cutting. Next comes the CAD and CAM workflow, starting with CAM Basics: From a FreeCAD Model to Toolpaths.

That's the end of Wood and Grain.
