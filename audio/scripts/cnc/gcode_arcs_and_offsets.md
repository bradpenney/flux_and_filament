---
title: "G-code Arcs, Modes and Offsets: What the Machine Remembers"
source: src/content/cnc/gcode_arcs_and_offsets.md
---

Flux and Filament. C N C, Reading G-code. Article two: G-code Arcs, Modes and Offsets. What the Machine Remembers.

[pause 1]

Most of a G-code file is coordinates, and a coordinate on its own means nothing. X ten could be ten millimetres from work zero, ten millimetres further along from where the bit is now, or ten inches. What it means depends on things the controller remembers from earlier lines: the modes it's in, and the offsets that say where zero is. Arcs add one more thing to remember: a centre that has to agree with both ends. The facts here come from G R B L version one point one's wiki and source code, and from the Linux C N C G-code reference, which G R B L follows.

Three ideas cover it.

First, an arc is two ends and a centre. G two and G three give the end point, and the centre's offset from the start; the controller checks that both ends lie on the same circle.

Second, modes persist. Units, absolute or incremental distances, the plane: each stays set until something changes it, and the dollar G command shows them all.

And third, offsets stack. The work position is the machine position, minus the work offset, minus any G ninety-two offset, minus any tool length offset. The dollar hash command shows them all.

## Idea one: an arc is two ends and a centre.

G two cuts a clockwise arc, and G three a counterclockwise one, at the current feed rate. The direction is as seen from the positive end of the axis the arc turns around. In the usual X Y plane, G seventeen, that's looking down from above.

The common way to write one is centre format: the end point, plus I and J, the X and Y distances from the start to the centre. Here's a semicircle. Start with a rapid to X zero, Y zero. Then G two, X twenty, Y zero, I ten, J zero, at a feed of six hundred. The arc ends at X twenty, Y zero. The centre is the start plus I ten, J zero, so it's at X ten, Y zero: ten millimetres from each end. Clockwise from the left end runs over the top, through X ten, Y ten.

Centre format says the same circle twice: the centre fixes a radius to the start, and another to the end. They have to agree. Type the same line with I nine, and the centre moves to X nine: the start is nine millimetres from it, and the end eleven, two circles that don't meet. G R B L's source rejects such a line with error thirty-three, "Motion command target is invalid", if the two radii differ by more than half a millimetre, or by more than both five thousandths of a millimetre, and a tenth of a percent of the radius. That tolerance exists for rounding, which is why the Linux C N C reference asks for at least three decimal places in millimetres, and four in inches.

The other way to write an arc is radius format: the end point and R, the radius. A positive R means an arc of less than a hundred and eighty degrees, a negative one more. The Linux C N C reference warns against it for arcs near a hundred and eighty or three hundred and sixty degrees, because a small change in the end point moves the centre a long way: a one percent error in the end of a semicircle moved its midpoint by seven percent. A full circle can't be written in radius format at all, since its end is its start. In centre format, it's the end point equal to the start. Linux C N C also accepts a full circle with the end point left out, but G R B L wants at least one end-point word in the plane; leaving it out is its error thirty-two.

Add a Z word to an arc, and Z moves while the arc turns, cutting a helix. That's how the helical ramp entry from CAM Basics gets into wood.

## Idea two: modes persist.

A mode is a setting that stays in force for every following line, until another word of the same kind replaces it. G R B L groups them into modal groups, and only one member of a group can be active at once. Its dollar G command prints the active set.

The power-up defaults are: G zero motion; the G fifty-four work coordinates; the X Y plane, G seventeen; millimetres, G twenty-one; absolute distances, G ninety; feed per minute, G ninety-four; the spindle off, M five; and coolant off, M nine. Three of these groups change the meaning of every coordinate.

G twenty and G twenty-one: inches or millimetres. A file written in inches that doesn't say G twenty runs as millimetres, every move twenty-five point four times too short.

G ninety and G ninety-one: absolute or incremental. Under G ninety, X ten is a position; under G ninety-one, it's a distance from wherever the bit is. With the bit at X thirty, G one X ten under absolute mode moves the bit to X ten, twenty millimetres to the left. Under incremental mode, the same line moves it ten millimetres to the right, to X forty. The line is the same; the mode left over from earlier decides where it goes.

And G seventeen, eighteen, and nineteen: which plane arcs lie in, and so whether I and J, or another pair, locate the centre.

Modes outlive the file that set them. The probing routine in Probing and Tool Changes uses G ninety-one with G thirty-eight point two, Z minus twenty, so that its move is "at most twenty millimetres down from here". If nothing sets G ninety afterwards, the controller stays incremental. A file that sets its own modes at the top, as CAM output does, puts things right; a line typed by hand into the console doesn't. The Linux C N C reference recommends the same habit for every file: state the units and the plane in its first lines, and don't rely on what came before.

## Idea three: offsets stack.

The controller knows the bit's position in machine coordinates, measured from the home position. Every coordinate in a file is a work position, and G R B L's source states how one becomes the other: the work position equals the machine position, minus the work offset, minus the G ninety-two offset, minus the tool length offset.

The work offset is the active one of G fifty-four to G fifty-nine. The tool length offset is G forty-three point one, from Probing and Tool Changes. The G ninety-two offset is the odd one out.

## Two ways to set a work offset.

G ten writes a work offset from G-code, and its L word says how.

G ten, L two, P one, X one hundred, sets G fifty-four's X origin to machine X one hundred, directly. The value is a machine coordinate, and the bit doesn't have to be anywhere in particular.

G ten, L twenty, P one, X zero, sets G fifty-four's X origin so that wherever the bit is now becomes work X zero. This is the "zero here" a touch plate or a button wants.

P one to P six choose G fifty-four to G fifty-nine. Neither switches to that system; G fifty-five and the rest still have to be selected. G R B L stores the six work offsets in its permanent memory, so they survive a reset and a power-off.

## G ninety-two: an offset on top of the offsets.

G ninety-two, X zero, also makes the current position read X zero, but it doesn't touch G fifty-four. It adds a separate offset that shifts every coordinate system at once, G fifty-four to G fifty-nine alike.

Picture the bit at machine X one fifty, with a G fifty-four offset of a hundred: work X reads fifty. After G ninety-two X zero at the same spot, the G fifty-four offset of a hundred, plus a G ninety-two offset of fifty, fill the whole distance, so work X reads zero, although the G fifty-four offset never changed. G ninety-two zeroes the reading without changing G fifty-four.

That makes it easy to lose track of. G R B L's wiki lists G ninety-two among the parameters it does not keep: a reset or power cycle clears it, along with the tool length offset, and the last probe result. Linux C N C does the opposite, and keeps a G ninety-two offset for the next program. Either way, a G ninety-two you forgot about moves every cut. G ninety-two point one clears it. For setting work zero, G ten L twenty does the same job, in a way that stays put, and shows up where you expect it.

## Seeing them all.

G R B L's dollar hash command prints every stored offset, in machine coordinates: the six work offsets, G fifty-four through G fifty-nine; the G twenty-eight and G thirty positions; the G ninety-two offset; the tool length offset, labelled T L O; and P R B, the last probe's position.

A non-zero G ninety-two line, or tool length offset, explains a work position that doesn't add up. The probe line ends with a colon and a zero or a one; a zero says the probe didn't succeed. And know, before running it, that dollar R S T equals hash erases every stored work offset, and the G twenty-eight and G thirty positions, at once.

## Where you might have seen this.

Type dollar G, or dollar hash, into a sender's console, such as Universal G-code Sender's, and those bracketed lines are the reply. The same three ideas run a 3D printer: a printer's G-code uses G ninety and G ninety-one the same way, and a slicer's file sets the modes it needs in its first lines.

## Safety: know the state before you move.

Every surprise in this article is a coordinate that means something different from what you expected, and on a router, that can end with a bit driven into a clamp, or the spoilboard. Before running a file or typing a move, check the state: dollar G for the modes, dollar hash for the offsets, and the work position against the bit's real position. A file that begins with G twenty-one, G ninety, G seventeen, and selects its work coordinates, protects itself. A move typed by hand gets no such protection, so read the line twice before pressing Enter.

## Practice.

Four questions on arcs, modes, and offsets. Try each one before the answer.

Question one. The bit is at X five, Y five. What does G two, X fifteen, Y fifteen, I ten, J zero cut, and what would G three, with the same words, cut instead?

[pause 7]

The centre is the start plus I and J: X fifteen, Y five. The start is ten millimetres straight left of it, and the end ten millimetres straight above, so the radii agree, and the arc is valid. Clockwise from the left of the centre goes up and over to the top: a quarter circle. G three runs counterclockwise from the same start, down and round through the bottom and right side, to the same end: three quarters of the circle.

Question two. An arc of radius ten millimetres ends at X twenty point three, when it should end at X twenty, with the centre unchanged. Does G R B L accept it?

[pause 5]

The end's radius is ten point three millimetres, against ten at the start: a difference of zero point three millimetres. That's under half a millimetre, but over five thousandths of a millimetre, and over a tenth of a percent of the radius, a hundredth of a millimetre. So G R B L rejects it, with error thirty-three.

Question three. After probing Z with G ninety-one, G thirty-eight point two, Z minus twenty, and then G ten, L twenty, P one, Z fifteen, you type G zero, Z five, to lift the bit five millimetres above the stock. What happens?

[pause 5]

The probe left the controller in G ninety-one, incremental, so G zero Z five moves the bit up five millimetres from where it is, to work Z twenty, not to Z five. Here that's harmless, but G zero Z minus five would plunge. Send G ninety first, or check dollar G.

Question four. Yesterday you zeroed X with G ninety-two, X zero, then reset the controller before today's job. Today the job starts fifty millimetres from where you set zero. What happened, and what should you use instead?

[pause 5]

G R B L doesn't keep G ninety-two through a reset, so yesterday's zero vanished, and the job ran from the G fifty-four offset alone, which was fifty millimetres away. Set work zero with G ten, L twenty, P one, X zero, or your sender's zero button, if it writes the work offset, which G R B L stores permanently.

## Quick recap.

G two and G three: clockwise and counterclockwise, seen from the positive end of the arc's axis. In G seventeen, from above.

Centre format: the end point, plus I and J, the offset from the start to the centre. It's the preferred form.

Error thirty-three: the start and end radii differ by over half a millimetre, or over both five thousandths of a millimetre and a tenth of a percent of the radius.

Radius format: R positive under a hundred and eighty degrees, negative over. Poor near a hundred and eighty and three hundred and sixty degrees, and never a full circle.

Modes persist until replaced. At power-up: G zero, G fifty-four, G seventeen, G twenty-one, G ninety, G ninety-four, and the spindle and coolant off. Dollar G shows them.

Offsets: work equals machine, minus the work offset, minus G ninety-two, minus the tool length. Dollar hash shows them.

G ten L two versus L twenty: L two sets the offset to a machine coordinate; L twenty makes the current position a given work value.

And G ninety-two shifts every system at once, and G R B L clears it at reset. G ninety-two point one clears it too. Prefer G ten L twenty.

[pause 1]

That completes Reading G-code. The F and S words in a file decide how the bit meets the wood. Next comes Materials and Cutting, starting with Router Bits: Choosing the Cutter for the Cut.

That's the end of G-code Arcs, Modes and Offsets.
