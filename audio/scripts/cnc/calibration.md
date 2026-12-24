---
title: "Calibration: Making a Millimetre Mean a Millimetre"
source: src/content/cnc/calibration.md
---

Flux and Filament. C N C, Calibration. Article one: Calibration. Making a Millimetre Mean a Millimetre.

[pause 1]

A job meant to move the bit a hundred millimetres along X moves it ninety-nine point two. The G-code is right, the CAM offsets are right, and the bit is the right size, but every part comes out eight tenths of a percent small. The cause is a single number stored in the controller: how many motor steps G R B L believes make one millimetre.

G R B L has no way to notice. A stepper motor reports nothing back: the controller only counts the steps it sends. So every distance the machine moves is a count of steps, multiplied by a setting, and that's the spine of this article. Calibration is making the settings true: first the steps per millimetre that turn coordinates into motion, then the speed and travel limits that keep that motion inside what the machine can do.

## Idea one: the settings live in the controller.

Before changing any setting, it helps to know where they're kept. G R B L stores its configuration in the controller's own permanent memory, EEPROM, electrically erasable programmable read-only memory, which keeps its contents with the power off, as a numbered list of dollar settings. In the sender's console:

Dollar dollar prints every setting with its current value, such as dollar one hundred equals forty.

And dollar one hundred equals forty point three two changes one. G R B L answers "ok", and keeps the value until it's changed again.

Two habits come with that. First, copy the dollar dollar output somewhere safe before changing anything: it's the machine's whole configuration in one block of text, and the only record of what worked. Second, G R B L's documentation warns that some settings, the steps per millimetre among them, need a soft reset before they're fully loaded, and that a move sent before then could go to the wrong coordinates. Change, reset, then move.

The settings this article uses come in groups. Dollar one hundred, one oh one, and one oh two: steps per millimetre for X, Y, and Z. Dollar one ten, one eleven, and one twelve: the maximum rate for each axis, in millimetres a minute, which is also the G zero rapid speed. Dollar one twenty, one twenty-one, and one twenty-two: acceleration for each axis, in millimetres a second squared. Dollar one thirty, one thirty-one, and one thirty-two: the maximum travel for each axis, in millimetres. And dollar twenty, twenty-one, and twenty-two: soft limits, hard limits, and homing, each on or off.

## Idea two: steps per millimetre comes from the drive.

With the settings located, the first one to get right is the one every distance depends on. G R B L's documentation gives the calculation: steps per millimetre equals steps per revolution, times microsteps, divided by millimetres per revolution. Each term is a fact about the machine's hardware.

Steps per revolution is the motor's: the common hybrid stepper turns one point eight degrees a step, two hundred steps a revolution.

Microsteps is the driver's. A stepper driver can split each full step into smaller ones, typically one, two, four, eight, or sixteen, by sharing current between the motor's coils, so the motor moves more smoothly. G R B L's documentation notes that high microstep values can reduce the motor's torque, and advises the lowest that gives the resolution you need.

And millimetres per revolution is the drive's: how far the axis moves when the motor turns once. For a toothed belt, that's the number of teeth on the pulley, times the distance between the belt's teeth. For a lead screw, it's the screw's lead: the distance the nut travels in one turn.

Two example drives show it, not any one machine's figures. Take one stepper motor, at one thousand six hundred microsteps a turn. On a twenty-tooth pulley, with teeth two millimetres apart, the belt moves forty millimetres a turn: forty steps per millimetre. On a lead screw with an eight millimetre lead, the nut moves eight millimetres a turn: two hundred steps per millimetre. At the same motor speed, the screw moves its axis a fifth as fast, in steps a fifth the size. Your machine's own values come from its maker, or from counting its pulley teeth, and reading its screw's lead.

## Idea three: measure, then correct.

A computed value is only as good as the assumptions behind it, so the next step is checking it against a ruler. The test is a long, measured move.

One: home the machine, and with the spindle off, jog the bit to just above a steel rule laid along the axis, lined up with a mark.

Two: in the console, send a relative move: G ninety-one, G one, X two hundred, F one thousand. G ninety-one makes the coordinates relative to where the bit is; send G ninety afterwards, to return to absolute.

And three: read where the bit stopped. The longer the move, the smaller a reading error of half a millimetre is compared with it.

If the machine moved a different distance than it was told, scale the setting by the ratio: the new steps per millimetre equals the current value, times the commanded distance, divided by the measured distance.

For the opening example, with X at forty steps per millimetre, a hundred millimetre command that measured ninety-nine point two gives forty, times a hundred, over ninety-nine point two: forty point three two. Send dollar one hundred equals forty point three two, soft-reset, and measure again.

The size of the error says what kind of problem it is. A fraction of a percent is a fine correction. An error of exactly half, or double, means the microstep setting on the driver doesn't match the number used in the formula. And a move that comes up short by different amounts each time isn't a calibration problem at all: something is slipping, such as a loose pulley on its motor shaft, or the motor is skipping steps, and no setting will fix it.

## Idea four: how fast, and how hard.

Distances true, the next two settings decide how quickly the machine may move. Maximum rate caps each axis's speed, and it's also the speed of every G zero rapid. Acceleration sets how quickly an axis gets up to speed. Set either too high, and the motor stalls partway through a move: it loses steps silently, and the position G R B L believes in is wrong from then on.

G R B L's documentation gives the method for both. Test one axis at a time with a long move, such as G zero, X fifty, raising the setting a little each time until the motor stalls. It makes a noise, but the documentation says this won't hurt the motors. Then set the value ten to twenty percent below the stall point, to allow for wear, friction, and the weight of what the machine carries. The documentation also recommends dry-running some real G-code afterwards, because the axes load each other differently when they move together.

## Idea five: where the machine is allowed to go.

The last group of settings keeps motion inside the machine. G R B L offers two kinds of limit, and they behave very differently when something asks for too much. A soft limit refuses the move in advance; a hard limit stops it after it has gone too far.

Soft limits check each new move against the maximum travel settings before it runs. A move that would leave the machine's space is caught: G R B L holds, stops the spindle, and raises an alarm, and because nothing stopped abruptly, the position is kept. Soft limits only work with homing on, since G R B L has to know where it is, and with the travel settings matching the real machine.

Hard limits use the limit switches. When one closes, G R B L halts all motion immediately, and goes into alarm. The stop is so sudden that steps have likely been lost, so it's a last-resort safety net, and the way out is homing again.

With both on, soft limits catch a bad file before it moves, and hard limits catch anything that gets past them, such as a stalled axis whose real position has drifted from G R B L's count.

## Where you might have seen this.

A kitchen scale often has a calibration mode: put on a known weight, tell the scale what it is, and it corrects its own conversion factor. Steps per millimetre is the same idea. G R B L's conversion from steps to distance is only a stored number, and a known distance, measured with a steel rule, is the reference weight.

## Safety: test moves are still moves.

Calibration means moving the machine on purpose, often at its limits, with your attention on a ruler instead of the gantry.

Calibrate with the spindle off, and the bed clear. Do every test move with the spindle off, no bit in the stock, and hands clear of the gantry's path. Raise Z before testing X and Y. After changing the steps per millimetre, soft-reset before sending any move, as G R B L's documentation advises, so the machine doesn't move on a half-loaded setting.

## Practice.

Four quick questions. Try each one before the answer.

Question one. A belt axis has a two hundred step motor, a driver set to sixteen microsteps, and a twenty-tooth pulley, on a belt with teeth two millimetres apart. What should its steps per millimetre be?

[pause 6]

Millimetres per revolution: twenty times two, forty millimetres. Steps per revolution: two hundred times sixteen, three thousand two hundred. So the steps per millimetre are three thousand two hundred over forty: eighty. Twice the eight-microstep value, because each full step is split twice as finely.

Question two. Y is set to eighty. You command a two hundred millimetre move, and measure two hundred and one. What's the new value?

[pause 5]

Eighty, times two hundred, over two hundred and one: about seventy-nine point six. The axis went too far, so it needs fewer steps per millimetre. Send dollar one oh one equals seventy-nine point six, soft-reset, and repeat the two hundred millimetre test to confirm.

Question three. After replacing a stepper driver, every X move goes exactly half the commanded distance. What's the likely cause, and is a calibration correction the right fix?

[pause 5]

The new driver is set to twice the microsteps of the old one, sixteen instead of eight, say, so each step sent moves the axis half as far. You could double the setting, but the cleaner fix is to set the driver's microstepping back to what the value was computed for. An error of exactly a factor of two is a configuration mismatch, not a calibration error.

Question four. A G-code file has a move to X nine hundred, on a machine whose X travel is seven hundred and fifty millimetres. What happens with soft limits on, and what happens with only hard limits on?

[pause 5]

With soft limits on, G R B L compares X nine hundred with the maximum travel before the move runs, refuses it, raises an alarm, and keeps its position. Nothing hits the end of the axis. With hard limits only, the move starts, the carriage runs to the end of travel and trips the limit switch, and G R B L halts at once, and alarms. Steps have likely been lost, so the machine has to be homed again before anything else.

## Quick recap.

Where settings live: in the controller's permanent memory. Dollar dollar lists them, and a dollar number, equals, and a value sets one. Back up the list first, and soft-reset after changing steps per millimetre.

Steps per millimetre: steps per revolution, times microsteps, over millimetres per revolution. That's pulley teeth times tooth spacing for a belt, and the lead for a screw.

Measure and correct: command a long move, measure it, and scale: the new value is the current one, times commanded, over measured. A factor of two is a microstep mismatch; an error that varies is slipping or stalling.

Rate and acceleration: raise until the motor stalls, then set ten to twenty percent below, and dry-run real G-code after.

And limits: soft limits refuse a move past the maximum travel, and keep the position; they need homing. Hard limits stop dead on a switch, and the position is likely lost.

[pause 1]

That completes Calibration. With the machine calibrated, everything in the section can go into one job. Next comes A First Project: A V-Carved Name Sign From Drawing to Finished Part.

That's the end of Calibration.
