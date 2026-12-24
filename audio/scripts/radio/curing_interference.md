---
title: Curing Interference
source: src/content/radio/curing_interference.md
---

Flux and Filament. Radio, Station and Safety. Article four: Curing Interference.

[pause 1]

Many interference complaints end with an inexpensive filter, and a neighbour who's glad to have their television back. The ones that turn sour usually went wrong in the order of events: a filter fitted at the wrong end, a neighbour's equipment opened without asking, or a station that was never shown to be clean before anyone else was asked to do anything.

Why Interference Happens sorted every case by where the fault lives. A signal that's wrong is fixed at the source, and a signal that's right but too strong is fixed at the victim. This article follows the same rule, in the order the work should go.

First, at the source: make your own station clean, with a low-pass filter, ferrites, and a few habits.

Second, at the victim: stop R F from getting in, with the filter or choke that matches how it gets in.

And third, between people: work the complaint through with the neighbour, and know where I S E D fits.

A few terms from that article. The fundamental is the signal you mean to send, and harmonics are its whole-number multiples. Splatter is a voice signal spread too wide by overmodulation. Overload is a clean signal too strong for a receiver, and intermodulation is two strong signals mixing into a third. Field strength, in volts per metre, is how strong a signal is at a given place. And H F means the three to thirty megahertz bands; V H F the thirty to three hundred megahertz range above them.

## Filters, named for what they pass.

Every filter on the Basic exam is named for the frequencies it lets through, which is the opposite of how people tend to think about them. A low-pass filter passes low frequencies; what it stops are the high ones.

A low-pass filter passes frequencies below its cutoff frequency, and attenuates those above. A filter that attenuates everything above forty megahertz is a low-pass filter.

A high-pass filter is the reverse. A filter that attenuates everything below sixty megahertz is a high-pass filter.

A band-pass filter passes one range, and attenuates frequencies both above and below it.

And a band-reject filter attenuates one range, and passes everything else. A notch filter is a very narrow band-reject: ideally, it removes one frequency and passes all others.

How they work is reactance put to use. An inductor's reactance rises with frequency, and a capacitor's falls, so the same two parts can be arranged to pass either end of the spectrum.

In a pi-section low-pass filter, the signal passes through a series inductor, with a shunt capacitor to ground on each side of it. The series inductor is a high reactance to high frequencies, and the shunt capacitors are a low reactance to ground for them, so harmonics are both blocked and shorted away, while the low frequencies pass. Swap every inductor for a capacitor, and every capacitor for an inductor, and the same layout becomes a high-pass filter: series capacitors, a shunt inductor, and now the low frequencies are the ones stopped. Real filters cascade several sections for a steeper edge; these show the idea in its smallest form.

One rule applies to all of them. A filter is designed for a particular impedance, fifty ohms for amateur coax and seventy-five ohms for television, and it must match the line it's inserted in. A filter in a mismatched line reflects power, and neither filters well, nor passes the wanted signal cleanly.

The filters are the toolkit; the next two sections put each one where the fault is.

## Idea one: fix the source.

The first place to work is your own station, before any neighbour is asked for anything. A clean transmitter is the only position from which the conversation goes well.

## The low-pass filter at the transmitter.

An H F transmitter's harmonics land in the V H F range above it: the fifteen metre band's third harmonic sits in television channel three. A low-pass filter in the line between transmitter and antenna, with its cutoff just above the highest H F band, around thirty megahertz, passes every H F band untouched, and attenuates the V H F harmonics. It goes where the line is fifty ohms: directly after the transmitter, before any antenna tuner, so it sees the impedance it was designed for.

## Shielding, drive, and clean habits.

The rest of the source work is about not creating unwanted emissions in the first place.

Covers on, and screws tight. The case is part of the filtering.

Drive and microphone gain set by the meters. Overdriven stages make harmonics; too much microphone gain makes splatter.

The antenna away from the house. Field strength falls with distance, so an antenna farther from the neighbour's house, and higher than it, away from T V, telephone, and cable lines, delivers less to their equipment. I S E D's guidance for amateur stations gives the same advice, and notes that a transmitting antenna on an apartment balcony is not advisable.

Less power. It's often the cheapest cure of all. A station that's heard well at a hundred watts is often heard just as well at fifty, and the field next door drops by three decibels.

And a log: band, time, mode, and power for every session. When a complaint arrives, the log turns "it happens all the time" into a pattern you can match against the mechanisms.

## A ferrite on every cable.

Your own station's cables pick up R F too, and common-mode current on them can bring R F into the house wiring. That's where the ferrite choke comes in, on both sides of the fence.

A ferrite core clipped around a whole cable sees the currents in both conductors at once. The wanted signal travels in differential mode, out on one wire and back on the other, so its magnetic fields cancel in the core, and the ferrite has no effect on it. R F picked up by the cable flows in common mode, the same direction on every conductor, so its fields add in the core, and meet a high impedance: the same choke action as the choke balun on a feedline. The core only sees current that isn't cancelled by its return.

Several turns of the cable through the core raise that impedance. The right ferrite material for the frequency matters too, which is why mixes are sold by frequency range.

On your side, ferrites go on the microphone cable, the power leads, the computer's U S B cable, and the feedline where it enters the house. An AC line filter on the station's power is the same idea built as a filter. It's a low-pass filter, passing sixty hertz power, and stopping R F in both directions.

With the station clean, anything still wrong next door is the victim's problem to solve, though rarely theirs to solve alone.

## Idea two: fix the victim.

At the victim, the right cure follows from the mechanism. Each one gets in a different way, so each needs a different barrier.

## Overload: a filter ahead of the receiver.

A television overloaded by an H F transmitter needs the H F signal kept out of its front end, while its own channels go through. A high-pass filter at the T V's antenna input does exactly that, and it's the first thing to try. If the overload comes from a broadcast or commercial station rather than an amateur, the logic is the same: put a filter at the receiver that passes what it should hear, and stops the rest.

For an amateur receiver, the choice depends on what's doing the overloading.

Other services on nearby bands, such as land-mobile transmitters overloading a two metre receiver: a band-pass filter for the amateur band.

Several stations on different bands at one site, such as a club field day with one station per band: a band-pass filter for each receiver's band.

One strong signal in a known range, such as a high-power H F broadcaster in the thirty-one metre band, spilling into forty and thirty metre reception: a band-reject filter for that range.

One strong signal very close to your frequency: a notch filter.

And a wideband receiver hearing signals that belong far higher up, such as a low-cost software-defined radio showing V H F stations on its H F dial: a low-pass filter keeps the strong V H F signals out of its front end.

Intermodulation gets the same treatment. Two strong signals can't mix in a front end they never reach, so the cure is a suitable filter at the receiver.

## Audio rectification: ferrites and short leads.

Audio equipment rectifies R F picked up on its leads, so the cure is to stop the leads acting as antennas.

Ferrite cores on the speaker leads, power cord, and interconnects, with the cable wound through several times.

Shorter leads. At H F, a lead that's only a small fraction of a wavelength long is a poor antenna, so shortening it helps. Coiled-up surplus length on a speaker lead is still an antenna.

And shielded audio cable in place of bare speaker wire, and, if those don't do it, an audio filter at the speaker terminals.

I S E D's own self-help page for audio equipment gives an owner the same steps, plus a test that finds the entry point. Disconnect every accessory, and reconnect one at a time. And if the volume control has no effect, disconnect the speaker wires and listen on headphones. If the interference disappears, it was coming in on the speaker leads.

## Telephones.

A telephone that picks up a transmitter is rectifying R F the same way. The fix is a modular plug-in R F I filter, installed close to the telephone itself rather than where the line enters the house, so the long cord between them can't pick up R F again after the filter.

## The quarter-wave stub.

One cure costs nothing but a length of coax. A transmission line a quarter-wavelength long, open at the far end, reflects that open circuit back to its input as a short circuit, at that one frequency. Tee it onto a T V feedline, and it shorts out the one frequency it's cut for, a notch, while every other frequency passes. The open end becomes a short a quarter-wave away, at one frequency only.

The length has to account for the cable's velocity factor. To trap a twenty-one point two megahertz signal with solid-polyethylene coax, velocity factor point six six: the wavelength is three hundred divided by twenty-one point two, fourteen point one five metres. A quarter of it is three point five three eight metres. And times point six six gives two point three three metres.

The notch is narrow, so cut the stub a little long and trim it while watching the result, or measure it with an antenna analyzer. On a seventy-five ohm T V line, use seventy-five ohm coax for the stub, and remember that a stub cut for one band does nothing for the others.

One warning: never open someone else's equipment. Every cure on the victim's side belongs to the victim. A neighbour's television, stereo, or telephone is theirs. Opening it can void a warranty, expose you to its mains voltages, and make you responsible for every fault it develops afterward. Offer filters, offer to show how they fit, and let the owner, or a technician they choose, install them. Plug-in filters and clip-on ferrites exist precisely so nobody has to open anything.

Filters cure the equipment. The complaint itself is a conversation, and it has an order too.

## Idea three: working it through.

Interference is a technical problem wrapped in a relationship. Taken in order, the steps keep the relationship intact while the technical problem gets solved.

One: check your own home first. If your own television and stereo suffer, you've found the problem with nobody else involved, and every cure you find works next door too. If they don't, you have evidence your station is clean.

Two: make your station clean. Low-pass filter, covers, ferrites, sensible power, and the log. Do it before the first conversation, not after.

Three: listen, then test together. Which device, when, on which bands? Arrange a test: you transmit on each band in turn while the neighbour watches, and the pattern points straight at a mechanism.

Four: filters at their end, chosen to match the mechanism, offered rather than imposed.

I S E D's role comes last. Its interference page explains that its Spectrum Management district offices review a report, "determine whether the interference is harmful, and take appropriate action." Harmful interference, as the Radiocommunication Act defines it, is interference that endangers a safety-related system, or significantly degrades, obstructs, or repeatedly interrupts equipment. I S E D's guidance for amateur stations adds that it "does not investigate general household or business interference," and that "many consumer devices must accept interference, as may be written on their label or in their manual."

For radio-sensitive equipment, I S E D can perform "on-premises field strength measurements to resolve disputes," and that's where EMCAB two decides who is responsible. Above its field-strength criterion of one point eight three volts per metre, the transmitter; below it, the equipment's lack of immunity. Even when the measurement favours you, the cure is still a filter at the neighbour's equipment. And a station owner who has already done steps one to four is the one the neighbour is glad to have next door.

That's how the good endings happen: a clean station first, the right filter at the right end, and nobody's equipment opened without asking.

## Common misconceptions.

"A low-pass filter on my transmitter will fix the T V." Only if the problem is a harmonic. Overload and audio rectification come from your clean fundamental, which a low-pass filter passes untouched.

"A low-pass filter stops low frequencies." Filters are named for what they pass. A low-pass filter stops the high ones.

"If the field strength is below EMCAB two's line, it's not my concern." It decides responsibility, not whether you help. The neighbour still has a problem your signal is part of.

"Coiling up the extra speaker wire shortens it." The wire is still there, still an antenna. Cut it to length.

And "a filter is a filter: impedance doesn't matter." A filter in a mismatched line reflects power, and doesn't filter as designed. Fifty ohms for amateur coax, seventy-five ohms for T V.

## Practice.

Six quick questions. Try each one before the answer.

Question one. A filter passes everything below thirty-two megahertz, and attenuates everything above it. What type is it, and where in an H F station would you put it?

[pause 5]

Low-pass. In the fifty ohm line directly after the transmitter, before any tuner, so it passes every H F band, and attenuates V H F harmonics.

Question two. A neighbour's over-the-air T V breaks up whenever you transmit, on any H F band. Your own T V is fine, and your low-pass filter is in place. What do you suggest first?

[pause 5]

A high-pass filter at the neighbour's T V antenna input. Interference on every band is overload from your fundamental, so the fix is at the victim, and a high-pass filter passes the T V channels while stopping H F.

Question three. You need an open quarter-wave stub to notch fourteen point two megahertz, using coax with a velocity factor of point six six. How long, to the nearest centimetre?

[pause 8]

The wavelength is three hundred divided by fourteen point two, twenty-one point one three metres. A quarter is five point two eight two metres. Times point six six gives three point four nine metres. Cut it a little long, and trim.

Question four. A neighbour hears your single sideband voice, muffled, through their stereo speakers, whatever the volume setting. Name three fixes, in the order you'd suggest them.

[pause 6]

It's audio rectification on the speaker leads. Ferrite cores, with the leads wound through them. Shorter leads: cut, not coiled. And shielded cable, or an audio filter at the speaker terminals. The owner fits them.

Question five. A strong signal sits just three kilohertz from the station you're trying to copy. Which filter type is made for that?

[pause 4]

A notch filter: a very narrow band-reject, that removes one frequency and passes everything else.

Question six. Why does a telephone R F I filter belong next to the telephone, rather than where the line enters the house?

[pause 5]

The cord between the entry point and the phone is itself an antenna. A filter at the phone stops R F after the last length of wire that could pick it up.

## Quick recap.

Filters are named for what they let through. A low-pass passes below its cutoff, a high-pass above it, and a band-pass a range between. A band-reject filter stops a range, and a notch stops a single frequency.

A clean station has a low-pass filter after the transmitter to stop harmonics, its covers on, drive and microphone gain set by the meters, and its antenna away from the house. Lower power, and a log of what happened, help too.

A ferrite choke stops common-mode R F travelling on the outside of a cable, while the wanted signal inside passes. Several turns through the core raise its impedance.

At the victim, a high-pass filter at a T V cures overload, a band-pass or notch filter helps other receivers, ferrites and shorter leads cure audio equipment, and a plug-in filter goes at the telephone. The equipment's owner is the one who installs them.

And the order: check your own home first, make your station clean, then test together with the neighbour, before filters go on their equipment. I S E D steps in for harmful interference, and EMCAB two decides who is responsible.

[pause 1]

That completes Station and Safety. Next comes Digital Modes, which puts data on the air with the same S S B transmitter, where clean audio matters just as much as it does on voice.

That's the end of Curing Interference.
