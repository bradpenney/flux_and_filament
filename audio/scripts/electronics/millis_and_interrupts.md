---
title: "Timing Without delay(): millis() and Interrupts"
source: src/content/electronics/millis_and_interrupts.md
---

Flux and Filament. Electronics, Microcontrollers. Article seven: Timing Without Delay. Millis and Interrupts.

[pause 1]

Every sketch so far has done one thing at a time. Blink an L E D, wait a second, blink again. That's fine, until the sketch has to do two things: blink an L E D, and notice a button. Then delay becomes the problem, because a sketch inside delay notices nothing at all.

The facts about each function here come from Arduino's language reference. Three ideas fix it.

First, delay stops everything. While it waits, loop doesn't run, so no input is read.

Second, check the clock; don't wait for it. Millis says how long the board has been running. Comparing it with a saved time lets loop run constantly, and act only when an interval has passed.

And third, some events can't wait for loop. An interrupt runs a short function the moment a pin changes, whatever loop is doing.

## Idea one: delay stops everything.

Arduino's reference for delay is plain about the cost: "No other reading of sensors, mathematical calculations, or pin manipulation can go on during the delay function, so in effect, it brings most other activity to a halt." A few things carry on underneath, because delay doesn't disable interrupts. Serial data arriving is still recorded, and P W M outputs keep running. But your own code is stopped.

Here's the problem in a sketch. It blinks an L E D on pin three once a second, and is meant to light the built-in L E D while a button on pin two is held. The button connects pin two to ground, and the internal pull-up holds it high otherwise, so pressed reads low. In loop, the sketch copies the button's state to the built-in L E D, then turns pin three on, waits a second, turns it off, and waits another second.

So the button is checked once per pass through loop, which, with two one-second delays, is once every two seconds. The built-in L E D responds late, or not at all: a press shorter than the time left in the current delay is missed entirely. The sketch isn't broken. It's doing exactly what it says, and most of what it says is "wait".

## Idea two: check the clock, don't wait for it.

Millis returns the number of milliseconds since the board started running the sketch, as an unsigned long. Instead of waiting for a second to pass, the sketch notes the time when it last changed the L E D, and on every pass through loop, asks whether a second has passed since then. If not, it carries on with everything else.

This is Arduino's own Blink Without Delay example, with the button added. The sketch keeps three things: an interval of a thousand milliseconds; the time the L E D last changed, starting at zero; and the L E D's current state.

On every pass through loop, it reads millis into a variable called now. Then it asks: is now, minus the last change time, at least the interval? Write the test exactly this way, as a subtraction; the wrap section shows why. If it is, the sketch saves now as the new last change time, starting the next interval, and flips the L E D. Either way, it then copies the button's state to the built-in L E D. Nothing in loop waits any more, so that line runs on every pass, and the button responds at once.

Each task in loop keeps its own saved time and its own interval, so a second L E D blinking at a different rate is one more saved time, one more interval, and one more "if". None of them blocks the others. Practice question two builds it.

## Why unsigned long.

The reference warns that doing time arithmetic with a smaller type, such as int, causes logic errors. On an Uno, an int is sixteen bits, and holds at most thirty-two thousand seven hundred and sixty-seven. Millis passes that after thirty-two point eight seconds, and an int holding the time goes wrong from then on. A signed long lasts longer, but its maximum is half that of an unsigned long.

## The forty-nine day wrap.

An unsigned long is thirty-two bits, so the largest value millis can return is two to the thirty-second, minus one: four billion, two hundred and ninety-four million, nine hundred and sixty-seven thousand, two hundred and ninety-five milliseconds. One millisecond later, it goes back to zero. That's about forty-nine point seven days, which Arduino's reference rounds to "about forty-nine days".

A sketch that runs for months crosses the wrap, and the subtraction handles it. Unsigned arithmetic wraps the same way the counter does, so the difference comes out as the true elapsed time. Picture a start time two hundred and ninety-six milliseconds before the wrap, and now, two hundred milliseconds after it. Now minus start wraps around to four hundred and ninety-six: the real gap.

The test that looks equivalent, "now is at least the saved time plus the interval", fails here. With the saved time just under the top of the range, adding a thousand wraps the sum to a small number, seven hundred and four. And now, still above four billion, is already bigger than that, so the test passes at once, long before a second has passed. Keep the subtraction.

## How precise is millis?

On a sixteen megahertz chip, such as the Uno's ATmega328P, millis counts in steps of one point oh two four milliseconds, and corrects itself by sometimes adding two instead of one, so some values are skipped. For a blink or a timeout, that doesn't matter. For short intervals, use micros: microseconds since the sketch started, in steps of four microseconds on a sixteen megahertz board. It wraps much sooner, after about seventy-one point six minutes, and the same subtraction handles it.

## Idea three: some events can't wait for loop.

Checking millis works as long as loop comes round faster than anything it needs to notice. Some inputs are quicker than that. Arduino's reference gives examples: the pulses from a rotary encoder, a sound sensor catching a click, a slot sensor catching a coin as it drops. A pulse that starts and ends between two passes of loop is missed, however short loop is.

An interrupt solves this in hardware. You tell the microcontroller to watch a pin, and when the pin changes, it stops whatever it's doing, runs a function you named, and goes back to exactly where it was. That function is an interrupt service routine, or I S R. The pin's edge, not loop, decides when it runs.

On an Uno, only pins two and three can trigger an interrupt this way. The attach interrupt function takes three things: the interrupt for the pin; the I S R; and the mode, which says what change triggers it. Rising: the pin goes from low to high. Falling: from high to low. Change: either. And low: whenever the pin is low.

The article's sketch counts presses of a button on pin two in an I S R, and prints the total once a second, using millis.

The count is declared volatile. That tells the compiler the value can change at any moment, outside the normal flow of the code, so it must read it from memory every time, rather than reuse a copy it already loaded. Any variable an I S R changes should be volatile.

The I S R itself takes nothing and returns nothing, and does one thing: it adds one to the count. Keep an I S R as short as possible.

In setup, the pin uses the internal pull-up, and the interrupt is attached with the falling mode. Pressing the button pulls pin two from high to low, so falling catches the press itself.

In loop, once a second, the sketch prints the count. It times that by adding a thousand to the last report time, rather than setting it to the current time, which keeps reports exactly a second apart, even when a pass through loop runs late. And it copies the count with interrupts briefly switched off. The Uno's ATmega328P is an eight-bit microcontroller: it handles eight bits at a time, so reading a thirty-two bit number takes four steps, and an interrupt landing between them can produce a corrupted value. Switching interrupts off for the copy, then straight back on, makes the read safe.

## What an I S R can't do.

The reference lists the limits. Inside an I S R, millis doesn't advance, because it relies on an interrupt of its own, and only one I S R runs at a time. Delay needs that same interrupt, so it doesn't work there. And serial data arriving during the I S R may be lost. The pattern that follows from all three: the I S R records that something happened, in a volatile variable, and loop does the slow work, like printing.

## Where you might have seen this.

Arduino's reference names the jobs interrupts suit: reading a rotary encoder, so that no pulse is missed however busy the sketch is; and catching brief events, like a click on a sound sensor, or a coin passing through a photo-interrupter. The millis pattern, meanwhile, is how the debounce example in Pull-up and Pull-down Resistors times its fifty milliseconds: it saves the time of the last change, and compares, rather than waiting.

## Safety: a stop that waits isn't a stop.

A sketch built on delay reads its inputs only between waits. If one of those inputs is a stop button for a motor, a heater, or a relay, the button only works once the current wait is over. Non-blocking code shortens that gap, but software of any kind is the wrong place for an emergency stop. Anything that can hurt someone or start a fire needs a stop that cuts its power directly, in hardware, so that it works even when the sketch has crashed.

## Practice.

Four questions on waiting, the wrap, and interrupts. Try each one before the answer.

Question one. A sketch checks a button at the top of loop, then calls a two-second delay. What's the longest press it can miss completely?

[pause 4]

Almost two seconds. If the press starts right after the check, and ends before the delay finishes, the next check sees nothing. Any press shorter than the time left in the current delay can be missed.

Question two. Extend the millis sketch to blink a second L E D, on pin four, every three hundred and fifty milliseconds, alongside the one on pin three. What do you add?

[pause 5]

A second saved time, a second interval of three hundred and fifty, and a second state; pin four set as an output in setup; and in loop, after the first test, a second one, with the same subtraction, that saves the time and flips pin four. The two tests never wait on each other, so each L E D keeps its own rate.

Question three. The saved time is four billion, two hundred and ninety-four million, nine hundred and sixty-six thousand, eight hundred, and millis has wrapped round to seven hundred and four. With the interval at a thousand, does the subtraction test fire?

[pause 6]

Yes. Unsigned subtraction wraps. From the saved time to the wrap is four hundred and ninety-six milliseconds, and from the wrap to seven hundred and four is seven hundred and four more, so the difference is twelve hundred. That's at least a thousand, so it fires: two hundred milliseconds late, only because nothing checked sooner.

Question four. With the interrupt sketch running, one press of the button sometimes adds two or three to the count. Why, and why didn't the millis sketch show this?

[pause 5]

Contact bounce. A button's contacts bounce for a moment as they close, so the pin falls several times, and the interrupt catches every fall. The millis sketch only drives an L E D from the pin's current level, and a few milliseconds of flicker on an L E D is too quick to see. The fix is debouncing: ignore further edges for a short time after the first.

## Quick recap.

Delay stops everything. No input is read, and no code runs, though interrupts and P W M carry on underneath.

Millis is milliseconds since the sketch started, as an unsigned long. Save a time, and act when now, minus the saved time, is at least the interval.

One saved time per task. Each task keeps its own time and interval, so none waits for another.

Unsigned long, not int. An Uno int tops out at thirty-two thousand seven hundred and sixty-seven: thirty-two point eight seconds of millis.

The forty-nine point seven day wrap. The subtraction survives it; adding to the saved time doesn't.

Micros counts microseconds, in four microsecond steps on a sixteen megahertz board, and wraps after about seventy-one point six minutes.

Interrupts. Attach interrupt takes the pin's interrupt, the I S R, and a mode: rising, falling, change, or low. On an Uno, only pins two and three.

And the I S R rules. Keep it short. No delay, and millis is frozen. Shared variables are volatile, and multi-byte ones are copied with interrupts off.

[pause 1]

That completes Microcontrollers. So far, every output has been on or off. The section continues with Motion, starting with P W M and Servos: outputs in between. An L E D at any brightness, a fan at any speed, and a servo at any angle.

That's the end of Timing Without Delay.
