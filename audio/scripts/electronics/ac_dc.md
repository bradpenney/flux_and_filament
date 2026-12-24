---
title: "AC vs DC: Alternating Current, Frequency, and RMS"
source: src/content/electronics/ac_dc.md
---

Flux and Filament. Electronics, Circuit Foundations. Article nine: AC versus D C. Alternating Current, Frequency, and R M S.

[pause 1]

A Canadian wall outlet is called "a hundred and twenty volts". But measure its voltage moment by moment, and it never sits at a hundred and twenty for long. It swings up to about plus a hundred and seventy volts, falls through zero, swings down to about minus a hundred and seventy, and comes back, sixty times every second. It passes through zero volts a hundred and twenty times a second. So where does the "hundred and twenty" come from?

Two ideas answer it.

First, alternating current reverses direction, over and over. How often it repeats is its frequency, measured in hertz, and the smooth shape it follows is a sine wave, which is exactly what a spinning generator produces.

Second, R M S is the honest way to give an AC voltage one number. It's the steady D C voltage that would heat a resistor just as much. For a sine wave, it's zero point seven oh seven times the peak, the highest voltage the wave reaches, which is where a hundred and twenty comes from.

## D C: one direction.

Everything in this section so far has been direct current, D C: current that flows one way, steadily, like the current from a battery.

Direct current has a fixed polarity: the battery's plus terminal is always plus. That steadiness is exactly what electronics wants, which is why nearly every circuit, from an Arduino to a phone, runs on D C internally, even when it's plugged into the wall.

## Idea one: alternating current reverses.

Alternating current, AC, reverses direction at a regular rate. For half the time it flows one way around the circuit, and for the other half it flows the other way. The voltage that drives it rises to a peak, falls through zero, reverses to a negative peak, and returns. D C holds still; AC swings between two peaks and back, over and over.

## Cycles, period, and frequency.

One complete swing, up, down, and back to the start, is a cycle. The time one cycle takes is its period, and the number of cycles per second is its frequency.

Frequency is measured in hertz: one hertz is one cycle per second. The unit is named after Heinrich Hertz, the physicist who first demonstrated radio waves. Frequency and period are each other's reciprocal: the period is one divided by the frequency.

Canadian mains power runs at sixty hertz: sixty cycles every second, so each cycle lasts one sixtieth of a second, about sixteen point seven milliseconds. Each cycle crosses zero twice, once on the way down, and once on the way back up, so the voltage passes through zero a hundred and twenty times a second.

## Where AC comes from: the generator.

AC isn't an arbitrary choice. It's what a generator naturally makes. Turn a loop of wire between the poles of a magnet, and the loop's own movement through the magnetic field pushes the electrons in it along.

As the loop turns, the push changes smoothly.

At zero degrees, the sides of the loop move along the field lines, cutting none of them: no voltage.

At ninety degrees, they cut straight across the field: maximum voltage.

At a hundred and eighty, they're moving along the lines again: zero.

And at two hundred and seventy, they cut across again, but moving the opposite way: maximum voltage, reversed.

The voltage follows the sine of the loop's angle, which is why the wave is called a sine wave. One turn of the loop is one cycle of the wave. Turn the loop sixty times a second, and the result is sixty hertz.

## Why sixty hertz, and why AC at all?

The first generators at Niagara Falls, built by Westinghouse in eighteen ninety-five, ran at twenty-five hertz, and some twenty-five hertz units there weren't retrofitted to sixty until two thousand and six. Westinghouse had already chosen sixty hertz in eighteen ninety, partly because lamps on low frequencies visibly flickered, as their filaments cooled between peaks. North America settled on sixty hertz; most of Europe settled on fifty.

The grid uses AC at all because long lines waste far less power at high voltage. A transformer can step a voltage up for transmission, and back down for the home, efficiently. But a transformer only works with a current that keeps changing. That made AC the practical choice for the grid. Modern power electronics can now convert D C to very high voltages too, and some of the longest lines, including some of Hydro-Québec's, carry high-voltage D C.

## Idea two: R M S, one honest number for AC.

An AC voltage is never one number for long, yet appliances, outlets, and meters all quote one. The useful question is: what does this AC do, compared with D C?

Heat answers it. A resistor heats according to the square of the voltage across it, and the square is positive whether the voltage is positive or negative. Average that heating over a whole cycle, and you can ask what steady D C voltage would produce the same heat. That equivalent is the root-mean-square voltage, R M S: the square root of the mean, or average, of the squared voltage. A hundred and twenty volts R M S of AC heats exactly as much as a hundred and twenty volts of D C.

For a sine wave, the R M S value works out to the peak divided by the square root of two: about zero point seven oh seven times the peak. Going the other way, the peak is about one point four one four times the R M S.

That's the opening puzzle solved. A Canadian outlet's "hundred and twenty volts" is its R M S value, the D C equivalent for heating, and its actual peak is a hundred and twenty times one point four one four: about a hundred and seventy volts. From the positive peak to the negative peak is about three hundred and forty volts. Unless a voltage is labelled otherwise, AC voltages are always quoted as R M S, and a multimeter on its AC setting displays R M S. Many meters calculate it by assuming the wave is a sine; a meter marked "true R M S" measures it properly for any shape.

## AC in a resistor.

Ohm's Law still holds for AC through a resistor, moment by moment. At every instant, the current is the voltage at that instant, divided by the resistance. So voltage and current rise, peak, and cross zero together. They're in phase. In a resistor, current and voltage keep perfect step.

With R M S values, all the familiar formulas carry straight over. The hundred watt bulb from Ohm's Law and Power, a hundred and forty-four ohms hot, draws a hundred and twenty volts divided by a hundred and forty-four ohms: about zero point eight three amps R M S. And a hundred and twenty volts times zero point eight three amps is a hundred watts, exactly its rating. Components that store energy, like coils and capacitors, can push current and voltage out of step; that's a later article's story.

In a schematic, the AC source symbol is a circle with a tilde inside: the sine wave in miniature.

## Other waveforms.

A sine wave isn't the only shape a changing voltage can take, and each shape has its own relationship between peak and R M S.

Sine waves come from rotating generators, and from radio transmitters. Mains power is a sine wave, with an R M S of zero point seven oh seven times its peak.

Square waves jump between two levels. An Arduino pin switching on and off makes one. Since a square wave sits at its peak, positive or negative, the whole time, its R M S equals its peak.

And triangle waves ramp steadily up and down, with an R M S of about zero point five seven seven times the peak.

## Frequencies you'll meet.

Alternating current isn't only mains power. Any voltage that reverses is AC, and the same ideas of frequency and cycles cover everything from the grid to radio. Niagara's original power, at twenty-five hertz. Canadian mains, at sixty. A one kilohertz tone. AM radio, near one megahertz. The forty metre amateur band, at seven megahertz. The two metre band, at a hundred and forty-six megahertz. And Wi-Fi, at two point four gigahertz. From the grid to Wi-Fi, a span of a hundred million times.

A radio signal is simply alternating current at a very high frequency: millions of cycles per second in the amateur bands, billions in Wi-Fi.

## Safety: mains AC is lethal.

The current thresholds for the human body were measured for exactly this kind of current, sixty hertz AC, and the reversals make it worse. Above about sixteen milliamps, sixty hertz current clamps the muscles of the hand shut, so the victim can't let go.

Respect the peak. A hundred and twenty volt outlet peaks at about a hundred and seventy volts, and a two hundred and forty volt circuit at about three hundred and forty. Insulation, capacitors, and other parts connected to mains must be rated for the peak, not the R M S. Never work on mains-powered circuits; every project in this section runs at low voltage, from batteries, U S B, or a bench power supply.

## Practice.

Six quick questions. Try each one before the answer.

Question one. A European outlet supplies two hundred and thirty volts R M S. What's its peak voltage?

[pause 4]

Two hundred and thirty times one point four one four: about three hundred and twenty-five volts.

Question two. An AC signal on an oscilloscope peaks at ten volts. What's its R M S voltage, if it's a sine wave? If it's a square wave?

[pause 5]

Sine: ten times zero point seven oh seven, about seven point oh seven volts R M S. Square: ten volts R M S, because a square wave spends all its time at its peak level.

Question three. What's the period of sixty hertz mains? Of fifty hertz mains?

[pause 4]

One sixtieth of a second, about sixteen point seven milliseconds; and one fiftieth, twenty milliseconds.

Question four. A radio operates on seven thousand and forty kilohertz. How many cycles per second is that, and what's its period?

[pause 6]

Seven thousand and forty kilohertz is seven million and forty thousand cycles per second: seven point oh four megahertz. Its period is one divided by that, about a hundred and forty-two nanoseconds: a hundred and forty-two billionths of a second.

Question five. What shape is the voltage waveform from a household outlet, and what produces that shape?

[pause 4]

A sine wave, produced by the rotating generators at the power station. A loop turning steadily in a magnetic field makes a voltage that follows the sine of its angle.

Question six. A sixty watt bulb is used on a hundred and twenty volt R M S outlet. What R M S current does it draw, and what's the peak current?

[pause 5]

Sixty divided by a hundred and twenty is half an amp R M S. The peak is half an amp times one point four one four: about zero point seven one amps.

## Quick recap.

D C and AC: D C flows one way. AC reverses direction over and over.

Frequency is cycles per second, in hertz. Canadian mains is sixty hertz, with a period of sixteen point seven milliseconds.

The generator: a loop turning in a magnetic field makes a sine wave. One turn, one cycle.

R M S is the D C voltage that heats a resistor just as much. For a sine wave, the R M S is zero point seven oh seven times the peak.

A hundred and twenty volts means a hundred and seventy volts peak. AC voltages are quoted as R M S unless stated otherwise, and parts on mains must handle the peak.

And in a resistor, voltage and current are in phase: they peak and cross zero together, and Ohm's Law works moment by moment.

[pause 1]

The generator in this article worked because a moving magnet pushes electrons along a wire. Next comes Magnetism and Electromagnetism, which explains why, and how the same idea builds electromagnets and transformers.

That's the end of AC versus D C.
