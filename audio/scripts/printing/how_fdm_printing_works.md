---
title: "How FDM Printing Works: Lines, Layers, and the Bond Between"
source: src/content/printing/how_fdm_printing_works.md
---

Flux and Filament. Three D Printing, Printing Basics. Article one: How F D M Printing Works. Lines, Layers, and the Bond Between.

[pause 1]

Print the same test bar twice in P E T G, polyethylene terephthalate glycol-modified, a tough everyday filament: once lying flat on the build plate, and once standing on its end. Then pull each one until it breaks. Bambu Lab did exactly that for its P E T G H F filament: the flat bar held thirty-four megapascals, and the standing bar broke at twenty-three, about two-thirds as much. Same plastic, same printer, same settings, same shape. The only difference was which way up it was printed.

That gap makes sense once printing is seen as three things, stacked on each other.

First, the line. The printer melts plastic, and lays it down as one thin line, the way a piping bag lays icing.

Second, the layer. Lines side by side make a flat layer, a fraction of a millimetre thick; layers stacked make the part.

And third, the bond. Each layer sticks to the one below only where hot plastic meets plastic that has already cooled.

A flat bar pulled end to end stretches along its lines. A standing bar pulled end to end pulls its layers apart, so it breaks at the bonds. This article builds each of the three ideas, then uses them to explain the strength gap, why a steep overhang droops, and how to orient a part so the printer works with them, instead of against them. The examples use a Bambu Lab eh one mini, and Bambu's own filament datasheets.

The process has two names. Fused deposition modelling, F D M, was developed in nineteen eighty-eight by S. Scott Crump, a co-founder of Stratasys, which still owns the trademark on the acronym. The open-source RepRap project coined fused filament fabrication, F F F, so the same process would have a name anyone could use. Bambu's printers, and almost every desktop printer, work this way.

## Idea one: the line.

Everything a printer makes is built from one kind of mark: a line of melted plastic. The machine's only job is to make that line the right size, in the right place. One strand makes four stops: the spool holds it, the extruder pushes it, the hotend melts it, and the nozzle lays it down on the part.

The plastic starts as filament: a long, solid strand, one point seven five millimetres across, wound on a spool. Every Bambu filament is that size, as are most others. From the spool, it travels to the extruder, a pair of toothed gears that grip the filament and push it forward. On the eh one mini, the extruder rides on the toolhead right above the hotend, a direct-drive extruder, so the gears push the filament only a short way to the melt. They push it a precise amount, because the extruder meters the plastic as well as feeding it: the printer controls how much plastic comes out by controlling how far those gears turn.

The gears push the solid filament into the hotend: a metal block with a heater, and a temperature sensor, in it. For P L A, polylactic acid, the most common printing plastic, Bambu's datasheet gives a hundred and ninety to two hundred and thirty degrees Celsius. The eh one mini's hotend can reach three hundred degrees, which leaves room for hotter plastics. The melted plastic has only one way out, the nozzle: a small brass or steel tip, with a hole zero point four millimetres across. The eh one mini ships with a zero point four millimetre stainless steel nozzle, and zero point two, zero point six, and zero point eight millimetre nozzles are sold for finer or faster work.

What comes out of the nozzle isn't a zero point four millimetre thread. The nozzle sits a fraction of a millimetre above the surface it's printing on, and presses the melt flat as it moves, so the line comes out wider than it is tall. Bambu Studio, the slicer that prepares prints for Bambu's machines, defaults to lines zero point four two millimetres wide and zero point two tall, for a zero point four millimetre nozzle.

### A millimetre of filament is a long line.

Squeezing a thick strand into a thin line stretches it out a long way, and the numbers show by how much.

A circle one point seven five millimetres across has an area of about two point four one square millimetres. Slicers treat a printed line as a rectangle with rounded ends, which for a zero point four two by zero point two millimetre line comes to about zero point oh seven five square millimetres. Plastic isn't created or lost on the way through the nozzle, so every millimetre of filament pushed in becomes about thirty-two millimetres of line coming out.

That ratio is how the printer controls the size of the line. To draw thirty-two millimetres of line, the slicer tells the extruder to push one millimetre of filament while the nozzle travels thirty-two. Push too little, and the line comes out thin and gappy: under-extrusion. Push too much, and it bulges into blobs: over-extrusion. The calibration a printer runs on a new filament is mostly about getting that one ratio right.

## Idea two: the layer.

One line on its own is a thin bead of plastic. The second idea is how lines add up to a solid object: side by side into a layer, then layer on layer. A part is a stack of flat slices, and in each one, the printer draws the outline as walls, then fills the inside.

The printer draws one layer at a time, moving the nozzle across the plate in two directions: left and right, the X axis, and front to back, the Y axis. In each layer, it traces the part's outline first, usually two or more loops of line called walls, or perimeters, because those are what you see and touch. Then it fills the inside with infill: solid lines for the top and bottom few layers, and a sparse pattern in between, often around fifteen percent, which saves plastic and time without making the part much weaker.

When a layer is done, the printer moves up exactly one layer height, along the vertical Z axis, and starts the next. Some printers lower the bed, and others raise the nozzle; either way, the gap between them grows by one layer: zero point two millimetres at the default setting. The eh one mini has the layout Bambu Studio's machine profile calls "i three", after the Prusa i three that made it common: the bed slides front to back for Y, the toolhead slides left and right along a beam for X, and the beam climbs for Z. A C N C router uses the same three axes.

That's why a print takes hours. A part twenty millimetres tall, at zero point two millimetres per layer, is a hundred separate layers, each one drawn line by line, and something filling the eh one mini's full hundred and eighty millimetres of height would be nine hundred. Thinner layers make the sloping and curved surfaces smoother, because each step between layers is smaller, but every halving of the layer height doubles the number of layers to draw.

Layer one is special, because it goes down on the build plate: a removable steel sheet with a textured or smooth coating, heated so the first layer stays soft enough to grip it. How warm depends on the plastic and the plate's coating. Bambu Studio's P L A profile for the eh one mini heats a textured P E I plate, polyetherimide, to sixty-five degrees, and a smooth cool plate to only thirty-five, and the eh one mini's plate can reach eighty degrees. If the first layer doesn't stick, nothing above it has anything to stand on, which is why the first layer gets more attention than any other.

## Idea three: the bond between layers.

The first two ideas describe a stack of lines. The third is what turns the stack into one solid part, and it's also where that part is weakest.

Melted plastic sticks to plastic. When a fresh line comes out of the nozzle at two hundred and twenty degrees, and lands on the layer below, its heat softens the top surface of that layer for a moment, and the long molecules of the two mix at the boundary, before both cool and set. P L A turns rigid below its glass transition temperature, sixty degrees on Bambu's datasheet, so this mixing has a short window: the moment while the new line is still hot, and the old one is warm.

A line has no such seam along its length. It's one continuous strand of plastic, set in one pass. The joint between layers is always the newest, briefest bond in the part, and that is the opening puzzle answered.

Bambu prints standard test bars both ways for every filament it sells, and the gap appears in all of them. A bar lying flat, pulled end to end, has its lines running along the pull, so it has to break the lines themselves. A bar standing up has its layers stacked across the pull, so it only has to separate one bond. How big the gap is depends on the plastic, and how well it bonds. P L A Basic keeps eighty-nine percent of its strength standing up: thirty-five megapascals flat, thirty-one standing. T P U, thermoplastic polyurethane, the flexible one, keeps eighty-two percent. And P E T G H F keeps only sixty-eight percent.

The bond is also why cooling is a balancing act. Every printer blows air at the fresh line through a part-cooling fan, so it sets quickly, and holds its shape. The more the fan cools it, the less heat is left to fuse it to the layer below. Bambu's P L A datasheet simply says to turn the fan on; its P E T G H F sheet allows only zero to sixty percent fan, because P E T G bonds better when it stays hot a little longer.

### Overhangs: a layer needs something underneath.

The same three ideas explain the other classic printing problem. A layer can only bond to plastic directly underneath it, so a wall that leans outward is printing partly onto air.

In a wall leaning out at an angle from vertical, each layer sits a little further out than the one under it. With zero point two millimetre layers, the step is zero point two millimetres times the tangent of the angle. So at forty-five degrees, each line hangs about halfway off the line below, and at sixty degrees, more than four-fifths of it is over air. At seventy degrees, each line misses the one below entirely. Each line needs enough plastic beneath it to bond to before it cools; with too little, it sags, and the sag gets worse with every layer. Bambu's datasheet puts P L A Basic's limit, its maximum overhang angle, at fifty-five degrees from vertical, and P E T G H F's at about seventy.

Past that angle, the slicer adds supports: a scaffold of thin, weakly bonded lines, printed under the overhang, and broken off afterwards. A short horizontal span between two walls, a bridge, is the one exception: the printer stretches each line across the gap like a rope between two posts, and P L A Basic manages bridges of up to thirty millimetres that way.

## Where you might have seen this.

Anyone who has piped icing onto a cake has done the line part by hand. Squeeze the bag harder, and the line gets fatter; move faster, and it thins out. A printer's extruder and motion system are doing the same balancing, but measured to a fraction of a millimetre. Plywood is the other half: it's strong in the directions its plies run, and weak where they meet, which is why it splits along its layers, and almost never across them.

## Orienting a part.

The strength gap has a practical side, and it's the most useful thing in this article. Before printing anything that has to take a load, decide which way the load will pull, and lay the part down so the load runs along its layers, rather than across them.

A wall hook makes the case. Printed standing up, as it hangs, the hook's weight pulls its curve open across the layers, and it snaps at a layer line. Printed lying on its side, the same curve runs along the lines, and it holds much more. The slicer will print either; only the person setting up the print knows where the load will be.

Orientation also decides how many overhangs need support, how much of the part touches the plate, and which surfaces show layer lines. These pull in different directions, and Orientation and Supports weighs them against each other.

## Safety at the printer.

A printer is a slow machine, but it runs hot, and it runs unattended for hours.

The nozzle and heater block sit at a hundred and ninety degrees and up, far above what burns skin, and they stay hot for minutes after a print ends. The build plate can be at eighty degrees. Lift a finished part off once the plate has cooled, and keep fingers off the toolhead while the printer is running or heating. Melting plastic also releases a mixture of vapours, known as volatile organic compounds, and ultrafine particles small enough to be breathed in like a gas. U L Research Institutes' guidance ranks the common filaments A B S, acrylonitrile butadiene styrene, highest, then nylon, then P L A. It recommends P L A where possible, a room with good fresh air, with a local exhaust fan above the printer if you can, the lowest temperature the filament allows, and not hovering over a running print to watch it. Put the printer somewhere you don't sleep, and treat ventilation as part of the setup.

And unattended printing: a printer that runs overnight is a heater running overnight. Keep it on a non-flammable surface, away from curtains and paper, and keep its firmware updated, since thermal-runaway protection, which shuts the heater off if the temperature reading stops making sense, lives in the firmware.

## Practice.

Five questions, using the article's numbers: lines zero point four two by zero point two millimetres, so about thirty-two millimetres of line per millimetre of filament, and P L A at one point two four grams per cubic centimetre. Try each one before the answer.

Question one. The slicer says a part needs four and a half metres of filament. About how long is the line the printer draws?

[pause 4]

Every millimetre of filament becomes about thirty-two millimetres of line, so the line is about four and a half metres times thirty-two: about a hundred and forty-four metres long. That's the length the nozzle actually lays down, not counting the moves between lines, where it extrudes nothing.

Question two. What does that four and a half metres of one point seven five millimetre P L A weigh?

[pause 6]

The filament's cross-section is about two point four one square millimetres, so four thousand five hundred millimetres of it is about ten thousand eight hundred cubic millimetres: ten point eight cubic centimetres. At one point two four grams per cubic centimetre, that's about thirteen point four grams. Slicers show both numbers, and the weight is what tells you how much of a one kilogram spool a print will use: this one would use about one point three percent of it.

Question three. A part is thirty-six millimetres tall. How many layers does it take at zero point two millimetres, and at zero point one two? What does the finer setting buy, and what does it cost?

[pause 5]

Thirty-six over zero point two is a hundred and eighty layers, and thirty-six over zero point one two is three hundred. The finer setting makes each step between layers smaller, so curved and sloping surfaces look smoother. It costs time: two-thirds more layers, each one drawn line by line, so the print takes much longer.

Question four. A shelf bracket is an L shape: one arm screws to the wall, the other holds the shelf, and the load bends it at the corner. Should it be printed with the L standing up, or lying flat on its side?

[pause 4]

Lying flat on its side, so the L shape is drawn in every layer. Then the bending at the corner runs along the lines, and the part has to break whole lines to fail. Standing up, the corner's layers would be stacked across the bend, and it would split at a layer line, where P E T G, for example, has only about sixty-eight percent of its flat strength.

Question five. A P L A part has a chamfer under a ledge, leaning out forty-five degrees from vertical, and a second one at sixty-five degrees. Which one can print without support?

[pause 5]

At forty-five degrees, each line hangs about forty-eight percent off the one below, inside P L A Basic's fifty-five degree limit, so it prints without support. At sixty-five degrees, each line steps out about zero point four three millimetres, more than its own zero point four two millimetre width, so it misses the line below entirely. It needs support, or the part needs turning so that surface faces up.

## Quick recap.

One line, metered: the extruder pushes filament into the hotend, and the nozzle lays it as a line about zero point four two by zero point two millimetres.

One millimetre in, thirty-two out: plastic in equals plastic out, so the slicer sets the line's size by how far it pushes the filament.

Layers stack along Z: walls, then infill, then up one layer height. Twenty millimetres at zero point two is a hundred layers.

The bond is the weak spot: layers fuse only in a brief hot window. Standing bars break at sixty-eight to eighty-nine percent of flat ones.

Overhangs need plastic underneath: past about fifty-five degrees for P L A, each line is mostly on air. Supports, or a new orientation, fix it.

And orient for the load: lay a part so the force runs along its layers, not across them.

[pause 1]

Every number in this article came from one plastic's datasheet, and each plastic sets its own. Next comes Filament Materials: P L A, P E T G, and T P U Compared.

That's the end of How F D M Printing Works.
