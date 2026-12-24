---
title: "A First Project: A V-Carved Name Sign From Drawing to Finished Part"
source: src/content/cnc/first_project.md
---

Flux and Filament. C N C, A First Project. Article one: A V-Carved Name Sign. From Drawing to Finished Part.

[pause 1]

A routed name sign, the kind on a cottage door or a house-number post, is a good first job, because it needs almost everything a small C N C router does, and nothing exotic. Lettering is V-carved into the face, then the outline is cut all the way through, to free the sign from the board. That's two bits, two kinds of toolpath, a cut through the full thickness, and a part that has to stay put until the end.

Each step has its own article. This one is about how they fit together on a real job, and the decisions that only show up when they do. Four ideas carry it.

First, the order is planned first. The cut that frees the part goes last, and everything that holds the board is placed around it.

Second, each bit gets its own numbers, and its own file. The feeds come from the bit maker's chart, and G R B L's lack of tool changes means one file per bit.

Third, at the machine, the zeros are set once, and Z is found twice. X and Y never move between bits; Z is probed again for each.

And fourth, off the machine, the tabs are the last cut. They're broken, and sanded flush by hand.

## Idea one: plan the order around the last cut.

Before anything is drawn, the job's order is fixed by one fact: once the outline is cut through, the sign is held only by its tabs. Every other cut has to happen while the board is still whole, and clamped.

So the V-carve runs first, and the profile runs last. The V-carve is also the cut most sensitive to the stock moving, or sitting unevenly: every tenth of a millimetre the surface sits off Z zero changes a ninety degree groove's width by two tenths. A board flat on a surfaced spoilboard is the starting point.

The board is then sized for the holding, not only for the sign. The example here is a two hundred by eighty millimetre sign, from an eighteen millimetre pine board, three hundred by a hundred and forty, with work zero at its front-left corner, and Z zero on its top. The outside profile's path runs one bit radius out, three point one seven five millimetres for a quarter-inch bit, so the bit's outer edge reaches six point three five millimetres beyond the sign: at two hundred and fifty-six point three five millimetres on the right. Clamps on the board's ends, starting at two hundred and eighty millimetres, sit twenty-three point six millimetres clear of that edge. Workholding asks for a margin wider than the bit's radius; this is several times that. The board is bigger than the sign on purpose: the margin is where the clamps go.

## Idea two: two bits, two files.

With the order fixed, the job is built in FreeCAD's CAM workbench, CAM being computer-aided manufacturing: the part of the software that turns a drawing into toolpaths. One Job holds both operations, with the stock set to the board's real size.

### The V-carve.

The lettering comes first. It's text from the Draft workbench's ShapeString, cut with FreeCAD's Vcarve operation, and a ninety degree V-bit, twelve point seven millimetres, half an inch, across. The choice that matters is the font. A ninety degree bit cuts a stroke to half its width in depth, and can't cut a stroke wider than its own twelve point seven millimetre diameter. A bold font with strokes up to eight millimetres wide keeps the deepest cut to four millimetres, well inside the bit, with no strips left uncut down the middle. The V-bit's Tool Controller takes its feed and speed from its own maker's chart.

### The profile.

The outline comes second. It's an outside Profile with compensation on, using a quarter-inch two-flute upcut spiral. Upcut, because the chips have to climb out of a slot eighteen millimetres deep, which is the upcut's strength; the cost is some fuzz along the sign's top edge, which sanding removes. Its flutes have to be longer than the eighteen and a half millimetre cut.

Its feed comes from the chart, in four steps.

One, chip load. Amana Tool's chart for its two-flute spiral plunge bits gives five to seven thousandths of an inch per tooth, for a quarter-inch bit in softwood or hardwood: zero point one two seven to zero point one seven eight millimetres.

Two, spindle speed. The DeWalt router at dial one, about sixteen thousand R P M.

Three, multiply. Sixteen thousand, times two flutes, times zero point one two seven millimetres: four thousand and sixty-four millimetres a minute, at the low end of the chip load.

And four, plunge. The same chart gives the ramp-down feed as the feed rate divided by the number of flutes: four thousand and sixty-four over two, two thousand and thirty-two millimetres a minute.

Depth is set for the chart too, which assumes a cut no deeper than the bit's diameter, six point three five millimetres. A Step Down of four millimetres, to a Final Depth of minus eighteen and a half, stays inside that, and puts the last half millimetre into the spoilboard, so the bottom edge comes out clean. That's five passes: Z minus four, minus eight, minus twelve, minus sixteen, and minus eighteen and a half. Four full passes, and a short fifth, with the V-carve on top cut before any of them.

Two dressups finish the profile. Tags: four tabs, moved to the long sides, where they're easiest to sand. And a Ramp entry, so the bit eases into the wood instead of plunging. Direction is the last setting: climb leaves the cleaner wall, but loads a light machine harder, so cut a scrap test both ways first.

Clearance Height and Safe Height go above the tallest clamp, so that rapid moves pass over them.

### Writing the files.

Last comes the output. G R B L can't change tools, and treats M six as an unsupported command. So the Job's Order Output By is set to Tool, with Split Output on, and the G R B L post-processor writes two files: one for the V-bit, and one for the spiral. Run the CAM Simulator on the whole job before posting it, and open each file, to check that it starts with the units and work offset, and runs M three with the speed you set.

## Idea three: at the machine.

With two files written, the work moves to the machine. This is the sequence.

One: clamp the board at its ends, flat on the spoilboard.

Two: home, so machine zero is known.

Three: zero X and Y at the board's front-left corner, where the Job's origin is. These zeros are set once, for the whole job.

Four: fit the V-bit, and probe Z on the touch plate, then take the clip off.

Five: check the first file without cutting. Look at it in the visualizer, send it through G R B L's check mode, raise Z above the clamps and trace the Outline, and for a new file, an air run with the spindle off.

Six: run the V-carve. Set the dial, start the spindle at its switch, and start the job.

Seven: change bits. Raise Z well clear, stop the spindle at its switch, and fit the quarter-inch spiral. Don't touch X or Y.

Eight: probe Z again for the new bit, and take the clip off.

And nine: check and run the profile, the same way as the first file.

Step seven is where a two-bit job usually goes wrong. Zeroing X and Y again for the second bit, even by a millimetre, moves the outline relative to the lettering, and the sign comes out off-centre. Only Z belongs to the bit; X and Y belong to the board.

## Idea four: off the machine.

With the profile done, the sign is still in the board, held by its four tabs. Unclamp the board, cut or break the tabs, and sand each stub flush with the edge. Sand the top edge, where the upcut lifted fibres, and lightly sand the face, keeping clear of the V-carve's crisp edges and points: a V-carve's corners are part of the lettering.

## Where you might have seen this.

Routed wooden signs are everywhere once you look: cottage and house names, house numbers on a post at the end of a lane, and the trail markers and campsite signs in parks. Many are V-carved letters in a plain board: the same two-bit job as this one.

## Safety: check before each file, not once.

The safety habits from the earlier articles apply twice on a two-bit job, once for each file. The touch plate's clip comes off before the spindle starts, every time Z is probed. Each file is checked before it runs, because the second file's toolpath passes closer to the clamps than the first. Stay at the machine for the profile's last pass: that's when a tab that's too thin can let the part move. And wear eye protection throughout.

## Practice.

Four questions on the job's numbers, and its order. Try each one before the answer.

Question one. What feed rate goes with the high end of the chart's chip load, zero point one seven eight millimetres, at the same sixteen thousand R P M?

[pause 5]

The feed rate is R P M, times flutes, times chip load: sixteen thousand, times two, times zero point one seven eight, about five thousand seven hundred millimetres a minute. The low end, four thousand and sixty-four, is the better start on a light machine.

Question two. Why not cut the profile first, and the lettering second?

[pause 4]

Once the profile is cut, the sign is held only by its tabs. The V-carve would then be cut into a part that can flex or shift, and a V-carve's width changes with every fraction of a millimetre of height. The cut that frees the part goes last.

Question three. After the V-carve, you fit the quarter-inch spiral. Which zeros do you set again?

[pause 3]

Only Z. The new bit sticks out of the collet a different amount, so Z is probed again. X and Y belong to the board; setting them again would shift the outline relative to the lettering.

Question four. The board is shorter, and the right-hand clamp now starts at two hundred and sixty-five millimetres. With the sign's right edge at two hundred and fifty, and a quarter-inch bit, how much clearance is left?

[pause 5]

The bit's centre runs three point one seven five millimetres out, at two hundred and fifty-three point one seven five, and its outer edge another three point one seven five beyond, at two hundred and fifty-six point three five. The clamp starts at two hundred and sixty-five, so eight point six five millimetres clear. That's still more than the bit's radius, but leaves little room for a clamp that sits slightly off where you measured it.

## Quick recap.

Order: the cut that frees the part goes last; the V-carve runs while the board is whole and clamped.

Board size: bigger than the part, so the clamps sit outside the bit's outer edge, one radius beyond the path.

Profile numbers: a quarter-inch two-flute upcut at sixteen thousand R P M. Four thousand and sixty-four millimetres a minute, from Amana's chip load, a ramp at half that, and a Step Down of four millimetres, to minus eighteen and a half, in five passes.

Two files: G R B L can't change tools, so Order Output By Tool, with Split Output, gives one file per bit.

Zeros: X and Y once, at the board's corner; Z probed again for every bit.

Each file checked: the visualizer, check mode, the Outline above the clamps, and an air run for a new file.

And tabs: break or cut them, sand flush, and sand the upcut's fuzz from the top edge.

[pause 1]

The sign is cut, and the shop is full of dust. Next comes Dust, Noise and Finishing: The Work Around a C N C Cut.

That's the end of A First Project.
