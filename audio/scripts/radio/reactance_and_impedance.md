---
title: Reactance and Impedance
source: src/content/radio/reactance_and_impedance.md
---

Flux and Filament. Radio, Radio Fundamentals. Article three: Reactance and Impedance.

[pause 1]

A microphone cable picks up your own transmitter, and the audio starts to buzz. You clip a ferrite core around the cable, and the buzz is gone, while your voice comes through exactly as before. The ferrite didn't know which signal was which. It just treats different frequencies very differently, and so does every coil and capacitor in a radio.

Two ideas explain it.

First, reactance is opposition that depends on frequency. It's measured in ohms, like resistance, but an inductor's reactance rises with frequency, and a capacitor's falls. At audio and at radio frequencies, the same part's reactance can differ by a factor of thousands.

Second, impedance is the total opposition to alternating current. It's the ratio of AC voltage to AC current, and it combines resistance and reactance, though not by simple addition.

The Electronics section explains why each one's opposition moves with frequency. This article puts numbers on it.

## Idea one: reactance, in ohms.

Reactance has the symbol X, and is measured in ohms. For an inductor, the reactance is two pi, times the frequency in hertz, times the inductance in henries. For a capacitor, it's one, divided by two pi times the frequency times the capacitance in farads.

Inductive reactance rises with frequency. The frequency is on top: double the frequency, and the reactance doubles. A coil is nearly a short circuit to D C and low frequencies, and a growing obstacle as the frequency climbs.

Capacitive reactance falls with frequency. The frequency is underneath: double the frequency, and the reactance halves. A capacitor blocks D C, resists low frequencies, and passes high ones easily. Put the other way, its reactance increases as the frequency decreases.

Take two ordinary parts, at an audio frequency and at a forty metre frequency. A one millihenry inductor is about six point three ohms at one kilohertz, and about forty-four thousand ohms at seven megahertz. A ten nanofarad capacitor is about fifteen thousand nine hundred ohms at one kilohertz, and about two point three ohms at seven megahertz.

Seven thousand times the frequency means seven thousand times the coil's reactance, and one seven-thousandth of the capacitor's. That enormous swing is what makes both parts useful. On a graph, the two lines cross near fifty kilohertz.

Reactance also differs from resistance in where the energy goes. A resistor turns energy into heat. An ideal coil or capacitor stores energy for part of each cycle, in a magnetic or electric field, and hands it back in the next. So reactance limits AC current without wasting power.

## Putting reactance to work: chokes and bypass capacitors.

The ferrite on the microphone cable, and its partner the bypass capacitor, a capacitor that gives R F a short path to ground, use exactly those numbers. The classic R F filter on an audio or power lead is a series choke, then a capacitor to ground.

The R F choke goes in series. A coil, or a ferrite core around a cable, which acts as a coil of one turn, has high reactance at radio frequencies, so it blocks R F trying to travel along the lead. It has low reactance at low frequencies, so the audio or D C meant to flow through it passes almost untouched. A ferrite core goes one step further. At R F, the ferrite material also turns much of the unwanted energy into heat, so its opposition there is partly resistance, rather than pure reactance. The question bank describes it simply as high reactance at R F.

The bypass capacitor goes to ground. It has low reactance at radio frequencies, so any R F that reaches it takes the easy path to ground, instead of continuing into the amplifier. And it has high reactance at audio frequencies, so it has little effect on the audio, which carries on to the amplifier.

With the same one millihenry choke and ten nanofarad capacitor: at one kilohertz, the choke is six point three ohms, so audio passes, and the capacitor is sixteen thousand ohms, so audio stays on the line. At seven megahertz, the choke is forty-four thousand ohms, so R F is blocked, and the capacitor is two point three ohms, so R F is shunted to ground. Same parts, opposite roles: each frequency sees a different circuit.

The same pair turns up all over a station: on power leads, on speaker and microphone lines, and inside equipment, keeping R F where it belongs.

## Idea two: impedance, the total opposition.

Most real circuits have resistance and reactance together. A coil has the resistance of its wire, and an antenna has both. Impedance, symbol Z, is the total opposition to alternating current, and it's defined the same way resistance is in Ohm's law: the ratio of AC voltage to AC current.

Resistance and reactance don't simply add, though. In a reactance, the current is a quarter-cycle out of step with the voltage: it lags behind in an inductor, and leads in a capacitor. In a resistance, they're in step. So the two combine at right angles, like the sides of a right triangle. For a resistance and a reactance in series, the impedance is the square root of the resistance squared, plus the reactance squared.

Thirty ohms of resistance and forty ohms of reactance: thirty squared plus forty squared is two thousand five hundred, and its square root is fifty ohms. Not seventy.

Impedance is the number radio equipment is built around. Amateur transceivers are normally designed to deliver their power into fifty ohms, and common coaxial cable is made to match. Getting an antenna system to look like fifty ohms to the transmitter is a large part of what antennas and feedlines are about.

## Common misconceptions.

"A capacitor's reactance rises with frequency." It falls. The inductor's rises.

"Reactance burns power like resistance." An ideal reactance stores and returns energy; only resistance turns it into heat.

"Impedance is resistance plus reactance." They combine at right angles: the square root of R squared plus X squared.

And "a choke blocks everything." It blocks high frequencies. D C and audio pass straight through.

## Practice.

Six quick questions. Try each one before the answer.

Question one. How does an inductor's reactance change as the frequency of the applied AC increases?

[pause 3]

It increases. Two pi f L, with the frequency on top.

Question two. When does a capacitor's reactance increase?

[pause 3]

As the frequency decreases. One over two pi f C, with the frequency underneath.

Question three. What property lets a ferrite core on a cable stop an interfering radio signal?

[pause 3]

Its high reactance at radio frequencies.

Question four. Why does an R F bypass capacitor across an audio line have little effect on the audio?

[pause 4]

Its reactance is high at audio frequencies, so audio doesn't flow through it to ground. At R F, its reactance is low, so it diverts the R F.

Question five. What term is the ratio of AC voltage to AC current in a circuit?

[pause 3]

Impedance.

Question six. A circuit has thirty ohms of resistance in series with forty ohms of reactance. What's its impedance?

[pause 5]

The square root of thirty squared plus forty squared: the square root of two thousand five hundred, fifty ohms.

## Quick recap.

Reactance is opposition to AC that depends on frequency, measured in ohms. A coil or capacitor stores energy and hands it back, rather than wasting it as heat.

A coil's reactance, two pi f L, rises with frequency. It passes D C and audio, but resists R F.

A capacitor's reactance, one over two pi f C, falls with frequency. It blocks D C, but passes R F.

A choke in series stops R F from travelling along a lead, and a capacitor to ground drains it away. Neither has much effect on audio.

And impedance is the total opposition to AC, the ratio of AC voltage to AC current. Resistance and reactance combine as the square root of R squared plus X squared, not by simple addition.

[pause 1]

The two lines on the graph cross: at one frequency, the coil's reactance exactly equals the capacitor's. That crossing is resonance, the reason a radio can pick one station out of the many on the air. Next comes Resonance and Tuned Circuits.

That's the end of Reactance and Impedance.
