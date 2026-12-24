---
title: "Building a Threshold Ladder: Staged LED Output"
source: src/content/electronics/threshold_output.md
---

Flux and Filament. Electronics, Microcontrollers. Article six: Building a Threshold Ladder. Staged L E D Output.

[pause 1]

Reading an Analog Sensor produced a live temperature in the Serial Monitor. That works while someone sits at a laptop watching it, and stops working the moment the lid closes. What a closet monitor needs is the circuit itself saying, at a glance, whether things are fine, getting warm, or a problem.

This article adds three L E Ds to the same circuit, and turns one continuous number into staged, physical output. Nothing lit means normal; one L E D means it's drifting; three means go and check, now.

## Where you might have seen this.

Staged severity is everywhere in everyday technology.

A phone's battery icon steps from full, to yellow, to red, as the charge drops: more signal as things get more serious, rather than a single on-off flag.

A car's temperature gauge sweeps a needle through coloured zones, banding a continuous reading, exactly as this circuit bands a temperature into stages zero to three.

And a video game health bar empties in visible chunks, rather than a smooth fade: the same instinct behind lighting one, two, or three L E Ds, instead of dimming one.

The electronics is new. Turning a continuous signal into discrete, actionable bands is a pattern most people already read without thinking.

## Why relative, not absolute.

A tempting first design is to pick a fixed temperature, say twenty-six degrees, and light an L E D above it. The trouble is that "normal" differs from one space to the next. A closet with a charger running in it may sit at twenty-six degrees all day, and be perfectly fine.

The sketch starts from a baseline instead: the normal reading you measured in Reading an Analog Sensor, with nothing wrong. It stages its output by how far the temperature has climbed above that. A fever is judged the same way: thirty-seven degrees is an average, and someone whose normal runs a little warm isn't ill at the same number. A baseline typed into the code still won't follow the seasons; practice question four has the sketch measure its own baseline at power-up.

With a twenty degree baseline, the stages are: below twenty-four degrees, all three L E Ds off; twenty-four to twenty-six, one lit; twenty-six to twenty-eight, two; and twenty-eight and up, all three.

The sketch checks from the bottom up, and the first band that matches decides how many L E Ds light. It does that with an "if", followed by a chain of "else if" tests, and a final "else". Each "else if" runs only when every test before it has failed, which is what keeps the ladder from lighting the wrong stage. Because each test is "less than", the order matters: the lowest threshold has to be tested first. Put a higher one at the front, and every cool reading matches it immediately. Practice question one shows exactly what goes wrong.

## Wiring the L E Ds.

It's the same board from Reading an Analog Sensor. The three L E Ds on pins D four, D five, and D six, which sat unused there, are what this article's code drives. Each is a two hundred and twenty ohm resistor in series with an L E D, down to ground: the output circuit from Digital Pins. What's new is three of them side by side, each controlled separately in code, sharing the breadboard with the unchanged sensor wiring.

## The code.

The sketch reads the temperature, works out how far it is above the baseline, and lights one L E D for each band climbed. Described in words:

At the top, a constant holds the baseline temperature, twenty degrees. Set it to what your sensor reported as normal; measure your own space, rather than reusing this number.

In setup, the three L E D pins are consecutive, four, five, and six, so a "for" loop counts through them, setting each one as an output and switching it off. Same job as three repeated pairs of lines, and less to get wrong when you change it later.

In loop, the sketch reads the sensor and converts to degrees, exactly as before. Then the ladder. If the temperature is below the baseline plus four, all three L E Ds go low. Else, if it's below the baseline plus six, pin four goes high, and the others low. Else, if it's below the baseline plus eight, pins four and five go high, and six low. Otherwise, all three go high. Then it waits a tenth of a second.

Each "else if" only tests an upper bound. Being an "else if" already guarantees the reading is at least the lower bound, because the branch above it failed. So a reading of the baseline plus nine correctly falls into the final "else", not the first band it happens to satisfy.

## Verifying it works.

Power the circuit, and let it settle for a few seconds. All three L E Ds should be off, if the room is near the baseline you measured. Warm the sensor gradually by cupping a hand loosely around it, and watch the L E Ds light in order, one, two, then three, as the reading climbs through each band. Take your hand away, and they go out in reverse.

Troubleshooting, in four cases.

All three L E Ds light immediately, even at rest: the baseline is probably set too low for your room. Rerun the previous article's sketch, note the resting value, and update the constant.

The wrong number of L E Ds lights: check that the "else if" chain is intact, and hasn't been rewritten as separate "if" statements. Separate "if"s each run independently, so a cool reading satisfies every "less than" test, and the last block to run decides what lights. The wiring is fine; the logic isn't.

An L E D flickers on and off: the reading is sitting right on a band edge. The A D C's steps are about half a degree apart, and a little electrical noise makes the reading hop between the two steps either side of the threshold, so the stage switches every loop. The standard fix is hysteresis: a stage turns on at one temperature, and off only at a slightly lower one. On at plus four, say, and off below plus three and a half. It's the same trick a home thermostat uses, so the furnace doesn't click on and off every few seconds. It needs the sketch to remember the current stage, which this simple ladder doesn't do.

And one L E D never lights: isolate it. Swap its wiring with L E D one's, and retest. A dead L E D, or a bad resistor connection, is more common than a code bug at this stage.

## Practice.

Four questions. Try each one before the answer.

Question one. Someone reorders the chain so the highest band is checked first, without changing anything else: the "below baseline plus eight" test now runs before the "below baseline plus four" test. At a reading of the baseline plus two, normally stage zero with nothing lit, what actually lights now?

[pause 6]

Stage two's L E Ds, pins four and five, light, which is wrong. The baseline plus two satisfies "below the baseline plus eight". That condition was written to mean "below plus eight, and the earlier tests failed". Moved to the front of the chain, it just means "below plus eight", and a normal reading matches it immediately. Each condition was written assuming the bands before it get checked first; reordering breaks that assumption, without changing a single number.

Question two. Rewrite stages one through three as three separate "if" statements, instead of an "else if" chain, each checking only a lower bound: at least the baseline plus four, plus six, and plus eight, with no "else". At the baseline plus nine, what actually happens, and why?

[pause 6]

All three conditions are true at once, so all three blocks run in sequence, and the stage three block runs last and wins, because each block sets every pin. Here the end result happens to be correct, but only because of the order the blocks are written in. It becomes a real bug the moment a block doesn't set every pin: a stale state from an earlier block bleeds through.

Question three. You want a fourth stage: an extra L E D that lights only when the temperature is twelve degrees or more above baseline. What has to change, both in wiring and code?

[pause 6]

Wiring: a fourth L E D and resistor branch on a new digital pin, D seven for example, following the same pin, resistor, L E D, ground pattern. Code: extend the "for" loop's range to include the new pin; add a fourth digital write to every existing branch, low everywhere except its own band; and insert one more "else if", for below the baseline plus twelve, before the final "else".

Question four. The sketch's baseline is a number you typed in, so it won't follow a closet that runs warmer in July than in January. How could the sketch set its own baseline each time it powers up?

[pause 6]

Read the sensor in setup, which runs once at power-up, and use that as the baseline. Averaging several readings, say twenty, fifty milliseconds apart, reduces the effect of electrical noise, so one unlucky sample doesn't set the baseline. It can't add resolution to a perfectly steady reading, though: twenty identical readings average to the same half-degree step. The catch is that the sketch now assumes everything is normal at the moment it powers up. Reset it while the closet is already overheating, and it adopts that as normal.

## Quick recap.

Loop the setup. Consecutive pins doing the same job get configured in a "for" loop, instead of repeated lines.

Baseline, not absolute. Measure "normal" for your location, and stage output relative to it, the way a fever is judged against a person's own normal temperature.

Order matters in a ladder. "Else if" guarantees only one band ever wins. Separate "if" statements can leave several conditions true at once, and silently depend on execution order for the right result.

And one signal, staged output. A single continuous reading becomes discrete, at-a-glance severity, like a battery icon, or a game's health bar.

[pause 1]

Read something analog, band it, act on the band: the pattern turns up constantly in embedded work, well beyond L E Ds and temperature. Every sketch so far, this one included, does one thing at a time, and waits with delay in between. Next comes Timing Without Delay, which shows how a sketch keeps time without stopping, so it can blink, read a button, and report, all at once.

That's the end of Building a Threshold Ladder.
