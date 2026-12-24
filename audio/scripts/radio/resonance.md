---
title: Resonance and Tuned Circuits
source: src/content/radio/resonance.md
---

Flux and Filament. Radio, Radio Fundamentals. Article four: Resonance and Tuned Circuits.

[pause 1]

An antenna delivers every signal it can catch to the receiver at once: broadcast stations, amateurs on every band, lightning crashes from three provinces away. Turning the tuning knob picks one of them, and makes the rest disappear. The part doing the picking is usually just a coil and a capacitor.

Two ideas explain how.

First, resonance is where a coil's reactance equals a capacitor's. One rises with frequency and the other falls, so there's exactly one frequency where they're equal. There, they cancel each other out.

Second, how the parts are connected decides what resonance does. In series, a tuned circuit has its lowest impedance at resonance, and passes that frequency. In parallel, its highest, and blocks it. Either way, resistance sets how wide a range of frequencies it responds to.

## Idea one: where the reactances meet.

An inductor's reactance rises with frequency; a capacitor's falls. Plot both, and the lines cross at one point. That frequency is the resonant frequency, and resonance is the condition where the inductive reactance and capacitive reactance are equal. Below resonance, the capacitor dominates; above it, the coil does.

They don't just match; they cancel. In a coil, the current lags the voltage by a quarter-cycle, and in a capacitor it leads by a quarter-cycle, so their effects pull in exactly opposite directions. Engineers write inductive reactance as positive and capacitive reactance as negative, which is why the exam also describes resonance as the reactances being "equal and opposite in sign." At resonance, their sum is zero, and only the circuit's resistance is left.

Setting the two reactances equal, and solving for the frequency, gives the resonant frequency: one, divided by two pi times the square root of L times C.

For a ten microhenry coil and a fifty picofarad capacitor, that's seven point one two megahertz, in the forty metre band, where each reactance is about four hundred and forty-seven ohms. Three things follow from the formula.

It takes both parts. A tuned circuit needs an inductor and a capacitor; neither alone resonates.

Changing either part retunes it. L and C are under a square root, so it takes four times the capacitance to halve the frequency. Two hundred picofarads, with the same coil, tunes three point five six megahertz, and twelve and a half picofarads tunes fourteen point two. A tuning knob turning a variable capacitor is doing exactly this.

And resistance doesn't move it. Resistance isn't in the formula. Adding a resistor to a series tuned circuit leaves the resonant frequency where it was, though it changes how sharply the circuit responds. In a parallel tank, resistance in the coil's own wire nudges the frequency very slightly, too little to matter in most circuits.

## Idea two: series or parallel.

The same coil and capacitor behave in opposite ways, depending on how they're connected. In series, there's one path through both parts. In parallel, two paths side by side.

Series: lowest impedance. With the coil and capacitor in series, the current has to go through both. At resonance, their reactances cancel, so the impedance falls to just the resistance of the circuit, and the current reaches its maximum. A series tuned circuit passes its resonant frequency, and resists the rest.

Parallel: highest impedance. With the coil and capacitor side by side, the same cancellation works the other way. At resonance, energy sloshes back and forth between the coil's magnetic field and the capacitor's electric field, and very little current needs to flow in from outside. To the circuit feeding it, a parallel tuned circuit, often called a tank, looks like a very high impedance at its resonant frequency.

The same two parts: a sharp dip in series, and a sharp peak in parallel.

## Bandwidth.

A tuned circuit has one resonant frequency, but it responds significantly over a range around it. That range is its bandwidth, usually measured between the points where the response has fallen to half power: minus three decibels.

Resistance sets the width. The sharpness is called the circuit's Q, its quality factor. For a series circuit, it's the reactance at resonance divided by the series resistance. For a parallel tank, it's the other way round: the resistance across the tank divided by the reactance, so a parallel tank gets sharper as that resistance gets higher.

With five ohms of resistance in our series circuit, Q is about four hundred and forty-seven divided by five, about eighty-nine, and the bandwidth about seven point one two megahertz divided by eighty-nine: about eighty kilohertz. With fifty ohms, Q drops to about nine, and the bandwidth grows to about eight hundred kilohertz. Ten times the resistance, ten times the bandwidth, same centre. A receiver wants a narrow response to separate stations; a circuit that has to cover a whole band wants a broader one.

## Where tuned circuits work.

Selecting a signal. A receiver's resonant circuits select the desired signal frequency, and reject the others. Each stage of tuning narrows the field further.

Traps on antennas. A trap is a coil and capacitor in parallel, placed partway along an antenna wire. On its resonant frequency, it's a very high impedance, so it cuts off the wire beyond it, and only the inner sections radiate. On lower frequencies, it passes the current on, and the whole wire radiates. One antenna, two bands.

And the antenna itself. A wire antenna has inductance and capacitance spread along its length, so it resonates too. Like any tuned circuit, it resonates lower if you add to it. A longer wire, or a coil in series, lowers its resonant frequency, and shortening it raises the frequency. The starting length comes from the wavelength.

## Common misconceptions.

"At resonance the reactances add up." They cancel: equal in size, opposite in sign.

"Every tuned circuit has low impedance at resonance." Only series circuits. Parallel circuits have high impedance.

"A resistor shifts the resonant frequency." It widens the bandwidth; the frequency stays put.

And "double the capacitance, halve the frequency." It takes four times the capacitance, because of the square root.

## Practice.

Six quick questions. Try each one before the answer.

Question one. What condition defines resonance?

[pause 3]

Inductive reactance and capacitive reactance are equal, and opposite in sign, so they cancel.

Question two. What two components are needed to make a tuned circuit?

[pause 3]

An inductor and a capacitor.

Question three. What impedance does a parallel tuned circuit present at resonance?

[pause 3]

High impedance.

Question four. What happens to the current in a series R L C circuit, a resistor, coil and capacitor in one loop, tuned to the source's frequency?

[pause 4]

It reaches its maximum, because the impedance is at its lowest.

Question five. You add a resistor to a resonant circuit. What happens to the resonant frequency?

[pause 3]

Nothing. Resistance isn't in the formula; it only widens the bandwidth.

Question six. What is an antenna trap made of?

[pause 3]

A coil and a capacitor, in parallel.

## Quick recap.

At one frequency, a coil's reactance equals a capacitor's, and because the two are opposite in sign, they cancel. That frequency is one over two pi times the square root of L C.

Changing L or C moves the resonant frequency, and four times the capacitance halves it. Resistance changes how sharp the response is, not where it sits.

A series circuit has its lowest impedance and greatest current at resonance, so it passes that one frequency.

A parallel tank has its highest impedance at resonance, which makes it useful as a trap, or a filter that blocks one frequency.

And bandwidth is the range of frequencies the circuit responds to, measured between the half-power points. In a series circuit, more resistance means a lower Q, and a wider bandwidth.

[pause 1]

Resonance completes this topic's circuit ideas. The next step is what a transmitter does to the carrier it tunes. Next comes Modulation: C W, AM, single sideband, and F M, and why each takes the bandwidth it does.

That's the end of Resonance and Tuned Circuits.
