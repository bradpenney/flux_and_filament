---
title: SWR and Matching
source: src/content/radio/swr_and_matching.md
---

Flux and Filament. Radio, Antennas and Feedlines. Article two: S W R and Matching.

[pause 1]

A fifty ohm transceiver, driving a fifty ohm feedline, into a fifty ohm antenna, delivers its power in one direction: out. Change any of those numbers, and some of the power arrives at the antenna, finds an impedance it didn't expect, and turns around. Every S W R meter in every shack is measuring how much.

Two ideas cover it. First, a mismatch reflects power, and the reflection sets up standing waves. The forward and reflected waves add and cancel along the line, and the standing wave ratio, S W R, is how far apart the peaks and dips are. It tells you how good the match is.

Second, matching transforms one impedance into another. Tuners do it with adjustable inductance and capacitance; transformers do it with turns ratios. Where the match is made decides how much the feedline benefits.

Testing and adjusting a transmitter on the air needs an Amateur Radio Operator Certificate with the right qualification for the band. A dummy load, a resistor that absorbs the transmitter's power instead of radiating it, lets a certificate holder test or adjust a transceiver without causing interference.

## Idea one: reflections and standing waves.

When a transmission line ends in its own characteristic impedance, all the power travelling down it is absorbed by the load. When the antenna's impedance differs from the line's, part of the power is reflected back toward the transmitter, and standing waves appear on the line.

The forward and reflected waves pass through each other. Where they're in step, they add. Where they're out of step, they partly cancel. The result is a pattern of voltage peaks and dips that stays fixed along the line: a standing wave. Picture the voltage along a matched line: the same everywhere. Now picture a mismatched one: it rises and falls, in peaks and dips that stand still.

The standing wave ratio is the highest voltage on the line divided by the lowest. A perfect match has no reflection, the same voltage everywhere, and an S W R of one to one: the best impedance match possible.

How much power comes back follows from the S W R. Take the S W R minus one, divide by the S W R plus one, and square the result. That's the fraction of the power reflected.

Some values to remember. At one point five to one, four percent comes back. At two to one, eleven percent. At three to one, a quarter. And at five to one, forty-four percent.

For a purely resistive mismatch, the S W R is simply the ratio of the two impedances, the larger over the smaller. A one hundred ohm antenna on fifty ohm coax gives an S W R of two to one, and one third squared, about eleven percent of the power, is reflected.

### Reading the meter.

An S W R meter sits in the feedline and measures the forward and reflected voltage, then shows their ratio as S W R. Here's what its readings mean.

One to one is the best possible match.

Below one point five to one is a fairly good match, and few transceivers will complain.

A very high reading means something is open or shorted in the antenna system: a broken wire, a crushed cable, water in a connector. Both reflect almost everything.

And a reading that jumps around means an intermittent connection somewhere in the antenna system.

An antenna analyzer goes further. It measures the S W R across a range of frequencies, so you can see where the antenna is resonant, and trim its length to move that point where you want it.

[pause 1]

A warning. Don't transmit into an open or a short. A transmitter driving an open or shorted feedline, or no antenna at all, sees nearly all its power reflected. Modern solid-state transceivers protect themselves by reducing power automatically when the mismatch is excessive. Older and tube equipment may not, and the reflected power can damage the output stage. Test into an antenna or a dummy load, never into nothing.

### What high S W R really costs.

The reflected power isn't simply destroyed. It travels back down the line, reflects again at the transmitter end, and heads back up, losing a little more in the cable on every trip. So the main harm of a high S W R is increased loss in the transmission line, and less energy reaching the antenna. On a short run of low-loss line, a moderate S W R costs very little. On a long run of lossy coax at V H F, it can cost a lot.

Line loss also lowers the S W R reading at the station, because the reflected energy is weakened on its way back. Take an antenna with a true S W R of three to one, at the end of a line with three decibels of loss. It reflects a quarter of the power that reaches it. That reflection loses three decibels going up, and three more coming back, so the meter in the shack reads only about one point six seven to one. A suspiciously good S W R on a long, thin cable may simply mean the cable is eating the evidence.

## Idea two: matching one impedance to another.

Between two purely resistive impedances, the most power reaches the load when the load impedance equals the source impedance. Matching makes the antenna system look like the impedance the transmitter wants, usually fifty ohms.

### The antenna tuner.

An antenna tuner matches a transceiver to a mismatched antenna system by adding capacitive or inductive reactance, the frequency-dependent opposition of capacitors and coils. That cancels the antenna's own reactance and transforms its resistance. The simplest is the L network: most often one inductor in series and one capacitor to ground, both adjustable.

Modern solid-state transceivers are designed for fifty ohms, and reduce their power when they see much else. So an internal or external tuner is often used to let them deliver their rated power into a mismatched antenna system.

A tuner's limit is where it sits. It fixes the match on its radio side only. With the tuner beside the radio, only the short link from radio to tuner is matched, and the whole feedline from tuner to antenna still runs at a high S W R, with extra loss. With the tuner at the antenna's feed point, the whole feedline is matched.

So to minimize transmission line loss, the matching has to be done at the junction between the line and the antenna. And once an antenna is correctly matched to its line, the length of the line has no effect on the match.

### Transformers.

A transformer matches impedances with a turns ratio, and it can be designed to work over a wide bandwidth, unlike a tuned network that has to be readjusted when you change frequency. Impedance transforms by the square of the turns ratio, so it's the impedance ratio that gets quoted.

A folded dipole has a feed point impedance close to three hundred ohms. Feeding it with fifty ohm coax needs three hundred divided by fifty: a six to one impedance transformation.

An end-fed half-wave antenna has a very high feed point impedance, so it's matched to fifty ohm coax with a high-ratio transformer at the feed point.

And the balun is a close relative. It converts between balanced and unbalanced, and many baluns transform impedance at the same time.

## Common misconceptions.

Five beliefs that are wrong.

"Reflected power burns up the transmitter." Modern rigs fold back their power. The real cost is extra line loss.

"A low S W R in the shack proves the antenna is good." Line loss lowers the reading.

"A tuner at the radio fixes the antenna." It fixes what the radio sees. The feedline still carries the mismatch.

"An S W R of one point five to one needs fixing." It reflects four percent, little enough that most transceivers deliver full power into it.

And "change the coax length to fix S W R." On a correctly matched antenna, length has no effect. On a mismatched one, it changes the reading, not the problem.

## Practice.

Six quick questions. Try each one before the answer.

Question one. A purely resistive one hundred ohm antenna is fed with fifty ohm coax. What's the S W R, and what fraction of the power is reflected?

[pause 5]

Two to one. And two minus one, over two plus one, is one third. Squared, that's one ninth, about eleven percent.

Question two. Your S W R reading jumps around as the wind blows. What's the likely cause?

[pause 4]

An intermittent connection in the antenna system.

Question three. Why does line loss lower the S W R measured in the shack?

[pause 4]

The reflected energy is weakened on its way back, so the meter sees less of it.

Question four. For a purely resistive source and load, what load impedance delivers the most power?

[pause 4]

A load equal to the source impedance.

Question five. A fifty ohm line feeds a folded dipole of about three hundred ohms. What transformation ratio is needed?

[pause 4]

Three hundred divided by fifty: six to one.

Question six. Why put an antenna tuner at the feed point, instead of beside the radio?

[pause 4]

Less transmission line loss. The whole feedline runs matched.

## Quick recap.

When a load doesn't match the line, part of the power is reflected, and the forward and reflected waves form a fixed pattern along the line. S W R is the ratio of the highest voltage in that pattern to the lowest.

The fraction reflected is S W R minus one, over S W R plus one, squared: four percent at one point five to one, eleven percent at two to one, and a quarter at three to one.

An S W R meter compares forward and reflected voltage at one frequency. An antenna analyzer shows the S W R across a range of frequencies, which is what you need to adjust an antenna's length.

A high S W R adds loss in the line, and leaves less power for the antenna. Line loss also hides some of the reflection, so a lossy cable makes the reading in the shack look better than it is.

And a tuner cancels the antenna system's reactance with reactance of its own, while a transformer matches over a wide bandwidth. Matching at the antenna, not in the shack, keeps the line's loss lowest.

[pause 1]

A match depends on what the antenna presents at its feed point, and that depends on its length and shape. The next article, Dipoles and Verticals, covers the two basic antennas: how long to cut them, where they radiate, and what their feed impedances are.

That's the end of S W R and Matching.
