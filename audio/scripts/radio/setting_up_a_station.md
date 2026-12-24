---
title: Setting Up a Station
source: src/content/radio/setting_up_a_station.md
---

Flux and Filament. Radio, Station and Safety. Article one: Setting Up a Station.

[pause 1]

A high frequency station, for three to thirty megahertz, is a transceiver, an antenna, and a short row of boxes between them, each with one job. The order of that row matters more than any single box in it. This article is built on two ideas.

First, the chain. Every box between the radio and the antenna has one job, and its place in the line follows from that job.

Second, the controls. The signal you send is shaped at the operator's end, by the microphone, the speech processor and the key. And the noise you hear is shaped by the receiver's two noise tools.

Adjusting a transmitter on the air requires an Amateur Radio Operator Certificate with the right qualification for the band. Listening needs no certificate, and everything on the receive side here, from the noise blanker to the speaker, works on any radio you can tune.

## Idea one: the chain.

A typical H F station runs, in order: transceiver, low-pass filter, standing wave ratio meter, antenna tuner, antenna switch, and then one of several antennas, or a dummy load. Each box does one thing, and the order follows from what it does.

## The low-pass filter: closest to the transmitter.

The low-pass filter's job is to stop the transmitter's harmonics, the unwanted multiples of its frequency. An H F low-pass filter passes everything below about thirty megahertz, and stops the harmonics that land in the V H F range above it, where they'd reach television and F M broadcast receivers. A low harmonic can still fall inside H F, as three point five megahertz's second harmonic does, at seven megahertz.

Where it goes follows from the job: as close as possible to the transmitter's output, so that every harmonic the transmitter makes passes through it before it reaches a cable long enough to radiate.

With an external amplifier, the filter goes as close as possible to the amplifier's output. An amplifier makes harmonics of its own, so the filter has to follow the last stage that can create them.

And modern transceivers have a low-pass filter built in, on the output, for the same reason: to reduce harmonic emissions at the source. An external one adds attenuation, where a neighbour's television needs more.

## The S W R meter: right after the filter.

The S W R meter measures how well the antenna system matches the transmitter. In the chain, it goes right after the low-pass filter, on the transmitter side of the tuner, so that it reads the match the tuner is making. You adjust the tuner while watching the meter.

## The antenna tuner: making the match.

The antenna tuner adds inductive or capacitive reactance, to make a mismatched antenna system look like fifty ohms to the transmitter. That's what lets you use an antenna on a band it wasn't designed for, within limits. The tuner satisfies the radio, but the feedline beyond it still runs mismatched.

A modern transceiver's final amplifier is solid-state, designed for a fifty ohm load, and it cuts its own power when it sees much else. An antenna's impedance changes with frequency, so when you change frequency, especially by a large amount, the tuner may need readjusting. Many transceivers have an automatic tuner built in, for exactly this.

## The antenna switch and dummy load.

The antenna switch selects which antenna, or the dummy load, the station feeds. One switch lets a single transceiver use a dipole for forty metres and a vertical for twenty, without swapping connectors.

A dummy load is a non-inductive resistor, usually fifty ohms, that dissipates the R F energy as heat, instead of radiating it. It's where you test a transmitter, set the microphone gain, or tune an amplifier, without putting a signal on the air and interfering with anyone.

One warning: never transmit into nothing. Transmitting with the switch on an unused position, or into a disconnected or broken feedline, puts nearly all the power back into the transmitter. Modern rigs fold back their power to protect themselves; older and tube equipment can be damaged. Check the switch position before you key up.

## Idea two: the controls.

The chain carries the signal. The operator shapes it, first at the microphone and the key, and then on receive, with the noise controls.

## Microphones and gain.

Most amateur microphones are one of two types.

A dynamic microphone has a diaphragm that moves a coil in a magnetic field, which generates the audio voltage. Its internal parts are like a loudspeaker's, run in reverse.

An electret microphone is a permanently charged capacitor, whose plate moves with the sound. The charge needs no supply, but the tiny amplifier built into the capsule does: a little D C, usually from the transceiver, through the microphone connector.

Microphones differ in output level, and voices differ in loudness, so the microphone gain has to be set before you use a microphone with a transceiver for the first time. Most radios do this against their automatic level control meter, the ALC meter, ideally into a dummy load. Too much gain overmodulates the transmitter, and causes splatter.

## The speech processor.

A speech processor compresses the voice before it reaches the transmitter: loud syllables are held back, and quiet ones are brought up. On a single sideband transmitter, the output power follows the voice, so its peak envelope power is set by the loudest moment, and most of each sentence sits well below it.

A transmitter already at a hundred percent modulation can't raise its peak any further. What a processor changes is the average power. In an illustrative example, the average rises from about six percent of the peak to about sixteen. More of the voice sits near the peak, so more of the transmitter's capacity carries speech. Same peak, more of the time near it.

Properly adjusted, this improves intelligibility, especially for a weak signal in noise. Turned up too far, it distorts the voice and widens the signal, which is why excessive speech processing sits beside excessive microphone gain as a cause of splatter.

## VOX and transmit-receive switching.

A transceiver uses one antenna for both directions. Its transmit-receive switching connects the antenna to the receiver while listening, and to the transmitter while sending, and it protects the receiver from the transmitter's power.

Something has to tell it when to switch. Push-to-talk is a button on the microphone, or a foot switch. And voice-operated transmit, or vox, is a circuit that transmits automatically when you speak into the microphone, and returns to receive when you stop. It frees your hands, but it has to be adjusted, so that room noise, or the radio's own speaker, doesn't key the transmitter.

On C W, Morse sent by keying the carrier, the same switching can run fast enough to listen between your own dots and dashes. That's full break-in.

## Keys and keyers.

A straight key is a single switch: down for the length of each dot or dash, with all the timing done by hand. Most C W operators instead use paddles with an electronic keyer, which sends a stream of dots while one paddle is held, and dashes while the other is held.

The keyer helps form good characters by regulating the lengths of the dits and dahs, and the spaces between them, to the standard proportions: a dash is three dots. You choose the letters and the speed; it does the timing. The keyer owns the timing; you own the letters.

## Speakers, headphones, and noise.

On receive, the audio ends at a speaker or headphones. Headphones help most with weak signals in a noisy room. And before either, the receiver has two different tools for noise. Match the tool to the kind of noise.

The noise blanker recognizes high-amplitude, short-duration pulses, and blanks the receiver for each one. It's most effective against impulse noise: vehicle ignition, electric fences, some power-line arcing. Against steady noise it does nothing, and on a crowded band, strong signals can fool it into adding distortion of its own.

D S P noise reduction, digital signal processing, analyzes the characteristics of the noise and the signal, and removes part of the noise. It works on steady hiss and static. It can't separate noise from signal perfectly, so turned up hard, it makes voices sound watery.

## Common misconceptions.

"A tuner makes any antenna work well." It makes the transmitter happy. The antenna radiates no better, and the feedline between tuner and antenna still runs mismatched.

"The low-pass filter can go anywhere in the line." It belongs at the transmitter's output, or the amplifier's if there is one, before harmonics reach a cable that can radiate them.

"A speech processor raises my peak power." At a hundred percent modulation the peak is fixed; the processor raises the average.

And "the noise blanker fixes all noise." It's for short pulses. Steady hiss is a job for noise reduction.

## Practice.

Six quick questions. Try each one before the answer.

Question one. You add an external amplifier after your transceiver. Where does the low-pass filter go now?

[pause 4]

As close as possible to the amplifier's output. The amplifier can make harmonics too, so the filter has to follow it.

Question two. Why does the S W R meter go between the low-pass filter and the tuner, rather than after the tuner?

[pause 5]

It has to read the match the tuner is making, as the transmitter sees it, so it sits on the transmitter side of the tuner. You adjust the tuner while watching the meter.

Question three. You want to set your microphone gain without putting a signal on the air. What do you select on the antenna switch?

[pause 4]

The dummy load. It dissipates the R F as heat, instead of radiating it.

Question four. You move from seven point oh five megahertz to seven point two five, on a solid-state transceiver and an external tuner, and the radio cuts its power. What probably needs adjusting?

[pause 5]

The antenna tuner. The antenna's impedance changed with frequency, and the solid-state final amplifier reduces power when the match is poor.

Question five. Your S S B signal is fully modulated. What does switching on a properly adjusted speech processor change, and why does that help?

[pause 5]

It raises the average power, since the peak can't rise, so more of your voice sits near full output, and your signal is easier to understand through noise.

Question six. A neighbour's electric fence puts a regular tick, tick, tick on eighty metres. Which receiver control helps most?

[pause 4]

The noise blanker. The fence makes short, strong pulses: exactly what a blanker recognizes and removes.

## Quick recap.

An H F station runs from the transceiver, through a low-pass filter, an S W R meter, a tuner and an antenna switch, to the antennas or a dummy load, with one job for each box.

The low-pass filter goes right at the transmitter's output, or the amplifier's if there is one, and the S W R meter goes just after the filter.

A tuner lets an antenna work away from its design band, and with a solid-state transmitter, it needs retuning when you change frequency. A dummy load turns the transmitter's power into heat, instead of radiating it.

A dynamic microphone is built like a small loudspeaker. Set the microphone gain before you first transmit. A speech processor raises average power, and makes the voice easier to understand.

Transmit-receive switching lets one antenna serve both directions, vox switches to transmit when you speak, and an electronic keyer times Morse dots and dashes.

And a noise blanker removes short, strong pulses. D S P noise reduction works on steady noise, and removes part of it, rather than all.

[pause 1]

A station full of power supplies and transmitters needs rules about who touches what. Next comes Shack Safety: keeping others off your transmitter, the shock hazards inside the equipment, and what to do if someone is caught on a live circuit.

That's the end of Setting Up a Station.
