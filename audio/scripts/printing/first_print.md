---
title: "First Print and Calibration: The Layer That Decides Everything"
source: src/content/printing/first_print.md
---

Flux and Filament. Three D Printing, Printing Basics. Article five: First Print and Calibration. The Layer That Decides Everything.

[pause 1]

The first layer of a print is laid zero point two millimetres above the plate, and an error of half that is enough to spoil it. Put the nozzle a tenth of a millimetre too high, and each line of plastic lands as a round bead, zero point three two millimetres wide where the slicer planned zero point four two, with a gap between it and the next. Put the nozzle eight hundredths of a millimetre too low, and the same plastic is squeezed out zero point six five millimetres wide, into lines laid only zero point three eight apart, so each one is forced up over its neighbour. Every layer after the first is built on the one below, so a bad first layer undermines everything printed on it.

Getting that tenth of a millimetre right is what calibration means on a desktop printer, and most of it now happens by itself. This article answers three questions about a first print.

First, what does the printer do before it prints? The eh one mini runs through a sequence of checks and measurements first.

Second, why is the first layer so sensitive? It's the one layer that has to be squeezed onto a surface, rather than onto plastic.

And third, how do you tell if it worked? A first layer can be read by eye, before the rest of the print is wasted on it.

## Question one: what happens before the first layer?

Pressing Print on an eh one mini starts a sequence of preparations before any part appears. All of it is in the start G-code, the block of G-code commands Bambu Studio puts at the front of every print file, and Bambu's comments in that file name each step. In order: heat the bed and nozzle; shake each axis for a vibration check; detect the build plate; wipe the nozzle; level the bed under the first layer; turn on vibration suppression; draw a load line; watch for runout, clogs, and tangles; and an extrusion test, if ticked.

Three of the steps do the essential work.

Heat. The bed and nozzle come up to the filament profile's temperatures: sixty-five degrees and two hundred and twenty degrees for P L A, on a textured plate.

Measure the bed. The printer measures the plate's height at a series of points: the subject of the next question.

And prime the nozzle. It draws a load line along the edge of the plate, away from the part, so that plastic is already flowing steadily when the part's first line begins.

The other steps protect the print. The vibration check shakes each axis to measure how the machine resonates, so that vibration suppression, switched on later, can cancel those vibrations during fast moves. Detecting the plate catches the wrong plate, or none, before the nozzle goes near it. And the runout, clog, and tangle detection watch the filament for the rest of the print: for the end of the spool, a blocked nozzle, and a spool that has snagged.

Two of the steps are optional, and Bambu Studio's print dialog has a switch for each.

Auto Bed Leveling: "This checks the flatness of heatbed. Leveling makes extruded height uniform." On its automatic setting, it runs "a leveling check, about ten seconds", and skips the full measurement if the surface is fine.

And Flow Dynamics Calibration: "This process determines the dynamic flow values to improve overall print quality." Its automatic setting skips it "if the filament was calibrated recently". In the start G-code, it's a short extrusion test.

For a first print, leave both on their automatic settings. They exist because the two things most likely to be off on a new machine, or one that's just been moved, are the bed's height, and how a new spool flows.

## Question two: why is the first layer so sensitive?

Every other layer lands on plastic the printer just made, at a height it controls exactly. The first layer lands on the plate, and the plate is never perfectly flat, or in exactly the place the printer expects.

The slicer plans each line as a set volume of plastic per millimetre, about zero point oh seven five four square millimetres of cross-section for a zero point four two by zero point two millimetre line, and the extruder pushes exactly that much, whatever happens below the nozzle. The gap between the nozzle and the plate decides the line's height, so it also decides its width.

Too high, and the plastic has room to stay round. A bead zero point three millimetres tall is only zero point three two wide, less than the zero point three eight the slicer leaves between lines, so the layer has gaps, and each bead barely touches the plate. It peels away easily, and the print can come loose partway through.

Just right, and the plastic is pressed into a flattened line zero point four two millimetres wide, that overlaps the next line slightly. The lines fuse into one closed sheet, gripping the plate across their whole width.

Too low, and the plastic is forced sideways. A line zero point one two millimetres tall would have to be zero point six five wide, but the next line is only zero point three eight away, so the excess is pushed up into ridges, and the nozzle drags through it.

Two of the eh one mini's settings exist for this layer alone. The P L A profile turns the cooling fan off for the first layer, so the plastic stays soft long enough to flow into the plate's surface, and the standard process prints the first layer at only fifty millimetres a second, a quarter of the outer-wall speed. And the start G-code ends with a line for the textured plate: it lowers the nozzle by two hundredths of a millimetre, with Bambu's comment that "the nozzle was touching topmost of the texture when homing". The printer measured the tops of the plate's bumps, and the plastic has to fill the valleys between them too.

### Levelling: following a plate that isn't flat.

The first layer's height has to be right across the whole part, not only where the printer happened to measure. That's the job of bed levelling.

Bed levelling measures the plate's height at a series of points, and builds a map of its surface between them. During the first layers, the printer raises and lowers the nozzle as it moves, so the gap stays the same everywhere. Levelling doesn't flatten the plate; it follows it. Without it, a plate even a few hundredths of a millimetre higher in the middle than at the corners would get a first layer that's squashed in the middle, and loose at the edges, by the same arithmetic.

The eh one mini measures only the area the first layer will cover: its start G-code gives the levelling command the first layer's corner and size, worked out by the slicer. A small part in the middle of the plate gets a few quick measurements, and the rest of the plate is skipped.

## Question three: how do you tell if it worked?

The first layer is visible for the first few minutes of a print, and it can be judged before anything else is wasted on it. Stay and watch it.

Look at the lines. A good first layer is flat and closed: the lines are flattened, touch each other with no gaps, and leave no ridges. Round lines with gaps between them mean the plastic isn't being pressed down: the nozzle is too high, or not enough plastic is coming out. Ridges, rough lines, or a nozzle scraping through the plastic mean too much is being squeezed out: the nozzle is too low, or too much plastic is coming out.

Look at the corners. Corners, and the ends of thin features, are where a part first starts to peel. A corner that lifts while the first layer is still printing means it isn't gripping the plate.

And look at the plate. If the lines look right but still don't grip, suspect the surface: grease and dirt on the plate stop plastic sticking, even when it's pressed down properly. Prusa's handbook, for the plates coated in P E I on its own printers, recommends cleaning with isopropyl alcohol on an unscented paper towel, or warm water with a few drops of dish soap, with the plate cold, and not touching the surface with your hands or dirty tools afterwards.

If the first layer is good, and the print still fails later, the cause is somewhere higher up the stack. Rough, bubbly lines and fine strings point to a damp spool. A sagging or messy overhang points to the overhang limits, and the support settings. Troubleshooting Prints works through the other failures.

### Flow ratio.

There's one calibration number a printer can't measure by touching the plate: how much plastic actually comes out, for a given push of the filament. Each filament profile carries a flow ratio that scales every extrusion in the file. Bambu Studio's description of it is that the material "may have volumetric change after switching between molten state and crystalline state", that the setting "changes all extrusion flow of this filament in gcode proportionally", and that the "recommended value range is between zero point nine five and one point oh five".

Bambu's own profiles show how small these corrections are: zero point nine eight for P L A Basic, and one point oh oh for T P U. The P E T G H F profile uses zero point nine four, just outside the range the description recommends, which shows the range is guidance, rather than a limit. For a first print, leave the flow ratio as the profile sets it. It's worth changing only once prints are reliable, and a surface shows a consistent fault, such as gaps on top surfaces; Calibrating a Filament walks through the test.

## Where you might have seen this.

A hot glue gun shows the first layer's whole problem. Held high above the paper, it leaves a round bead that sits on top, and peels off once it's cool. Pressed close, the same glue is flattened into a wide strip that grips the paper across its whole width. Pressed hard against it, the glue squeezes out sideways from under the nozzle in a mess. A first layer works the same way, about ten times smaller.

## Safety at the printer.

The heat, the fumes, and unattended printing are covered in How F D M Printing Works. Two points matter more on a first print than at any other time. Watching the first layer means standing close to the machine: watch it, but keep fingers away from the nozzle and the moving bed. And take a finished part off once the plate has cooled from its sixty-five degrees: Prusa's handbook notes that prints on its textured plates detach by themselves as the sheet cools.

## Practice.

Five questions. These use the line model from How F D M Printing Works: a zero point four two by zero point two millimetre line holds zero point oh seven five four square millimetres of plastic. A line of height h is that cross-section, minus zero point seven eight five times h squared, all over h, plus h, wide. And lines are laid zero point three seven seven millimetres apart. Try each one before the answer.

Question one. The nozzle is five hundredths of a millimetre too high, so the first layer comes out zero point two five millimetres tall. How wide is each line, and does the layer close up?

[pause 6]

Zero point oh seven five four, minus zero point oh four nine one, over zero point two five, plus zero point two five: about zero point three five five millimetres. That's narrower than the zero point three seven seven between lines, so there's a gap of about two hundredths of a millimetre between each pair. The layer won't close, and its grip on the plate is weaker. Half the error of the "too high" case is still enough to see.

Question two. A hundred millimetre line takes about three point one four millimetres of one point seven five millimetre filament, at a flow ratio of one point oh oh. How much does it take at P L A Basic's zero point nine eight, and how much narrower does the line come out?

[pause 6]

The flow ratio scales every extrusion: three point one four times zero point nine eight, about three point oh seven millimetres of filament. The cross-section drops from zero point oh seven five four to zero point oh seven three nine square millimetres, and at zero point two millimetres tall, that makes the line about zero point four one millimetres wide, instead of zero point four two. A two-percent change is barely visible on one line, but it's the difference between a top surface that's slightly crowded, and one that isn't.

Question three. The first layer's lines are round, with thin gaps between them, and one corner is starting to lift. Name two likely causes, in the order to check them.

[pause 5]

Round lines with gaps mean the plastic isn't being pressed onto the plate. First, the nozzle is too high for this plate: check that the plate in the printer is the one selected in the slicer, since the textured plate has its own offset, and that levelling ran. Second, the plate may be dirty, so the plastic isn't gripping even when it's pressed down: clean it, with the plate cold, and don't touch the surface. Not enough plastic coming out, from a partly blocked nozzle, or a damp spool, is the third.

Question four. The eh one mini's plate is a hundred and eighty by a hundred and eighty millimetres, but it levels only the area under the first layer. For a twenty millimetre cube, roughly what fraction of the plate is that, and why is it enough?

[pause 5]

Twenty by twenty is four hundred square millimetres, out of thirty-two thousand four hundred: about one point two percent of the plate. It's enough because the first layer is the only one that touches the plate. Every layer above it lands on plastic, so the shape of the rest of the plate never affects the print, and measuring it would only add time.

Question five. The eh one mini lowers the nozzle by two hundredths of a millimetre for the textured plate. Why lower, rather than higher, and why is the number so small?

[pause 5]

When the printer measures a textured plate, the nozzle meets the tops of the bumps, so it thinks the surface is higher than its average. The first layer has to fill the valleys too, so the nozzle needs to come down a little, to give the same squish as on a smooth plate. The bumps are small, so the correction is too: two hundredths of a millimetre is a tenth of a layer, small enough to leave the line's shape almost unchanged, and large enough to press it into the texture.

## Quick recap.

The printer prepares itself: heat, measure the bed, and prime the nozzle. The eh one mini also checks vibration, the plate, and the filament.

The first layer is squeezed onto the plate: the same plastic, with a different gap. Too high leaves gaps; too low leaves ridges.

A tenth of a millimetre matters: a tenth too high turns a zero point four two millimetre line into a zero point three two millimetre bead.

Levelling follows the plate: it measures the area under the first layer, and moves the nozzle to keep the gap even.

Watch the first layer: flat, closed lines, and flat corners, mean the rest of the print has a foundation.

And leave flow ratio alone at first. It's a small correction, recommended between zero point nine five and one point oh five.

[pause 1]

With a good first layer, the next step is printing parts of your own design. Next comes Designing for Print: Edges, Holes, Fits and Walls That Print Well.

That's the end of First Print and Calibration.
