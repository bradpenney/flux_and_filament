---
title: "Troubleshooting Prints: Working Back From What a Failure Looks Like"
source: src/content/printing/troubleshooting.md
---

Flux and Filament. Three D Printing, Materials and Fixes. Article six: Troubleshooting Prints. Working Back From What a Failure Looks Like.

[pause 1]

Bambu Lab's wiki calls spaghetti "one of the most common print problems in F D M three D printing", and its explanation shows how failures work in general. The nozzle doesn't know the print has failed. When a part warps loose, or an overhang collapses, the printer goes on following its G-code, laying plastic into empty air, and the result is a nest of loose filament. The visible failure is the end of a chain; the cause happened earlier. The causes and fixes here come from Bambu Lab's print-quality pages.

Troubleshooting is working back along that chain. Three questions do most of it.

First, when did it fail? At the first layer, or partway up.

Second, what does it look like? Each common failure has its own appearance, and its own short list of causes.

And third, where along the filament's path is the fault? From spool to plate, each part of the printer fails in its own way.

## Question one: when did it fail?

The moment a print fails narrows the cause more than anything else. Bambu's spaghetti guide splits its causes in two, on exactly this question.

### At the first layer.

If the plastic never sticks, or the first lines come out round, gappy, or scraped thin, the problem is the first layer. Bambu's list of causes for first-layer spaghetti, in its order:

One: a dirty plate. Dust, grease, and fingerprints; Bambu calls this "the most common cause of first-layer spaghetti." Wash the plate with warm water, dish soap, and a grease-free sponge, and hold it by its edges afterwards.

Two: the wrong plate type in the slicer. Each plate has its own bed temperature, so the wrong choice can leave the plate too cool to grip.

Three: levelling. Rerun the printer's automatic bed levelling, and check for debris under the plate.

Four: wet filament. Steam in the nozzle makes the extrusion uneven, which spoils the first layer too.

And five: a fast first layer. Bambu recommends an initial layer speed of thirty millimetres a second or less.

### Partway up.

If the first layers went down well, and the print failed later, Bambu names three common patterns.

Warping. The corners lift slowly, until the nozzle catches the part and knocks it loose. Bambu's fixes are a clean plate, the right plate type, and a brim: a few extra lines around the base, that add grip. With A B S, A S A, and P C, the deeper cause is shrinkage in cool air.

Support collapse. An overhang without support, or not cooled enough, sags and gives way, and the nozzle hits the wreckage.

And nozzle scraping. A "clunk" mid-print, then the whole part knocked loose. Either the nozzle dragged across the part while travelling, where Bambu's fix is the slicer's Z hop, which lifts the nozzle for travel moves; or the part stood on too small a footprint to stay put, and for that, a brim five to eight millimetres wide.

When several parts share a plate and only one fails, Bambu's printers can skip the failed object, and finish the rest.

## Question two: what does it look like?

Four failures cover most bad prints that make it past the first layer, and each looks distinct enough to name on sight. Stringing: fine strands between two towers. Under-extrusion: a wall of sparse, gappy lines. Cracks between layers, as in an A B S box. And spaghetti: a toppled part, and a nest of filament. For spaghetti, work out whether it started at the first layer or partway up; the other three each have their own short list of causes.

### Stringing and oozing.

Stringing is the fine, cobweb-like strands pulled out between parts of a print as the nozzle travels; oozing is plastic leaking out when the nozzle shouldn't be extruding, leaving blobs and build-up. Bambu says the two share causes, mostly too much extrusion at the nozzle, damp filament, or retraction settings, and lists them.

Damp filament, the first to rule out: steam bursts push plastic out.

Long travel moves without enough retraction. Retraction pulls the filament back a little before each travel move. Increase the retraction length or speed, but Bambu advises keeping the length at two millimetres or less, since a long retraction can cause clogs. Placing parts closer together, and the slicer's Avoid crossing wall option, shorten the travel moves themselves.

A nozzle that's too hot, which makes the melt runnier.

And the wrong, or a worn, nozzle: a larger nozzle than the slicer was told about, or one worn wide with use.

### Under-extrusion.

Under-extrusion is too little plastic: lines too thin to touch, leaving a sparse, gappy surface. Bambu sorts it by where it shows. Across the whole part, the cause is one of two kinds.

Something resisting the filament: a tangled spool, a kinked or blocked feed tube, jammed or worn extruder gears, or a partly clogged nozzle.

Or the hotend can't melt it fast enough: the print is too fast for the temperature, so raise the temperature slightly, or slow down. If neither applies, the flow ratio may be set too low.

If the thin lines appear only at corners, Bambu points to the pressure advance value instead. Pressure advance adjusts the extrusion as the toolhead slows into a corner and speeds out of it; when it's wrong, corners come out under- or over-filled. The printer's flow dynamics calibration measures it.

### Cracks between layers.

A part that splits along its layer lines has layers that didn't bond well enough to resist their own shrinkage. Bambu notes it's common with A B S, A S A, P C, and the nylon composites. Its fixes all give each layer more heat, or more time, to bond: slow the walls down, and for A B S, it suggests a hundred and fifty millimetres a second for inner walls, and a hundred for outer; turn the part cooling fan down; and raise the bed five to ten degrees. It also warns that a slight clog can skip a layer, and look just like a crack.

## Question three: where along the path?

When nothing comes out, or the extrusion is uneven, the fault is somewhere between the spool and the plate. Checking along the path in order is faster than changing settings at random. The spool can be tangled, or not turning freely. The P T F E tube can be kinked, worn, or have debris inside. The extruder gears can be worn or jammed, or very soft T P U, or warm P L A, can be flattened and stuck. The hotend and nozzle can be too cold or too fast to melt, or have fibre or debris in the nozzle. And the plate can be dirty, or the wrong plate chosen in the slicer. Each part of the path fails in its own way, which is what tells the faults apart.

Bambu separates clogs by where they happen.

In the extruder. The filament is deformed and jammed at the drive gears. Bambu's causes: a chamber so warm that P L A or P E T G softens, and gets flattened by the gears, where the fix is to open an enclosed printer's door or lid for these plastics; worn or faulty gears; very soft filament, such as T P U eighty-five eh; and filament that's thicker or thinner in places.

And in the nozzle. The plastic doesn't melt fully, or can't flow: the temperature is too low, the print is too fast to melt the filament in time, or debris has built up inside, which fibre-filled filaments are prone to leave.

Bambu's own test separates the two: heat the nozzle to two hundred and twenty degrees, load P L A, and extrude by hand. A long, smooth strand dropping straight down means the nozzle is clear, and the gears work; a short, rough one means the nozzle channel is narrowed, or the gears are at fault.

## Where you might have seen this.

A doctor working out an illness uses the same method: when the symptoms started, what they look like, and which system could produce them, before reaching for a treatment. Changing a slicer setting without a diagnosis is the print-shop version of guessing at a prescription.

## Practice.

Four failed prints to diagnose. Try each one before the answer.

Question one. Two P E T G towers printed together come out joined by dozens of fine strands. The spool has been sitting beside the printer for a month. What do you check first, and what next?

[pause 4]

Dry the spool first. Damp filament is the first cause Bambu lists for stringing, and a month in room air is plenty for P E T G. If strings remain after drying: increase retraction slightly, keeping it at two millimetres or less, lower the nozzle temperature a little, or move the towers closer, to shorten the travel.

Question two. A box prints well everywhere except at its corners, where the walls come out thin and gappy. What's the likely cause?

[pause 3]

Pressure advance. Under-extrusion only at corners is the pattern Bambu ties to a wrong pressure advance value: the extrusion isn't keeping up as the toolhead decelerates and accelerates. Run the printer's flow dynamics calibration.

Question three. A tall, thin P L A part, printed standing on its end, comes out as a nest of filament, with the part lying on its side. The first layers were perfect. What happened, and what's the fix?

[pause 4]

The part was knocked over partway up: the pattern Bambu calls nozzle scraping. A good first layer rules out the plate; a tall part on a small footprint can be tipped over by ordinary contact with the nozzle, and the printer kept extruding into the air. Lay the part down, if it can print that way, or add a brim five to eight millimetres wide; if the nozzle was dragging across the part, turn on Z hop.

Question four. The printer heats up and moves, but no plastic comes out. Heating the nozzle to two hundred and twenty degrees, and extruding P L A by hand, gives a short, rough strand. Where is the fault?

[pause 4]

In the nozzle channel, or the extruder gears, not the spool or settings. Bambu's test reads a short, rough strand as a narrowed nozzle channel, or a faulty drive gear; a long, smooth strand would have cleared both. Clear the nozzle following the printer's clog-cleaning guide, then recheck.

## Quick recap.

When: a failure at the first layer is a first-layer problem: a dirty plate first, then the plate type, levelling, wet filament, and speed. Partway up, it's warping, a support collapse, or the nozzle knocking the part loose.

Spaghetti: the printer keeps extruding after the part has failed; the nest is the result, not the cause.

Stringing: dry the filament first, then retraction, at two millimetres or less, temperature, and shorter travel.

Under-extrusion: everywhere, it's something resisting the filament, or too fast to melt. Only at corners, it's pressure advance.

Cracks: layers too weak for their shrinkage, mostly A B S, A S A, P C, and nylon. Slower walls, less fan, and a warmer bed.

And clogs: in the extruder, from deformed or soft filament, a hot chamber, or worn gears; or in the nozzle, from too cold, too fast, or debris. Extrude by hand at two hundred and twenty degrees to tell which.

[pause 1]

That completes Materials and Fixes. Next comes Resin Printing, starting with How Resin Printing Works: Light, Liquid, and a Part Built Upside Down.

That's the end of Troubleshooting Prints.
