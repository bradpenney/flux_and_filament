---
title: "Calibrating a Filament: Temperature, Flow, and Pressure Advance"
source: src/content/printing/calibration.md
---

Flux and Filament. Three D Printing, Materials and Fixes. Article five: Calibrating a Filament. Temperature, Flow, and Pressure Advance.

[pause 1]

A spool of Bambu P L A Basic on an eh one mini prints well without any calibration of your own. Its profile carries values Bambu tested on that printer, and the printer measures the one value that changes from spool to spool, before it starts. A spool from another maker gets the Generic P L A profile instead, and Bambu describes the generic presets as "conservatively tuned for compatibility with a wider range of filaments". The clearest example is speed: Generic P L A tells the slicer the hotend can melt twelve cubic millimetres of plastic a second, where P L A Basic is allowed twenty-one.

Calibrating a filament means replacing those safe guesses with numbers measured for that spool, on that printer. The test procedures come from Bambu Lab's calibration pages, and Orca Slicer's calibration guide. This article answers three questions.

First, what does the printer calibrate by itself? On an eh one mini, one value out of five.

Second, which tests, in which order? Five short test prints, each of which depends on the ones before it.

And third, how do you trust the result? A test is only as good as the filament, nozzle, and plate it was printed with.

## Question one: what the printer does by itself.

Of the five values a filament profile needs tuned, the eh one mini measures one automatically. That one is flow dynamics, Bambu's name for what most slicers call pressure advance: how hard the extruder has to push ahead of a change in speed. Bambu's description of the eh one series' method is that the printer "will move the toolhead to the purge wiper to purge the filament, and use the eddy current sensor of the toolhead to detect the extrusion force". It needs firmware oh one point oh four or later, and the result, a number called the K value, is saved in the printer for that filament.

The other four come from the filament profile. Bambu's automatic flow rate calibration measures printed lines with a laser scanner, and Bambu's page is plain: "Only X one series support Auto calibration." On an eh one mini, the flow ratio is whatever the profile says, until you test it. Temperature, the maximum volumetric speed, and retraction are manual tests in Bambu Studio.

Bambu lists when flow dynamics should be run again, even though it's automatic: a new filament, from a different brand or a different model; a worn nozzle, or a replaced one, since nozzles differ slightly as made; and a change to the filament's maximum volumetric speed, or print temperature.

The automatic result isn't exact. Bambu reports "about ten percent jitter" between runs in its own testing, and lists the cases where the measurement isn't reliable: damp filament; soft filament, such as T P U; a worn or partly blocked nozzle; and a third-party hotend, which Bambu warns "may lead to inaccurate calibration results".

## Question two: which tests, in which order?

Each calibration is a small test print that varies one setting across the model, so you can see which value prints best. Bambu Studio offers them in its Calibration tab. Orca Slicer's guide gives the order to run them, "as each test builds on the results of the ones before it".

One: temperature first, because it sets how runny the plastic is, and every other test depends on that.

Two: maximum volumetric speed, so the tests that follow don't ask more of the hotend than it can melt.

Three: pressure advance, before flow ratio, because Orca's guide calls it "the value most often wrong", and a tuned one makes the flow test easier to read.

Four: flow ratio, usually a small correction to the profile's value.

And five: retraction, last, since both pressure advance and flow ratio change the pressure in the nozzle.

### Temperature.

Bambu describes the temperature tower as "a vertical tower containing multiple internal blocks, each with a different print temperature". Print it, then look at each block for the temperature that gives "the highest quality prints, with the least number of problems", such as stringing, layer adhesion, warping, and bridging. Look for all four on every block, not only the best-looking surface.

The spool's label gives the range to test. Bambu's own eh one mini presets print P L A at two hundred and twenty degrees, and P E T G H F, high flow, at two hundred and forty.

### Maximum volumetric speed.

A hotend can only melt so much plastic a second, and that limit is a volume. Bambu gives the formula for how much a line asks for: the volumetric speed, in cubic millimetres a second, is the layer height, times the line width, times the speed. The formula treats the line as a rectangle. The rounded-edge model in How F D M Printing Works gives about ten percent less, so the rectangle errs on the safe side.

Each filament profile carries a Max volumetric speed, and Bambu's guide explains what the slicer does with it: if a feature would exceed it, "the slicer automatically adjusts by reducing the speed". On the eh one mini's Standard process, the outer wall and top surface ask for sixteen point eight cubic millimetres a second, internal solid infill twenty-one, sparse infill twenty-four point three, and inner walls, at three hundred millimetres a second, twenty-seven. P L A Basic's limit of twenty-one slows the inner walls to about two hundred and thirty-three millimetres a second. Generic P L A's limit of twelve slows them to about a hundred and thirty-three, and pulls the outer walls down from two hundred to about a hundred and forty-three. That's why a generic profile prints noticeably slower, and why measuring the real limit of a good spool is worth doing.

The test prints a tower whose flow rises with height, until the hotend can't keep up. Bambu's instructions: find where "the layers start to fail, where the quality starts to drop, and how the gloss of the print changes", measure that height, and calculate. The maximum flow is the start value, plus the height times the step. Bambu's example starts at ten cubic millimetres a second, with a step of one per millimetre; quality drops at fourteen millimetres, giving ten plus fourteen: twenty-four cubic millimetres a second. Don't enter the edge of failure as the limit. Bambu suggests reducing it by five to ten percent, and Orca's guide by ten to twenty.

### Pressure advance.

Molten plastic in a nozzle is under pressure, and pressure takes time to build, and to bleed away. Bambu's description: during acceleration, "this lag can cause underextrusion, resulting in gaps or thin lines", and when decelerating, "the residual pressure causes excess filament to ooze out, leading to blobs or stringing". Pressure advance corrects for it, pushing filament a little harder as the toolhead speeds up, and easing off as it slows.

Picture a toolhead slowing into a corner, and speeding up out of it. Without pressure advance, the plastic leaving the nozzle lags the toolhead's speed: it keeps flowing as the head slows, leaving a blob at the corner, and is slow to recover afterwards, leaving a thin line. With pressure advance, the extruder pushes ahead of the change, so the flow follows the speed, and the corner is clean. Corners are where the toolhead changes speed most, so they show a wrong K value first.

The amount of correction is the K value. In Bambu's words, "a higher K value means more compensation", and a combination of printer and filament with a higher K "has more slop, or more delay, to extrusion commands". Bambu's example results are small numbers: zero point oh one five from an automatic run, and zero point oh three from a manual one.

On an eh one mini, the automatic calibration is the place to start. The manual tests are for when it isn't reliable, such as T P U, or a third-party hotend. Bambu Studio's manual methods include two.

The P A Tower: the K value rises by zero point oh oh two for every millimetre of height. Look at the corners, find the height where they look best, and multiply: best at fifteen millimetres gives zero point oh oh two times fifteen: zero point oh three.

And the P A Pattern: a pattern of corners, each printed with a different K. Pick the one that extrudes "full but not excessive" at the corner.

Bambu's manual guide uses the pattern method, and recommends a step of zero point oh oh two, for a finer choice of values.

### Flow ratio.

The flow ratio scales every extrusion in the file. The test prints a row of flat blocks, each with a different flow modifier, and the one to choose is the one with the smoothest top surface. Too much flow leaves "lines that overlap too much"; too little leaves "gaps in the printed lines".

Bambu Studio runs it in two passes. Coarse: blocks from eighty to a hundred and twenty percent of the profile's value, in steps of five percent. And fine: blocks from ninety-one to a hundred percent of a starting value, in steps of one percent.

Each result is applied as a percentage of the value it started from: the new flow ratio is the old one, times a hundred plus the modifier, over a hundred. Bambu's worked example: P L A at zero point nine eight, with the smoothest coarse block at plus five, gives zero point nine eight times a hundred and five over a hundred: one point oh two nine. The fine pass then picks minus six, giving about zero point nine six seven.

When two blocks look equally good, Bambu's advice is to "avoid selecting the sample which shows slight signs of under-extrusion": on a larger print, those faint gaps grow.

### Retraction.

Before every travel move, the extruder pulls the filament back slightly, so the nozzle doesn't drip on the way. The retraction test prints a tower with a different retraction length at each level; the right length is the shortest one that gives a clean tower. Bambu notes that P L A and A B S ooze little, so their towers often look clean from the bottom, and in that case suggests zero point two to zero point four millimetres. A tower still stringing at the top isn't a retraction problem at all: Bambu's advice is to dry the filament, and check the nozzle is installed without leaks.

## Question three: how do you trust the result?

A calibration measures the whole system: printer, nozzle, filament, and plate together. Anything wrong with one of them ends up in the number. Bambu's checklist before calibrating flow:

Dry filament. Damp filament makes "the calibration results unsuitable for use with fresh filament", in Bambu's words, so dry it first.

A clean nozzle and extruder. A partial clog, or dust on the drive gears, skews the result. If print quality drops after calibrating, Bambu's order is to clean the extruder and nozzle before calibrating again.

And a washed plate. The test lines have to stick, and line tests in particular depend on a good first layer; Bambu recommends bed levelling on, for the P A line test.

Then save the result to the filament profile, under a name you'll recognize. A calibration belongs to one filament, on one printer and one nozzle: a new brand, nozzle, or printer needs its own.

Two of the values interact. Orca Slicer's guide notes that "pressure advance and flow ratio affect each other slightly"; if the flow ratio moved a lot, run a quick pressure advance test again.

## Where you might have seen this.

Bambu's own explanation of flow uses a tube of toothpaste: squeeze gently, and the line is thin and neat; squeeze hard, and it gets thick and messy. The same tube shows pressure advance. Squeeze, and the paste takes a moment to start; stop squeezing, and it keeps coming for a moment after. A printer's nozzle does both many times a second, at every corner.

## Practice.

Six questions: five on the arithmetic of each test, and one on reading a result. Try each one before the answer.

Question one. A filament starts at a flow ratio of one point oh oh. The smoothest coarse block is minus five; on the fine pass, starting from the coarse result, the smoothest is minus two. What's the final flow ratio?

[pause 5]

Coarse: one point oh oh times ninety-five over a hundred, zero point nine five. Fine: zero point nine five times ninety-eight over a hundred, about zero point nine three one. That's below Bambu Studio's recommended range of zero point nine five to one point oh five, which is a reason to check the filament is dry, and the nozzle clean, before trusting it.

Question two. A P A Tower starts at a K of zero, and rises zero point oh oh two per millimetre. The corners look best at nine millimetres. What's the K value?

[pause 4]

Zero point oh oh two times nine: zero point oh one eight.

Question three. A max flow tower starts at five cubic millimetres a second, and rises zero point five per millimetre. The gloss changes, and the walls start to fail, at thirty millimetres. What's the measured limit, and what would you enter with a ten percent margin?

[pause 5]

Five, plus thirty times zero point five: twenty cubic millimetres a second, measured. With a ten percent margin, enter about eighteen.

Question four. A spool printed with Generic P L A, at twelve cubic millimetres a second, has its outer walls set to two hundred millimetres a second, zero point four two millimetres wide, and zero point two tall. How fast will they print?

[pause 5]

At two hundred millimetres a second, the wall would need zero point four two times zero point two times two hundred: sixteen point eight cubic millimetres a second, more than twelve. The slicer slows it to twelve over zero point oh eight four: about a hundred and forty-three millimetres a second.

Question five. Of temperature, maximum volumetric speed, pressure advance, flow ratio, and retraction, which does an eh one mini measure by itself?

[pause 3]

Only pressure advance, flow dynamics, with the eddy current sensor at the purge wiper. Automatic flow rate calibration is X one only; the rest come from the profile, or a manual test.

Question six. A retraction tower for P E T G strings badly at every height, even at the longest retraction. What should you do next?

[pause 4]

Not more retraction. Bambu's advice for stringing that persists at the top of the tower is to dry the filament, and check the nozzle is installed without leaks. Then run the test again.

## Quick recap.

One automatic, four from the profile: the eh one mini measures pressure advance, flow dynamics, by itself, with a sensor in the toolhead. Temperature, maximum volumetric speed, flow ratio, and retraction come from the filament profile, until you test them.

The order: temperature, maximum volumetric speed, pressure advance, flow ratio, then retraction. Each test depends on the ones before it.

Volumetric speed: layer height, times line width, times speed. The slicer slows any feature that would exceed the profile's limit, so a conservative generic profile prints slowly. Enter a measured limit with a five to twenty percent margin.

Pressure advance: pressure in the nozzle lags the toolhead, so corners blob, and lines thin. The K value pushes ahead of speed changes; on a tower, K is the start, plus the height times the step.

Flow ratio: pick the smoothest top surface, never one with faint gaps. The new ratio is the old one, times a hundred plus the modifier, over a hundred.

And trust: calibrate with dry filament, a clean nozzle and extruder, and a washed plate, then save the result to that filament's profile.

[pause 1]

A calibrated filament removes one whole class of failure. For the ones that remain, next comes Troubleshooting Prints: Working Back From What a Failure Looks Like.

That's the end of Calibrating a Filament.
