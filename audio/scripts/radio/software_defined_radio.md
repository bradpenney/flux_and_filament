---
title: Software-Defined Radio
source: src/content/radio/software_defined_radio.md
---

Flux and Filament. Radio, Digital Modes and S D R. Article two: Software-Defined Radio.

[pause 1]

The cheapest wideband receiver most people can buy began as a television tuner. Mass-produced U S B dongles for digital T V, built on Realtek's R T L twenty-eight thirty-two U chip, turned out to give direct access to the raw radio samples inside them. Custom software made the T V stick a receiver covering, in its common form, twenty-four to one thousand seven hundred and sixty-six megahertz, for about thirty U S dollars. It's called an R T L S D R, after the chip, and it can't transmit.

What it demonstrates is the idea behind every software-defined radio. Three ideas cover it.

First, the hardware stops at samples. The radio tunes to a slice of spectrum and digitizes it; software does the filtering and demodulation a hardware receiver does with circuits.

Second, the sample rate sets the view. How fast the samples come decides how wide a slice is seen at once, and how many bits each sample has decides how weak a signal can sit beside a strong one.

And third, the waterfall shows the slice. A scrolling picture of frequency against time makes a band's activity visible at a glance.

## Idea one: the hardware stops at samples.

A conventional receiver, the superheterodyne, is a chain of circuits: amplify, mix down to an intermediate frequency, filter, detect. Each stage is built for its job, and changing the filter width or the mode means switching in different hardware.

An S D R keeps only the front of that chain. Its tuner mixes a slice of spectrum down, just as a superhet's mixer does, and an analog-to-digital converter, an ADC, samples it. From there, the radio is a program. As r t l dash s d r dot com puts it, components "such as modulators, demodulators and tuners are traditionally implemented in analogue hardware components," and modern computers and converters let them be "implemented in software instead." A new mode, a narrower filter, or a decoder for some data signal is a change in software. The front end still mixes the signal down; everything after the converter is a program.

## I Q samples.

The samples come in pairs, called I Q: an in-phase value, I, and a quadrature value, Q, taken a quarter-cycle apart. One number at each instant gives the strength of the signal. Two, a quarter-cycle apart, also give its phase, so the software can tell a signal just above the tuned frequency from one just below it. That's why an S D R's display is centred on the frequency it's tuned to, with signals spread out on both sides. It also keeps the data rate manageable: an I Q capture is sampled at a rate set by the width of the slice, not by the radio frequency itself.

## Idea two: the sample rate sets the view.

Two numbers describe what a sampled slice can show: how wide it is, and how much difference in strength it can hold.

## Sample rate and bandwidth.

With I Q sampling, the width of spectrum on screen equals the sample rate. The R T L S D R's maximum is three point two million samples per second. But at that rate it drops samples, and two point five six million is the highest that doesn't. A common setting is two point four million samples per second, which shows a two point four megahertz slice: one point two megahertz either side of the tuned frequency, more than half of the four megahertz wide two metre band, at once.

## Bits and dynamic range.

Each sample is a number from the ADC, and the trade is simple: more bits, finer steps. The R T L S D R's ADC has eight bits, two hundred and fifty-six steps, with an effective resolution estimated at about seven bits.

Coarse steps limit the dynamic range: the spread between the strongest and weakest signals the radio can handle at once. A strong local station in the slice uses up the steps, and a weak one beside it can disappear into them. More expensive receivers, the Airspy and the S D R play, use twelve-bit converters, and wider slices, of ten and eight megahertz.

## Idea three: the waterfall shows the slice.

An S D R program usually shows two things above its audio. A spectrum, signal strength against frequency right now. And below it, a waterfall: the same spectrum recorded row by row and scrolled downward, with strength shown as brightness or colour. The spectrum shows the present; the waterfall shows the recent past.

Picture a two point four megahertz slice of the two metre band, tuned to a hundred and forty-five point four, showing a hundred and forty-four point two to a hundred and forty-six point six. Short bursts at a hundred and forty-four point three nine oh are APRS packets. A long bar near a hundred and forty-five point two seven is a repeater output carrying conversations. And a short mark at a hundred and forty-six point five two oh is a call on the simplex calling frequency.

Reading a waterfall is mostly recognizing shapes. A packet station's bursts are short dots. A repeater carrying a conversation draws a bar as long as each transmission. On the H F bands, the digital modes appear as their own shapes, F T eight's narrow fifty hertz signals lined up in their fifteen-second periods.

Clicking a signal tunes the demodulator to it. That's the practical advantage over a hardware receiver. Instead of tuning across a band hoping to land on something, you see where the activity is, and go straight to it.

## A first receiver.

An R T L S D R is the usual place to start. The common tuner chips, Rafael Micro's R eight twenty T, R eight sixty, and R eight twenty-eight D, cover twenty-four to one thousand seven hundred and sixty-six megahertz. Below twenty-four megahertz, the H F bands need a dongle with added hardware for it, such as the R T L S D R Blog V three and V four. The input is about seventy-five ohms, since it was designed for T V. On fifty ohm coax, the mismatch loss is under point one eight decibels, small enough to ignore.

Among its uses: V H F amateur radio and APRS packets; aircraft positions from ADS B, Automatic Dependent Surveillance Broadcast; ships' positions from AIS, the Automatic Identification System; F M broadcast; and as a panadapter beside a conventional radio.

In Canada, listening needs no certificate. What the law restricts is using or repeating what you hear. Section nine, subsection two of the Radiocommunication Act makes it an offence to intercept and divulge, or make use of, a radiocommunication without the sender's or intended receiver's permission, with broadcasting exempt.

## Common misconceptions.

Four beliefs about S D Rs that don't hold.

"An S D R has no analog parts." It still has a tuner that amplifies and mixes the signal down before the ADC; only what comes after is software.

"A higher sample rate is always better." It widens the view, but the R T L S D R drops samples above two point five six million per second, and dropped samples spoil decoding.

"An R T L S D R can transmit." It can't; it's a receiver only.

And "if I can receive it, I can share it." Hearing is allowed. Using or divulging a non-broadcast radiocommunication without permission is an offence under section nine, subsection two.

## Practice.

Four questions on sampling and the waterfall. Try each one before the answer.

Question one. An R T L S D R is tuned to a hundred and forty-five point oh megahertz, with a sample rate of two point four million samples per second. What frequencies appear on the waterfall?

[pause 6]

A hundred and forty-three point eight, to a hundred and forty-six point two megahertz. With I Q sampling, the slice is as wide as the sample rate, two point four megahertz, centred on the tuned frequency: one point two either side.

Question two. Why not run the R T L S D R at its maximum, three point two million samples per second, to see more of the band?

[pause 4]

It drops samples at that rate. Two point five six million is the highest rate that doesn't. Dropped samples are fine for looking at a spectrum, but they corrupt anything being demodulated or decoded.

Question three. A weak station is audible on a conventional radio, but on the R T L S D R it vanishes whenever a strong local repeater in the same slice is transmitting. Why?

[pause 5]

Dynamic range. The R T L S D R's eight-bit converter has only two hundred and fifty-six steps, about seven effective bits. The strong signal sets the scale, and the weak one is too small to register in those coarse steps. A twelve-bit S D R, or tuning so the strong signal falls outside the slice, helps.

Question four. Can a standard R T L S D R with an R eight twenty T tuner receive F T eight on fourteen point oh seven four megahertz?

[pause 4]

Not on its own. The tuner's range starts at twenty-four megahertz, and fourteen point oh seven four is below it. H F reception needs a dongle with added hardware for it, such as the R T L S D R Blog V three or V four, or an upconverter.

## Quick recap.

In a software-defined radio, the tuner picks a slice, and the ADC samples it. Filtering, demodulation and display are software.

I Q samples come in pairs, a quarter-cycle apart, and carry phase as well as strength, so the display is centred on the tuned frequency, with signals on both sides.

The slice is as wide as the sample rate. For the R T L S D R: three point two million samples per second at most, two point five six million without dropped samples, and two point four million a common setting.

Eight bits, about seven effective, limit dynamic range: a strong signal can bury a weak one in the same slice. Twelve-bit S D Rs do better.

A waterfall puts frequency across, time scrolling down, and strength as brightness. Packets show as dots, and conversations as bars.

And the R T L S D R covers twenty-four to one thousand seven hundred and sixty-six megahertz with the common tuners, costs about thirty U S dollars, receives only, and has a seventy-five ohm input. Listening needs no certificate; using or divulging what you hear is restricted by section nine, subsection two.

[pause 1]

Tuned to a hundred and forty-four point three nine megahertz, an S D R shows the short bursts of APRS, the packet radio that broadcasts positions and messages to everyone in range. Next comes APRS, which reads them field by field.

That's the end of Software-Defined Radio.
