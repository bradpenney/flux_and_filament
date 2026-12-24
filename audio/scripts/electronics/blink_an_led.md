---
title: "Blink an LED: Build and Run Your First Arduino Sketch"
source: src/content/electronics/blink_an_led.md
---

Flux and Filament. Electronics, Microcontrollers. Article three: Blink an L E D. Build and Run Your First Arduino Sketch.

[pause 1]

Blinking an L E D is the first thing nearly everyone builds on a microcontroller, and for a practical reason: one blinking light proves the entire chain works. The circuit is wired correctly, the board is talking to the computer, and the code you compiled is running on the chip. It's also the first time code you wrote makes something happen in the physical world.

It happens in two stages. First, you blink a light that's already on the board, with no wiring at all, to confirm the toolchain works: the software that turns your code into the chip's instructions, and copies them onto the board. Then you wire your own L E D on a breadboard, and blink that.

This is a hands-on article, with code and commands to type, so it's best followed with the page open. Here's the shape of it.

## What you'll need.

Everything here comes in any starter kit: an Arduino Uno, or a compatible board, and its U S B cable; a breadboard; one L E D, any colour; one two hundred and twenty ohm resistor, whose bands read red, red, brown, gold; and two jumper wires.

You'll also need the Arduino command-line tool installed, with the eh V R core added: the add-on that lets it build code for the Uno's chip, a member of Microchip's eh V R family. And you'll need your board's port, the connection the board shows up as on your computer, and its fully qualified board name, which tells the tool exactly which board it is. The Arduino C L I article covers both, and the one-time setup. This article assumes you can already compile, turning a sketch into the chip's instructions, and upload, copying them onto the board.

## Stage one: blink without wiring anything.

Every Arduino Uno has a small L E D already wired to pin thirteen, labelled with a capital L on the board. The code can reach it by the name "L E D built-in". Blinking it needs no breadboard and no resistor, which makes it the perfect first test. If it blinks, the board and toolchain work, and any later problem is in the wiring.

The sketch goes in a folder called Blink Test. In setup, it sets the built-in L E D as an output. In loop, it does four things: set the L E D high, so it's on; wait a thousand milliseconds, one second; set it low, so it's off; and wait another second.

The one new piece is delay. Delay one thousand pauses the program for a thousand milliseconds, one second, so each state lasts long enough to see. Without the pauses, the L E D would switch far too fast to notice. Each delay holds the pin where the line before it left it, for one second.

From inside the sketch folder, one command compiles and uploads, naming your board's port, and the Uno's board name. The article gives the exact line to type, and where to find the port on Linux, mac O S, and Windows.

Within a few seconds, the L L E D on the board should start blinking: one second on, one second off. That's the whole toolchain proven. If it doesn't, fix it here, where there's no wiring to blame.

## Stage two: blink your own L E D.

Now make it real, with an L E D you place yourself. The circuit is one output pin, a current-limiting resistor, one that sets how much current can flow, and an L E D to ground. Pin D three, through two hundred and twenty ohms, through the L E D, to ground: the output circuit from Digital Pins, now built for real.

Wire it on the breadboard in four steps.

First, put the L E D across the centre gap. The longer leg is the anode, the positive side, and goes toward the pin. The shorter leg, the cathode, goes toward ground. If the legs have been trimmed to the same length, look at the rim around the base of the L E D: it has a flat edge on the cathode side.

Second, connect the two hundred and twenty ohm resistor from the L E D's anode row to a separate row. It could go on either side of the L E D. In a single loop, the same current flows everywhere, so the resistor limits it wherever it sits.

Third, run a jumper from the Arduino's pin three to the resistor.

And fourth, run a jumper from the L E D's cathode to a ground pin on the Arduino.

An L E D always needs its resistor. Never wire the L E D straight from the pin to ground with no resistor. Without it, the L E D draws far too much current: it can burn out in an instant, and damage the pin driving it. One two hundred and twenty ohm resistor in the loop keeps both safe.

The code is the same as before, except that it drives pin three instead of the built-in L E D. It goes in a new folder, called Blink, since the folder and the sketch file must share a name. Upload it the same way, and your own L E D blinks in time. You're now running a circuit you designed and built, on code you wrote and flashed yourself.

## How to know it's working.

Three things confirm it.

The L E D blinks evenly: one second lit, and one second dark. That's the delay doing its job.

The brightness is clear and steady, neither painfully bright nor flickering. The two hundred and twenty ohm resistor is holding the current at about fourteen milliamps for a red L E D. A blue or white one, with its higher forward voltage, draws less: about eight.

And the onboard L L E D has stopped blinking. It's wired to pin thirteen, and the new sketch only drives pin three, so a dark L confirms the new code replaced the old.

## Troubleshooting.

When the L E D won't behave, the symptom usually points straight to the cause.

The L E D doesn't light at all. Most often, the L E D is in backwards. An L E D only conducts one way: the longer leg, the anode, must face the pin, and the shorter leg, the cathode, must face ground. Pull it out, flip it, and try again. At five volts with its resistor in place, a backwards L E D simply doesn't light. It does see the full five volts in reverse, which is the most a typical L E D is rated for, so it survives here, but wouldn't on a higher supply.

The upload fails before the L E D ever blinks. This is a toolchain problem, not a wiring one. Check the port, and on Linux, make sure you have permission to use the serial device: the entry Linux creates for the board's U S B connection. The Arduino C L I article covers both, including the dial-out group fix.

The L E D flares brightly, then dies. The resistor is missing, or bypassed. Too much current flowed through the L E D, and burned it out. Add a two hundred and twenty ohm resistor in the loop, and replace the L E D.

And nothing happens, but stage one worked. Your wiring and your code disagree about which pin. The jumper must run from the same pin number your code drives: pin three, in the example. Confirm the jumper is in pin three, and the code says three.

## Practice.

Three quick questions. Try each one before the answer.

Question one. You want the L E D to blink twice as fast: on and off every half-second. What do you change?

[pause 4]

Change both delays from a thousand to five hundred. The delay is in milliseconds, so five hundred is half a second. The L E D now spends half a second on and half a second off, blinking twice as fast.

Question two. How would you make the L E D flash a quick double-blink and then pause, on, off, on, off, then a longer rest, like a heartbeat?

[pause 5]

Inside loop, write two short on and off pairs, followed by a long delay. On, wait a hundred and fifty milliseconds; off, a hundred and fifty; on, a hundred and fifty; off, and then eight hundred. Because loop repeats forever, that pattern plays over and over: two quick blinks, then a rest.

Question three. Stage one used the built-in L E D on pin thirteen; stage two used pin three for the external one. Could you have used pin thirteen for the external L E D too?

[pause 4]

Yes. Pin thirteen is an ordinary output pin that also happens to be wired to the onboard L L E D. You can drive an external L E D from it just like pin three, and both L E Ds would blink together. Pin three was used only to keep the external circuit separate and clear.

## Quick recap.

Prove the toolchain first. Blink the built-in L E D with no wiring. If the onboard L blinks, your board and the command-line tool work, so any later problem is in your circuit.

The output circuit: pin, two hundred and twenty ohm resistor, L E D, ground. The longer L E D leg, the anode, faces the pin, and the resistor is never optional.

The code: set pin three as an output once, then write it high and low in loop, with a one second delay between them, to make the change visible.

And upload: one compile-and-upload command from inside the sketch folder flashes it to the board.

[pause 1]

You can drive an output, and watch it run. The other half of a microcontroller is reading the world, and reading reliably needs one more idea. Next comes Pull-up and Pull-down Resistors, which adds a button to this circuit, and has the board respond to it.

That's the end of Blink an L E D.
