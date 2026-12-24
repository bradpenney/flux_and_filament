---
title: "Router Bits: Choosing the Cutter for the Cut"
source: src/content/cnc/router_bits.md
---

Flux and Filament. C N C, Materials and Cutting. Article one: Router Bits. Choosing the Cutter for the Cut.

[pause 1]

A C N C router never touches the stock: the bit does. Two bits of the same diameter, in the same machine, running the same G-code, can leave one board with a crisp top edge, and another with a fringe of torn fibres, because the spiral around each bit points a different way. The shape of the bit's tip decides something else again: whether the bottom of a cut comes out flat, rounded, or as a sharp V.

So a bit has two jobs, and this article takes them in order. First, its flutes decide where the chips go, and with them, which face of the cut stays clean. Second, its tip decides the shape the cut leaves behind. A short section on holding the bit in the collet follows, because a well-chosen bit still cuts badly when it bends.

## Idea one: a bit is a spiral that lifts or presses.

Before the spiral directions make sense, the parts of a bit need names. Seen from the side, a router bit has two sections.

The shank, the smooth cylinder at the top, is what the router grips. Its diameter has to match the collet: the slotted sleeve inside the router's nose that squeezes the shank when its nut is tightened.

The flutes are the spiral grooves cut into the lower part. Each flute has a sharp cutting edge along one side; the groove itself is the channel that carries chips away. Most bits for a hobby router have one, two, or three flutes.

A definition. A flute is one helical groove running up a cutter, with a cutting edge along it. "Flute" and "tooth" are often used interchangeably, because almost every cutter has one cutting edge per flute. More flutes means more cutting edges taking a share of each revolution, and less room in each groove for chips.

Because the flutes are helical, each cutting edge slices into the wood gradually, instead of striking along its whole length at once, which runs smoother and quieter than a straight-fluted bit. The helix also acts like a screw conveyor. Which way it carries the chips depends on which way it winds, and that's the difference between the three spiral types.

Upcut. The helix lifts chips up and out of the cut, the way a twist drill brings shavings up out of a hole. Clearing chips is its strength. The same upward pull lifts wood fibres at the top surface, so the top edge can come out fuzzy or torn, especially on veneered plywood.

Downcut. The helix winds the other way, and pushes fibres and chips down into the cut. The top edge comes out crisp, and the downward push helps keep small parts from lifting. The cost is that chips pack into the groove below the bit, instead of leaving it, so a downcut suits shallow cuts better than deep slots.

And compression: upcut flutes at the tip, and downcut flutes above them. The two halves push fibres toward the middle of the board's thickness, so both faces of a through-cut stay clean. It only works once the cut is deep enough to engage the downcut section. A shallow first pass touches only the upcut tip, and the bit behaves like an upcut.

The helix is a conveyor: it decides where the chips go, and which face of the cut keeps its fibres.

Choosing between them starts with one question: which face of this part will anyone look at? For a sign carved into the top of a board, a downcut keeps the lettering's edges crisp. For a deep pocket, where the chips have nowhere to go but up, an upcut clears them. For a part cut out of plywood with both faces on show, a compression bit, with a first pass deep enough to reach its downcut flutes.

Flute count is the second choice. More flutes take smaller bites each, and can leave a finer finish, but each groove has less room for chips. Two flutes is the usual balance in wood. How the number of flutes changes the right feed rate is a calculation of its own, covered in Feeds and Speeds.

## Idea two: the tip is the shape of the cut.

The flutes deal with chips; the end of the bit is what the bottom of the cut looks like, because a router can only leave a surface shaped like its own tip. Three tips cover most hobby work.

A flat end, also called a square end mill: a flat bottom with sharp corners. It cuts flat-bottomed pockets, square-shouldered slots, and straight walls when cutting a part out.

A ball nose: a hemispherical tip. Swept back and forth in closely spaced passes, it carves smoothly curved three-dimensional surfaces, the way moulds and relief carvings are made. Each pass leaves a shallow scallop between itself and the next, and closer passes leave smaller scallops.

And a V-bit: a cone, sold by its included angle; sixty and ninety degrees are common. It cuts V-shaped grooves for lettering, chamfers along an edge, and V-carving, where the machine varies the depth to make a groove wider or narrower.

The V-bit is the one that surprises people, because its width isn't fixed. A cone cut deeper leaves a wider groove, so the depth you choose is also the line width you get. The width is two, times the depth, times the tangent of half the angle.

A ninety degree bit has a half-angle of forty-five degrees, and the tangent of forty-five is one, so its groove is exactly twice as wide as it is deep: two millimetres deep makes a four millimetre line. A sixty degree bit makes a narrower line at the same depth: two point three one millimetres at two millimetres deep. A V-bit's depth and its line width are the same setting.

That's also why Z zero matters more with a V-bit than with any other. Set Z zero half a millimetre too high on a ninety degree bit, and every line in a sign comes out a millimetre narrower than designed.

## Idea three: a bit that bends cuts badly.

With the right flutes and the right tip chosen, the last thing between the bit and a clean cut is how it's held. A bit sticking out of the collet is a cantilever, a beam fixed at one end and loaded at the other, and the side force of cutting bends it. Beam theory gives the tip's deflection under a side load as proportional to the cube of the length, and inversely proportional to the fourth power of the diameter. Double the stick-out, and the bit bends eight times as far; halve the diameter, and it bends sixteen times as far.

A bit that bends cuts a wall that wanders, chatters, vibrating against the cut and leaving ripples, and snaps sooner. The habits that follow from the beam formula:

Use the shortest stick-out that reaches the depth. The DeWalt D W P six eleven manual says to insert the shank as far as it will go, then pull it out about a sixteenth of an inch before tightening, so the shank isn't bottomed against the collet's end.

Use the largest diameter the job allows. An eighth-inch bit is often needed for fine detail, but it's sixteen times as flexible as a quarter-inch bit at the same stick-out, so it needs gentler cuts.

Match the shank to the collet. The router's manual specifies quarter-inch shanks for its standard collet; an eighth-inch bit needs a collet made for eighth-inch shanks, never a smaller bit wedged into a larger collet.

And tighten only with a bit in place. The same manual warns that tightening the collet nut without a bit can damage the collet.

## Where you might have seen this.

A twist drill is an upcut spiral: the shavings climb out of the hole along the flutes, which is why a drill clears its own hole. And anyone who has cut plywood with a handsaw has seen the fibres tear on the side where the teeth exit. A spiral bit tears fibres the same way, on the face its helix pulls them toward.

## Safety: the bit is the fastest thing in the shop.

A router bit turns at tens of thousands of revolutions a minute: the D W P six eleven's dial runs from about sixteen thousand to twenty-seven thousand R P M.

A bit must be rated for the router's speed. Freud's C N C guidance warns that router bits run faster than their rated speed can break, and fly apart. Check that a bit's maximum speed is at least the router's top speed; this router's manual asks for bits rated for at least twenty-seven thousand R P M. And never use a bit larger than the router allows: one and three-eighths inches for this one.

Carbide is hard and brittle, so a bit that snaps leaves in pieces, rather than bending. Wear eye protection whenever the spindle turns, and unplug the router before changing a bit.

## Practice.

Four quick questions. Try each one before the answer.

Question one. You're carving lettering three millimetres deep into the top of a pine board, and the edges of the letters need to stay crisp. Upcut, downcut, or compression, and why?

[pause 5]

Downcut. Only the top face matters here, and a downcut pushes fibres down into the cut, so the edges of the letters stay crisp. The cut is shallow, so its weakness, chips packing into the groove, doesn't have much depth to pack into. An upcut would lift the fibres at exactly the edge you care about, and a compression bit would act as an upcut, since a three millimetre cut barely reaches past its upcut tip.

Question two. A part cut out of twelve millimetre plywood with a compression bit comes out with a clean bottom face, but a fuzzy top edge. The toolpath cut it in four passes of three millimetres each. What went wrong?

[pause 5]

The first pass, the one that cuts the top face, was only three millimetres deep, so it engaged only the bit's upcut tip. For that pass, the compression bit behaved like an upcut, and lifted the top fibres. The fix is a first pass deep enough to reach the downcut flutes, so check the bit's upcut length, and the top face is always cut by the downcut section.

Question three. You want a three millimetre wide V-groove. How deep do you cut with a ninety degree bit, and how deep with a sixty degree bit?

[pause 6]

Rearrange the formula: the depth is the width, divided by two times the tangent of half the angle. For ninety degrees, the tangent of forty-five is one, so the depth is three over two: one and a half millimetres. For sixty degrees, the tangent of thirty is about zero point five seven seven, so the depth is three over one point one five five: about two point six millimetres. The narrower bit has to go deeper for the same line width.

Question four. A quarter-inch bit sticks thirty millimetres out of the collet, and chatters along a wall. You push it in until only twenty millimetres sticks out. Roughly how much less does it bend under the same side force?

[pause 5]

Deflection goes as the cube of the stick-out, so the ratio is two thirds, cubed: eight twenty-sevenths, about zero point three. The bit bends about thirty percent as far, less than a third, from shortening it by a third. That's why the shortest stick-out that reaches the depth is the first thing to try against chatter.

## Quick recap.

Upcut: lifts chips out, clears deep cuts well, and can fuzz the top edge.

Downcut: pushes fibres and chips down, for a crisp top edge, and holds small parts down. It packs chips, so it's best for shallow cuts.

Compression: an upcut tip and a downcut body. Both faces come out clean, once the first pass reaches the downcut flutes.

Tips: flat for flat bottoms and walls, ball nose for curved three-dimensional surfaces, and a V-bit for grooves whose width is set by depth.

And holding it: deflection goes as the stick-out cubed, and the diameter to the fourth. Use the shortest stick-out, the largest diameter, and a shank matched to the collet.

[pause 1]

A bit cuts cleanly only at the right combination of spindle speed and feed rate. Next comes Feeds and Speeds: Chip Load and the Numbers Behind a Clean Cut.

That's the end of Router Bits.
