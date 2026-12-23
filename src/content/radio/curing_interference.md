---
date: "2026-12-07 16:00"
title: "Curing Interference: Filters, Ferrites, and Neighbours"
description: "How hams cure interference: low-pass, high-pass, band-pass and notch filters, ferrite chokes, quarter-wave stubs, and working it through with a neighbour."
heading: "Curing Interference: Filters, Ferrites, and Neighbours"
level: Beginner
deck:
  file: /downloads/radio/curing_interference.apkg
  cards: 13
  blurb: "Low-pass, high-pass, band-pass, and notch filters, ferrite chokes, the quarter-wave stub, and working a complaint through with a neighbour and ISED."
  detail: "12 concept cards and 1 practice problem. They join your *Flux & Filament* deck under *Radio*, in *Station & Safety*, beside the cards from any other article you've added."
section: radio
---

<!-- Converted from exploring_radio/docs/curing_interference.md by tools/convert.py. -->

:::about
The second article in the **[Station & Safety](/radio/station_and_safety/)** topic, after [Why Interference Happens](/radio/why_interference_happens/). Covers Basic exam section B-008 (Interference and Suppression), topic B-008-005 and the cures in B-008-001 and B-008-002. Before this: [Why Interference Happens](/radio/why_interference_happens/), [Reactance and Impedance](/radio/reactance_and_impedance/), and [Feedlines](/radio/feedlines/).
:::

Many interference complaints end with an inexpensive filter and a neighbour who's glad to have their television back. The ones that turn sour usually went wrong in the order of events: a filter fitted at the wrong end, a neighbour's equipment opened without asking, or a station that was never shown to be clean before anyone else was asked to do anything.

[Why Interference Happens](/radio/why_interference_happens/) sorted every case by where the fault lives: a signal that's wrong is fixed at the source, and a signal that's right but too strong is fixed at the victim. This article follows the same rule, in the order the work should go:

1. **At the source:** make your own station clean, with a low-pass filter, ferrites, and a few habits.
2. **At the victim:** stop RF (radio-frequency energy) from getting in, with the filter or choke that matches how it gets in.
3. **Between people:** work the complaint through with the neighbour, and know where Innovation, Science and Economic Development Canada (ISED) fits.

The terms below come from that article. The **fundamental** is the signal you mean to send, and **harmonics** are its whole-number multiples; **splatter** is a voice signal spread too wide by overmodulation. **Overload** is a clean signal too strong for a receiver, and **intermodulation** is two strong signals mixing into a third. **Field strength**, in volts per metre, is how strong a signal is at a given place, and HF means the 3 to 30 MHz bands, VHF the 30 to 300 MHz range above them.

## Filters, Named for What They Pass

Every filter on the Basic exam is named for the frequencies it lets **through**, which is the opposite of how people tend to think about them. A low-pass filter passes low frequencies; what it stops are the high ones.

<figure>
  <img src="/images/radio/curing_interference/filter_shapes.svg" alt="Four filter shapes, named for what they let through. A low-pass filter passes below its cutoff: at the transmitter, HF goes through and VHF harmonics are stopped. A high-pass filter passes above its cutoff: at the TV, the TV channels go through and HF is stopped. A band-pass filter passes one range only: one band per receiver, at a field day or a crowded site. A band-reject filter stops one range and a notch filter one frequency: one strong signal close to yours." width="900" loading="lazy">
  <figcaption>Computed filter shapes (5th-order Butterworth), not any product's response.</figcaption>
</figure>

- **Low-pass:** passes frequencies below its **cutoff frequency** and attenuates those above. A filter that attenuates everything above 40 MHz is a low-pass filter.
- **High-pass:** the reverse. A filter that attenuates everything below 60 MHz is a high-pass filter.
- **Band-pass:** passes one range and attenuates frequencies both above and below it.
- **Band-reject:** attenuates one range and passes everything else. A **notch** filter is a very narrow band-reject: ideally it removes one frequency and passes all others.

How they work is [Reactance and Impedance](/radio/reactance_and_impedance/) put to use. An inductor's reactance rises with frequency and a capacitor's falls, so the same two parts can be arranged to pass either end of the spectrum.

<figure>
  <img src="/images/radio/schematics/low_pass_pi.svg" alt="A pi-section low-pass filter: the signal from the transmitter passes through a series inductor to the antenna, with a shunt capacitor to ground on each side of it." width="520" loading="lazy">
  <figcaption>Low-pass: series inductor, shunt capacitors. High frequencies are blocked in line and shorted to ground.</figcaption>
</figure>

<figure>
  <img src="/images/radio/schematics/high_pass_t.svg" alt="A T-section high-pass filter: the signal from the TV antenna passes through two series capacitors to the TV input, with a shunt inductor to ground at the junction between them." width="520" loading="lazy">
  <figcaption>High-pass: the mirror image. Series capacitors, shunt inductor, and now the low frequencies are the ones stopped.</figcaption>
</figure>

In the low-pass filter, the series inductor is a high reactance to high frequencies and the shunt capacitors are a low reactance to ground for them, so harmonics are both blocked and shorted away while the low frequencies pass. Swap every inductor for a capacitor and every capacitor for an inductor, and the same layout becomes a high-pass filter. Real filters cascade several sections for a steeper edge; these show the idea in its smallest form.

One rule applies to all of them. A filter is designed for a particular impedance, 50 Ω for amateur coax and 75 Ω for television, and it must **match the line it's inserted in**. A filter in a mismatched line reflects power, as [SWR and Matching](/radio/swr_and_matching/) describes, and neither filters well nor passes the wanted signal cleanly.

The filters are the toolkit; the next two sections put each one where the fault is.

## Idea One: Fix the Source

The first place to work is your own station, before any neighbour is asked for anything. A clean transmitter is the only position from which the conversation goes well.

### The Low-Pass Filter at the Transmitter

A high-frequency (HF, 3–30 MHz) transmitter's harmonics land in the very high frequency (VHF) range above it: the 15 m band's third harmonic sits in television (TV) channel 3. A **low-pass filter** in the line between transmitter and antenna, with its cutoff just above the highest HF band (around 30 MHz), passes every HF band untouched and attenuates the VHF harmonics. It goes where the line is 50 Ω: directly after the transmitter, before any antenna tuner, so it sees the impedance it was designed for.

### Shielding, Drive, and Clean Habits

The rest of the source work is about not creating unwanted emissions in the first place:

- **Covers on and screws tight.** The case is part of the filtering ([Why Interference Happens](/radio/why_interference_happens/#shielding-why-the-covers-stay-on) has the reason).
- **Drive and microphone gain set by the meters.** Overdriven stages make harmonics; too much microphone gain makes splatter.
- **The antenna away from the house.** Field strength falls with distance, so an antenna farther from the neighbour's house and higher than it, away from TV, telephone, and cable lines, delivers less to their equipment. ISED's [guidance for amateur stations](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/safety-and-compliance/cutting-through-interference-amateur-and-citizen-band-cb-radios) (modified 2025-10-24) gives the same advice and notes that a transmitting antenna on an apartment balcony is not advisable.
- **Less power.** Often the cheapest cure of all: a station that's heard well at 100 W is often heard just as well at 50 W, and the field next door drops by 3 dB.
- **A log.** Band, time, mode, and power for every session. When a complaint arrives, the log turns "it happens all the time" into a pattern you can match against the mechanisms.

### A Ferrite on Every Cable

Your own station's cables pick up RF too, and common-mode current on them can bring RF into the house wiring. That's where the ferrite choke comes in, on both sides of the fence.

<figure>
  <img src="/images/radio/curing_interference/ferrite.svg" alt="Why a ferrite stops RF on a cable but not the signal in it. Differential mode, the wanted signal, has equal and opposite currents on the two wires: their fields cancel in the ferrite core, so there is no choking and the signal passes. Common mode, picked-up RF, flows the same direction on both wires: the fields add in the core, giving a high impedance that blocks the RF. Winding the cable through the core several times raises the choking impedance." width="900" loading="lazy">
  <figcaption>The core only sees current that isn't cancelled by its return.</figcaption>
</figure>

A ferrite core clipped around a whole cable sees the currents in both conductors at once. The wanted signal travels in **differential mode**, out on one wire and back on the other, so its magnetic fields cancel in the core and the ferrite has no effect on it. RF picked up by the cable flows in **common mode**, the same direction on every conductor, so its fields add in the core and meet a high impedance, the same choke action as the [choke balun](/radio/feedlines/#balanced-and-unbalanced-the-balun) on a feedline. Several turns of the cable through the core raise that impedance; the right ferrite material for the frequency matters too, which is why mixes are sold by frequency range.

On your side, ferrites go on the microphone cable, the power leads, the computer's USB cable, and the feedline where it enters the house. An **AC line filter** on the station's alternating-current (AC) power is the same idea built as a filter: it's a **low-pass** filter, passing 60 Hz power and stopping RF in both directions.

With the station clean, anything still wrong next door is the victim's problem to solve, though rarely theirs to solve alone.

## Idea Two: Fix the Victim

At the victim, the right cure follows from the mechanism. Each one gets in a different way, so each needs a different barrier.

<figure>
  <img src="/images/radio/curing_interference/where_fixes_go.svg" alt="Where each fix goes. Your station, stopping what shouldn't leave: the transceiver with covers on, a low-pass filter to take out harmonics, then the tuner and antenna with a balun, away from the house; an AC line filter, a low-pass for RF, on the station power and ferrites on every cable; and operating habits: power turned down, the antenna higher and farther, and a log of band, time and mode. This proves your station clean before you ask anything of anyone. The neighbour's side, stopping what shouldn't enter: a high-pass filter between the TV antenna or cable and the television for overload; ferrites on the speaker leads, and shorter leads, for a stereo's audio rectification; a modular plug-in RFI filter at the telephone itself. The owner installs it, or a technician they choose. Never open someone else's equipment." width="900" loading="lazy">
  <figcaption>Two sides, two jobs: stop what shouldn't leave, and stop what shouldn't enter.</figcaption>
</figure>

### Overload: A Filter Ahead of the Receiver

A television overloaded by an HF transmitter needs the HF signal kept out of its front end while its own channels go through. A **high-pass filter** at the TV's antenna input does exactly that, and it's the first thing to try. If the overload comes from a broadcast or commercial station rather than an amateur, the logic is the same: put a filter at the receiver that passes what it should hear and stops the rest.

For an amateur receiver the choice depends on what's doing the overloading:

- **Other services on nearby bands** (land-mobile transmitters overloading a 2 m receiver): a **band-pass** filter for the amateur band.
- **Several stations on different bands at one site** (a club field day with one station per band): a **band-pass** filter for each receiver's band.
- **One strong signal in a known range** (a high-power HF broadcaster in the 31 m band spilling into 40 m and 30 m reception): a **band-reject** filter for that range.
- **One strong signal very close to your frequency:** a **notch** filter.
- **A wideband receiver hearing signals that belong far higher up** (a low-cost software-defined radio, SDR, receiver showing VHF stations on its HF dial): a **low-pass** filter keeps the strong VHF signals out of its front end.

Intermodulation gets the same treatment. Two strong signals can't mix in a front end they never reach, so the cure is a suitable filter at the receiver.

### Audio Rectification: Ferrites and Short Leads

Audio equipment rectifies RF picked up on its leads, so the cure is to stop the leads acting as antennas:

- **Ferrite cores** on the speaker leads, power cord, and interconnects, with the cable wound through several times.
- **Shorter leads.** At HF, a lead that's only a small fraction of a wavelength long is a poor antenna, so shortening it helps. Coiled-up surplus length on a speaker lead is still an antenna.
- **Shielded audio cable** in place of bare speaker wire, and, if those don't do it, an audio filter at the speaker terminals.

ISED's own [self-help page for audio equipment](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/safety-and-compliance/cutting-through-interference-audio-recording-and-stereo-equipment) (modified 2025-10-24) gives an owner the same steps, plus a test that finds the entry point: disconnect every accessory and reconnect one at a time, and if the volume control has no effect, disconnect the speaker wires and listen on headphones. If the interference disappears, it was coming in on the speaker leads.

### Telephones

A telephone that picks up a transmitter is rectifying RF the same way. The fix is a **modular plug-in RFI (radio-frequency interference) filter**, installed close to the telephone itself rather than where the line enters the house, so the long cord between them can't pick up RF again after the filter.

### The Quarter-Wave Stub

One cure costs nothing but a length of coax. A transmission line a quarter-wavelength long, open at the far end, reflects that open circuit back to its input as a **short circuit**, at that one frequency. Tee it onto a TV feedline and it shorts out the one frequency it's cut for, a notch, while every other frequency passes.

<figure>
  <img src="/images/radio/curing_interference/stub.svg" alt="A quarter-wave stub: a length of coax teed onto the TV feedline with its far end open. At 21.2 megahertz the voltage along the stub is a maximum at the open end and zero at the tee, so the stub looks like a short there and the 21.2 megahertz signal is shorted out, while TV frequencies pass. The worked length: the wavelength is 300 divided by 21.2, 14.15 metres; a quarter of it is 3.538 metres; times 0.66 for solid polyethylene coax gives 2.33 metres. Trim with an analyzer, because the notch is sharp." width="900" loading="lazy">
  <figcaption>The open end becomes a short a quarter-wave away, at one frequency only.</figcaption>
</figure>

The length has to account for the cable's [velocity factor](/radio/feedlines/#velocity-factor). To trap a 21.2 MHz signal with solid-polyethylene coax (velocity factor 0.66):

$$
\lambda = \frac{300}{21.2} = 14.15\text{ m} \qquad \frac{\lambda}{4} = 3.538\text{ m} \qquad 3.538 \times 0.66 = 2.33\text{ m}
$$

The notch is narrow, so cut the stub a little long and trim it while watching the result, or measure it with an antenna analyzer. On a 75 Ω TV line, use 75 Ω coax for the stub, and remember that a stub cut for one band does nothing for the others.

:::warning[Never Open Someone Else's Equipment]
Every cure on the victim's side belongs to the victim. A neighbour's television, stereo, or telephone is theirs: opening it can void a warranty, expose you to its mains voltages, and make you responsible for every fault it develops afterward. Offer filters, offer to show how they fit, and let the owner (or a technician they choose) install them. Plug-in filters and clip-on ferrites exist precisely so nobody has to open anything.
:::

Filters cure the equipment. The complaint itself is a conversation, and it has an order too.

## Idea Three: Working It Through

Interference is a technical problem wrapped in a relationship. Taken in order, the steps keep the relationship intact while the technical problem gets solved.

<figure>
  <img src="/images/radio/curing_interference/process.svg" alt="Working through a complaint, in order. In your home: first check your own equipment, since a cure at home costs no neighbour anything; then make your station clean with a low-pass filter, covers on, ferrites and a log. With the neighbour: listen, then test together, noting when, which bands and which device; then filters at their end, which they choose and install, or approve. ISED: a district office deals with harmful interference only and can measure on site; EMCAB-2 decides responsibility, above 1.83 volts per metre the transmitter, below it the device. Most complaints end in the second lane, with a filter and a neighbour on good terms." width="900" loading="lazy">
  <figcaption>Clean at home first, then together with the neighbour, and ISED only when it's needed.</figcaption>
</figure>

1. **Check your own home first.** If your own television and stereo suffer, you've found the problem with nobody else involved, and every cure you find works next door too. If they don't, you have evidence your station is clean.
2. **Make your station clean.** Low-pass filter, covers, ferrites, sensible power, and the log. Do it before the first conversation, not after.
3. **Listen, then test together.** Which device, when, on which bands? Arrange a test: you transmit on each band in turn while the neighbour watches, and the pattern points straight at a mechanism ([the first question](/radio/why_interference_happens/#the-first-question-when-does-it-happen)).
4. **Filters at their end,** chosen to match the mechanism, offered rather than imposed.

ISED's role comes last. Its [interference page](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/safety-and-compliance/interference) (modified 2025-08-22) explains that its Spectrum Management district offices review a report, "determine whether the interference is harmful, and take appropriate action." Harmful interference, as the Radiocommunication Act defines it and [What You May Say](/radio/what_you_may_say/#sharing-the-bands-interference) covers, is interference that endangers a safety-related system or significantly degrades, obstructs, or repeatedly interrupts equipment. ISED's guidance for amateur stations adds that it "does not investigate general household or business interference," and that "many consumer devices must accept interference, as may be written on their label or in their manual."

For radio-sensitive equipment, ISED can perform "on-premises field strength measurements to resolve disputes," and that's where [EMCAB-2](/radio/antennas_and_neighbours/#interference-complaints-emcab-2) decides who is responsible: above its field-strength criterion, the transmitter; below it, the equipment's lack of immunity. Even when the measurement favours you, the cure is still a filter at the neighbour's equipment, and a station owner who has already done steps 1 to 4 is the one the neighbour is glad to have next door.

That's how the opening's good endings happen: a clean station first, the right filter at the right end, and nobody's equipment opened without asking.

## Common Misconceptions

- **"A low-pass filter on my transmitter will fix the TV."** Only if the problem is a harmonic. Overload and audio rectification come from your clean fundamental, which a low-pass filter passes untouched.
- **"A low-pass filter stops low frequencies."** Filters are named for what they pass. A low-pass filter stops the high ones.
- **"If the field strength is below EMCAB-2's line, it's not my concern."** It decides responsibility, not whether you help. The neighbour still has a problem your signal is part of.
- **"Coiling up the extra speaker wire shortens it."** The wire is still there, still an antenna. Cut it to length.
- **"A filter is a filter: impedance doesn't matter."** A filter in a mismatched line reflects power and doesn't filter as designed. 50 Ω for amateur coax, 75 Ω for TV.

## Practice

::::question[1. Name It]{collapsed}
A filter passes everything below 32 MHz and attenuates everything above it. What type is it, and where in an HF station would you put it?

:::tip[Solution]{collapsed}
**Low-pass.** In the 50 Ω line directly after the transmitter, before any tuner, so it passes every HF band and attenuates VHF harmonics.
:::
::::

::::question[2. Every Band, Every Channel]{collapsed}
A neighbour's over-the-air TV breaks up whenever you transmit, on any HF band. Your own TV is fine and your low-pass filter is in place. What do you suggest first?

:::tip[Solution]{collapsed}
**A high-pass filter at the neighbour's TV antenna input.** Interference on every band is overload from your fundamental, so the fix is at the victim, and a high-pass filter passes the TV channels while stopping HF.
:::
::::

::::question[3. The Stub]{collapsed}
You need an open quarter-wave stub to notch 14.2 MHz, using coax with a velocity factor of 0.66. How long, to the nearest centimetre?

:::tip[Solution]{collapsed}
Wavelength 300 ÷ 14.2 = 21.13 m; a quarter is 5.282 m; × 0.66 = **3.49 m**. Cut it a little long and trim.
:::
::::

::::question[4. Speaker Leads]{collapsed}
A neighbour hears your single-sideband (SSB) voice, muffled, through their stereo speakers whatever the volume setting. Name three fixes, in the order you'd suggest them.

:::tip[Solution]{collapsed}
It's audio rectification on the speaker leads. **Ferrite cores** with the leads wound through them; **shorter leads** (cut, not coiled); **shielded cable** or an audio filter at the speaker terminals. The owner fits them.
:::
::::

::::question[5. One Strong Neighbour]{collapsed}
A strong signal sits just 3 kHz from the station you're trying to copy. Which filter type is made for that?

:::tip[Solution]{collapsed}
**A notch filter**: a very narrow band-reject that removes one frequency and passes everything else.
:::
::::

::::question[6. Where the Filter Goes]{collapsed}
Why does a telephone RFI filter belong next to the telephone rather than where the line enters the house?

:::tip[Solution]{collapsed}
The cord between the entry point and the phone is itself an antenna. A filter at the phone stops RF after the last length of wire that could pick it up.
:::
::::

## Quick Recap

:::recap
- **Named for what they pass**
  Filters are named for what they let through: a low-pass passes below its cutoff, a high-pass above it, and a band-pass a range between. A band-reject filter stops a range, and a notch stops a single frequency.
- **At the source**
  A clean station has a low-pass filter after the transmitter to stop harmonics, its covers on, drive and microphone gain set by the meters, and its antenna away from the house. Lower power and a log of what happened help too.
- **Ferrites**
  A ferrite choke stops common-mode RF travelling on the outside of a cable while the wanted signal inside passes. Several turns through the core raise its impedance.
- **At the victim**
  A high-pass filter at a TV cures overload, a band-pass or notch filter helps other receivers, ferrites and shorter leads cure audio equipment, and a plug-in filter goes at the telephone. The equipment's owner is the one who installs them.
- **The order**
  Check your own home first, make your station clean, then test together with the neighbour before filters go on their equipment. ISED steps in for harmful interference, and EMCAB-2 decides who is responsible.
:::

::flashcards

## What's Next

That completes the interference half of Station & Safety and all of exam section B-008. The [Station & Safety overview](/radio/station_and_safety/) shows the whole topic in reading order, including the two station articles that come before this pair.

Past the exam's station topics, [Digital Modes](/radio/digital_modes/) puts data on the air with the same SSB transmitter, where clean audio matters just as much as it does on voice.

## Further Reading

**Regulations**

- [Interference](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/safety-and-compliance/interference) — ISED: what counts as harmful, and how district offices investigate
- [Cutting through interference: amateur and CB radios](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/safety-and-compliance/cutting-through-interference-amateur-and-citizen-band-cb-radios) — ISED's advice for amateur stations: shielding, antenna location, filters, power
- [Cutting through interference: audio recording and stereo equipment](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/safety-and-compliance/cutting-through-interference-audio-recording-and-stereo-equipment) — the steps a neighbour can follow for a stereo
- [EMCAB-2](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/safety-and-compliance/electromagnetic-compatibility-advisory-bulletins-emcab/emcab-2-criteria-resolution-immunity-complaints-involving-fundamental-emissions-radiocommunications) — the field-strength criteria that decide responsibility

**Related Articles**

- [Why Interference Happens](/radio/why_interference_happens/) — the mechanisms each cure here answers
- [Reactance and Impedance](/radio/reactance_and_impedance/) — why inductors and capacitors pass opposite ends of the spectrum
- [Feedlines](/radio/feedlines/) — velocity factor, and the choke balun
- [SWR and Matching](/radio/swr_and_matching/) — what a mismatch reflects
- [Antennas and Neighbours](/radio/antennas_and_neighbours/) — EMCAB-2 in detail
