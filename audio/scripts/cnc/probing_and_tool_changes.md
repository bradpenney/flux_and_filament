---
title: "Probing and Tool Changes: Finding Z Again for Every Bit"
source: src/content/cnc/probing_and_tool_changes.md
---

Flux and Filament. C N C, Machine Control. Article three: Probing and Tool Changes. Finding Z Again for Every Bit.

[pause 1]

A sign takes two bits: a quarter-inch bit clears the background, then an eighth-inch bit cuts the fine detail. The first file runs perfectly. After the bit change, the second file cuts every line one point six millimetres deeper than it should, and the detail is ruined.

Nothing in the file was wrong. The work zero for Z was set by touching the first bit to the stock, and the second bit sits a different distance out of the collet. The controller has no way to know: the Z zero it holds is the position of one particular tip, clamped one particular way. That's the idea this article follows. Finding Z quickly and exactly, with a touch plate, makes it cheap to find it again, and finding it again is what a tool change on a hobby machine comes down to.

## Idea one: Z zero belongs to the bit, not the stock.

Before any probing, it helps to see why X and Y survive a bit change, and Z doesn't. Work zero is an offset from machine zero. For X and Y, that offset points at the spindle's centre line, and every bit turns on the same centre line, so the X and Y zero stay true, whatever bit is clamped.

Z is different. Its zero is set by bringing the bit's tip to the stock, so it records where the tip was. Clamp another bit, and its tip is somewhere else: a different length, or the same bit seated a little higher or lower in the collet. The DeWalt router's rule is to insert a bit fully, then back it out a sixteenth of an inch, one point six millimetres. Do that a little differently with the second bit, and the tip moves by as much. Any difference in how far the tip sticks out becomes the same error in every depth.

So the rule for a bit change is short: keep X and Y, find Z again.

## Idea two: a touch plate closes a circuit.

Finding Z by eye, by lowering the bit until it just grips a sheet of paper, works, but varies from one try to the next. A touch plate turns the same job into a measurement. It's a flat metal block of known thickness, with a wire to the controller's probe input, plus a second wire ending in a clip that goes on the bit. Lay the plate on the stock, and lower the bit onto it: when the tip touches the plate, the circuit closes, and the controller sees the probe input trip.

G R B L's documentation describes the input: the probe pin is held high by a resistor inside the controller, and G R B L reads the probe as triggered when the pin is pulled low. The plate and clip do the pulling when they touch. Before trusting a plate, test it: with the clip on the bit, touch the plate to the clip by hand, and watch the sender. G R B L's status report lists triggered inputs, and a P there is the probe.

## Idea three: G thirty-eight point two, and setting Z from the plate.

With a working plate, the G-code to use it is a probing move. G thirty-eight point two moves toward a target at the current feed rate, and stops when the probe trips. G R B L supports all four of the probing variants that the Linux C N C G-code reference defines. G thirty-eight point two is the one that raises an error if anything goes wrong.

If the probe is already triggered when the move starts, G R B L raises alarm four, without moving. The clip resting on the plate does this.

And if the move reaches its target without touching, G R B L raises alarm five. The plate wasn't under the bit, or the bit started too high.

Once the bit has touched, the tip sits exactly one plate thickness above the stock. That's the fact the last step uses. G ten, L twenty sets a work coordinate so that the current position becomes a given value, and P one selects G fifty-four. So for a fifteen millimetre plate, by hand in the sender's console, three lines.

First: G ninety-one, G thirty-eight point two, Z minus twenty, F one hundred. Move down at most twenty millimetres, and stop on contact.

Second: G ten, L twenty, P one, Z fifteen. The tip is fifteen millimetres above the stock, so call this Z fifteen.

And third: G ninety, G zero, Z twenty-five. Back to absolute, and lift clear.

The first line uses G ninety-one, relative distances, so Z minus twenty means at most twenty millimetres down from wherever the bit starts. After the second line, Z zero is the top of the stock: exactly where the first bit's zero should have been.

U G S Platform's probe module does the same thing with buttons, and a little more carefully. Its Z probe touches at a fast feed, backs off, touches again at a slow feed, and sets Z from that second, slow contact. It asks for two numbers: the plate thickness, and the probe distance, how far down it will search. Both matter.

The thickness is the zero. Measure the plate with calipers, instead of trusting a printed number. If the plate is really fifteen point four millimetres, and the sender is told fifteen, Z zero lands four tenths of a millimetre above the stock, and every cut is four tenths shallow.

And the distance is the safety margin. Start the bit a few millimetres above the plate, and keep the search short. If the plate isn't under the bit, the bit keeps going until the distance runs out, and wood doesn't trip a probe.

## Idea four: one file per bit.

Z found reliably, the last piece is the job itself. In G-code, a tool change is M six, but G R B L doesn't support it: its source code lists tool changes among what it leaves out, and a line with M six comes back as error twenty, an unsupported command. FreeCAD's G R B L post-processor knows this, and by default writes the tool change as a comment, not as M six.

So the dependable way to run a multi-bit job on G R B L is to make each bit its own file. In FreeCAD, the Job's Order Output By setting can be set to Tool, and its Split Output setting writes a separate G-code file for each part of that order, so each file holds one bit's operations. Then, at the machine:

One: run the first bit's file.

Two: raise Z well clear, and stop the spindle at its own switch.

Three: change the bit. Don't touch X or Y: their zero is still right.

Four: probe Z again with the plate, then remove the clip.

And five: run the second bit's file.

Re-homing between files is fine if it's needed, since homing restores machine zero, and the work offset survives it. What must never happen is zeroing X and Y again for the second bit: the two files share one origin, and moving it shifts the detail away from the background.

G R B L also supports G forty-three point one, a tool length offset that shifts Z for the current tool, without changing the work zero. The probe-and-reset routine above reaches the same result with less to keep track of, which is why a sender's probe button is the common hobby route.

## Where you might have seen this.

A 3D printer faces the same problem from the other side. Before every print, the Bambu Lab eh one mini measures the height of its build plate at a series of points, because its first layer depends on the nozzle's height, to a tenth of a millimetre. The C N C router probes for the same reason: the controller knows where the motors are, but only a measurement tells it where the tip is.

## Safety: the clip comes off before the spindle starts.

Probing puts a wire on the bit, and a hand near it, so the order of steps matters.

Probe with the spindle off, and remove the clip. Probe only with the spindle switched off at the router, never just stopped by G-code. Keep hands away from the bit while it moves toward the plate. Before starting the next file, take the clip off the bit, and the plate off the stock: a clip still attached when the spindle starts will be wound up, and thrown.

## Practice.

Four questions on touch plates, probing, and changing bits. Try each one before the answer.

Question one. A touch plate measures nineteen point oh five millimetres with calipers. After a probing touch, what G ten L twenty line puts Z zero on the top of the stock, in G fifty-four?

[pause 4]

G ten, L twenty, P one, Z nineteen point oh five. At contact, the tip is one plate thickness above the stock, so calling the current position Z nineteen point oh five makes the stock's top Z zero. P one selects G fifty-four.

Question two. The sender is set to a plate thickness of twelve millimetres, but the plate is really twelve point seven. A pocket is meant to be five millimetres deep. How deep does it come out?

[pause 5]

At contact, the tip is really twelve point seven millimetres above the stock, but the sender calls that position Z twelve. So Z zero is seven tenths of a millimetre above the stock's top, and a move to Z minus five goes only four point three millimetres into the wood. The pocket comes out four point three millimetres deep: telling the sender a thinner plate than the real one makes every cut shallow by the difference.

Question three. You click the Z probe button, and G R B L raises alarm four, without the bit moving at all. What's the likely cause?

[pause 4]

The probe was already triggered when the cycle started. G R B L checks the input first, and the probing move refuses to start if it's tripped. Usually, the bit is already resting on the plate, or the clip is touching the plate. Lift the bit a few millimetres clear, and try again.

Question four. After the first bit's file finishes, you change bits. Which of X, Y, and Z zero do you set again, and why?

[pause 4]

Only Z. Every bit turns on the spindle's centre line, so the X and Y zero still point at the same place on the stock. The new bit's tip is at a different height, so Z is probed again. Zeroing X and Y again would move the second file's origin away from the first's.

## Quick recap.

Z zero belongs to the bit: it records where one tip was, clamped one way. X and Y follow the spindle's centre line, so they survive a bit change.

The touch plate: a plate of known thickness, and a clip on the bit. Touching closes the circuit, and trips G R B L's probe input. Test it by touching the plate to the clip, and watching the status report.

G thirty-eight point two moves until the probe trips: alarm four if it's already tripped, and alarm five if it never touches. G ten, L twenty, P one, Z, and the plate thickness, then makes the stock's top Z zero.

The two settings: the plate thickness, measured with calipers, is the zero; the probe distance, kept short, is the safety margin.

And tool changes: G R B L doesn't support M six. Split the job into one file per bit, keep X and Y, and probe Z again between files.

[pause 1]

That completes Machine Control. With Z found again for every bit, the machine's accuracy rests on its settings. Next comes Calibration: Making a Millimetre Mean a Millimetre.

That's the end of Probing and Tool Changes.
