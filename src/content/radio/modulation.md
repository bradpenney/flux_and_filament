---
date: "2026-10-11 10:00"
title: "Modulation: How CW, AM, SSB, and FM Carry a Signal"
description: "How a carrier carries Morse, voice and data: CW, AM, SSB and FM compared, why each takes the bandwidth it does, and what splatter, chirp and overdeviation are."
heading: "Modulation: How CW, AM, SSB, and FM Carry a Signal"
level: Beginner
deck:
  file: /downloads/radio/modulation.apkg
  cards: 10
  blurb: "CW, AM, SSB, and FM: how each changes the carrier, sidebands and bandwidth, and what overmodulation, overdeviation, and chirp sound like."
  detail: "7 concept cards and 3 practice problems. They join your *Flux & Filament* deck under *Radio*, in *Radio Fundamentals*, beside the cards from any other article you've added."
section: radio
---

<!-- Converted from exploring_radio/docs/modulation.md by tools/convert.py. -->

:::about
The fifth article in the **[Radio Fundamentals](/radio/radio_fundamentals/)** topic, after [Resonance and Tuned Circuits](/radio/resonance/). Covers Basic exam section B-003 (Station Assembly, Practice and Safety), topics B-003-011 to B-003-013 and the mode and filter questions of B-003-010. Before this: [AC vs DC](/electronics/ac_dc/) and [What Is a Radio Wave?](/radio/what_is_a_radio_wave/).
:::

A radio carrier on its own says nothing. It's a steady sine wave at one frequency, and a receiver can tell only that it's there. Everything an amateur sends, a Morse character, a voice, a picture, gets onto the air by changing that carrier in some way, and every change spreads the signal across a band of frequencies. How much it spreads decides how many stations fit on a band.

Two ideas cover the four modes on the Basic exam:

1. **Modulation is changing a carrier to carry information.** Switch it on and off (CW), vary its strength (AM, and SSB as a refinement), or vary its frequency (FM).
2. **Every kind of modulation adds sidebands, and bandwidth is the price.** The more a mode changes the carrier, the wider the signal. From narrowest to widest: CW, SSB, AM, FM.

## Idea One: Changing the Carrier

The **carrier** is the radio-frequency sine wave a transmitter generates, the same AC that [AC vs DC](/electronics/ac_dc/) describes but at millions of cycles per second. **Modulation** is any deliberate change to it that a receiver can detect and turn back into the original information.

<figure>
  <img src="/images/radio/modulation/waveforms.svg" alt="Four waveforms. A carrier alone is a steady RF wave carrying no information. CW, Morse code, switches the carrier on and off into dahs and dits. AM varies the carrier's amplitude so that its envelope follows the audio. FM varies the carrier's frequency, the waves bunching together and spreading apart as the audio rises and falls." width="760" loading="lazy">
  <figcaption>On and off, stronger and weaker, faster and slower.</figcaption>
</figure>

- **CW (continuous wave).** The simplest modulation: Morse code sent by switching the carrier on for each dit and dah and off between them. It's an **interrupted carrier**, and the name comes from the steady wave being keyed, not from anything continuous about the result.
- **AM (amplitude modulation).** The carrier's strength follows the audio. Trace the peaks of the wave and the outline, the **envelope**, has the shape of the speech that made it.
- **FM (frequency modulation).** The carrier's strength stays constant while its frequency swings above and below the centre in step with the audio. A louder sound swings it further; a higher-pitched sound swings it faster.

**SSB (single sideband)** isn't a fourth kind of change. It's AM with the redundant parts removed, which only makes sense once you look at the frequencies AM actually produces.

## Idea Two: Sidebands and Bandwidth

A pure carrier sits at one frequency. The moment it's modulated, new frequencies appear beside it: the **sidebands**. They aren't a side effect; they're where the information is. The [radio wave](/radio/what_is_a_radio_wave/) carries your voice as energy at frequencies just above and just below the carrier.

<figure>
  <img src="/images/radio/modulation/spectra.svg" alt="The same voice transmitted four ways, drawn to scale on a frequency axis 20 kilohertz wide centred on the carrier frequency. CW occupies about 0.1 to 0.5 kilohertz. Upper-sideband SSB occupies about 2.4 to 3 kilohertz, all above the carrier. AM occupies 6 kilohertz: a carrier with a sideband on each side. FM with 5 kilohertz deviation occupies about 16 kilohertz. Below 28 megahertz RBR-4 allows 6 kilohertz, so FM voice stays on 10 metres and up." width="760" loading="lazy">
  <figcaption>The same message, four widths. Narrowest to widest: CW, SSB, AM, FM.</figcaption>
</figure>

Voice for radio is trimmed to about 300 to 3,000 Hz, enough to understand speech. Each mode turns that into a different width on the dial.

### AM: A Carrier and Two Sidebands

An AM signal has three parts: the **carrier** and **two sidebands**, one above and one below. Each sideband reaches as far from the carrier as the highest audio frequency. With voice up to 3 kHz, the upper sideband runs to 3 kHz above the carrier and the lower to 3 kHz below, so AM occupies **twice the highest audio frequency: 6 kHz**.

AM is simple but wasteful. Both sidebands carry the same information, mirror images of each other, and the carrier carries none at all. Even at full modulation, the carrier holds two-thirds of the transmitted power: at 100% each sideband carries a quarter of the carrier's power, so together they add only half as much again. RBR-4 section 11 also caps AM: "An amateur station transmitting amplitude modulation is limited to no more than 100% modulation." Past that, the envelope collapses to zero on every dip, the audio distorts, and the signal throws energy far outside its 6 kHz.

### SSB: One Sideband, No Carrier

Single sideband removes the waste. A **balanced modulator** suppresses the carrier and passes the two sidebands; suppressing the carrier alone already puts more of the power into the sidebands, where the information is. A filter then removes one of the two sidebands. What's left is one sideband: **upper sideband (USB)** or **lower sideband (LSB)**, usually **2 to 3 kHz** wide, less than half the width of AM.

<figure>
  <img src="/images/radio/modulation/ssb_tone.svg" alt="A frequency axis from 7,098 to 7,102 kilohertz with the dial at 7,100 kilohertz, shown as a dashed suppressed carrier. A single 1,000 hertz tone on lower sideband transmits RF at 7,099 kilohertz; on upper sideband it would be at 7,101 kilohertz." width="760" loading="lazy">
  <figcaption>LSB subtracts the audio from the dial frequency; USB adds it.</figcaption>
</figure>

Because there's no carrier, the RF output follows the audio exactly. With the dial at 7,100 kHz on LSB, a single 1,000 Hz tone goes out at **7,099 kHz**; on USB it would go out at 7,101 kHz. Silence transmits nothing at all.

Three consequences of that design show up on the exam and on the air:

- **Tune accurately.** The receiver has to reinsert the missing carrier at the right frequency to recover the voice. The question bank's figure is about 100 Hz: off by more than that, voices sound high-pitched or growly. SSB is the mode where tuning accuracy matters most.
- **Peak envelope power.** An SSB signal's power rises and falls with the voice, so its power is stated as **peak envelope power (PEP)**: the average power during one RF cycle at the crest of the modulation envelope. RBR-4's limit for Basic holders is 560 W PEP, as [What You May Transmit](/radio/what_you_may_transmit/#how-strong-power) explains.
- **Linear amplification.** Every stage after the modulator must amplify in proportion, a linear amplifier. A nonlinear one distorts the envelope, and SSB voice through it is unintelligible.

### FM: Deviation and Width

In FM, the amount the carrier frequency swings away from its centre is the **deviation**. A louder input produces a larger excursion, so audio level is set by deviation. Amateur VHF and UHF FM voice, repeaters included, commonly uses 5 kHz.

FM spreads the widest. A widely used estimate, Carson's rule, puts the bandwidth at about twice the deviation plus the highest audio frequency:

$$
\text{bandwidth} \approx 2 \times (\text{deviation} + \text{highest audio}) = 2 \times (5 + 3) = 16 \text{ kHz}
$$

That's between 10 and 20 kHz, the range the exam expects. It's also why **FM voice isn't used below 28 MHz**: RBR-4 Schedule I allows a maximum bandwidth of 6 kHz on the HF bands below 28 MHz, then 20 kHz on 10 m and 30 kHz on 6 m and 2 m.

FM pays back its bandwidth in quality:

- **Clean audio from weak signals.** FM gives a good signal-to-noise ratio at low signal levels, which suits short-range VHF and UHF work through repeaters and handhelds.
- **The capture effect.** When two FM signals share a frequency, the receiver tends to demodulate only the stronger one and suppress the other, rather than mixing them as AM does.
- **A close relative.** Phase modulation, which shifts the timing of the carrier rather than its frequency directly, is the method most closely related to FM; some FM transmitters actually generate their signal that way.

## When Modulation Goes Wrong

Each mode has a characteristic fault, and each one widens the signal or degrades it. Adjusting a transmitter on the air requires an Amateur Radio Operator Certificate with the right qualification for the band; before then, these are things to listen for.

<figure>
  <img src="/images/radio/modulation/splatter.svg" alt="Two SSB signals between neighbouring stations. With the microphone gain set right, the ALC meter stays inside its range and the signal occupies 2.4 to 3 kilohertz, staying in its slot. With the gain too high, the ALC meter is pinned in the red and the signal becomes distorted and wider, splattering over the neighbours on either side." width="760" loading="lazy">
  <figcaption>Overdriven SSB doesn't get louder for long; it gets wider.</figcaption>
</figure>

- **SSB: splatter.** Too much microphone gain, or too much speech processing, **overmodulates** the transmitter. The signal distorts and spreads into the frequencies on either side, interfering with stations nearby. The **automatic level control (ALC)** limits audio peaks so the transmitter isn't overdriven, and the ALC meter is the guide: set the microphone gain so voice peaks never take it past its range. RBR-4 section 11 requires a station with a voice (radiotelephone) transmitter to be equipped with "a means of… indicating or preventing overmodulation."
- **FM: overdeviation and underdeviation.** Speaking too loudly into the microphone deviates the signal too far, and other stations hear it loud but distorted, though on frequency. Set too low, say 2.5 kHz into a repeater expecting 5 kHz, and your audio sounds weak. And if the microphone fails, an FM transmitter keeps sending a carrier with nothing on it: an unmodulated carrier.
- **CW: chirp.** **Chirp** is a small shift in the transmitter's frequency each time a dit or dah is sent, heard as a "tweep" on every element. It usually means the oscillator's supply voltage sags when the transmitter keys; the fix is a power supply that holds its voltage steady under changing load.

## Matching the Receiver to the Mode

A receiver needs a filter about as wide as the signal it's copying. Too wide lets in neighbouring signals and noise; too narrow cuts off part of the signal and loses information.

| Mode | Typical filter | Why |
|---|---|---|
| CW | 250 or 500 Hz, centred near 800 Hz | Morse is heard as a tone of about 800 Hz; a narrow filter rejects nearby stations |
| SSB | 2.4 kHz | Matches the 2–3 kHz of one sideband |
| AM | 6 kHz | Both sidebands, ±3 kHz |
| FM (VHF/UHF) | wide enough for the whole 10–20 kHz signal | Covers the deviation plus the audio |

## Common Misconceptions

- **"SSB is a kind of FM."** It's AM with the carrier and one sideband removed.
- **"AM's carrier carries the voice."** The carrier carries nothing; the sidebands carry the voice.
- **"More microphone gain means a stronger signal."** Past the ALC limit it means distortion and splatter.
- **"FM is better, so use it everywhere."** It takes 16 kHz; below 28 MHz the limit is 6 kHz.
- **"CW is old, so it's wide."** It's the narrowest mode on the air.

## Practice

::::question[1. Narrow to Wide]{collapsed}
Put CW, FM voice, and SSB voice in order from narrowest to widest.

:::tip[Solution]{collapsed}
**CW, SSB, FM.**
:::
::::

::::question[2. AM Bandwidth]{collapsed}
Your AM signal's highest audio frequency is 3 kHz. How wide is it?

:::tip[Solution]{collapsed}
**6 kHz**: a sideband 3 kHz each side of the carrier.
:::
::::

::::question[3. The Tone]{collapsed}
You're on lower sideband at 7,100 kHz and send a single 1,000 Hz tone. Where is the RF?

:::tip[Solution]{collapsed}
**7,099 kHz.** LSB subtracts the audio frequency.
:::
::::

::::question[4. FM Width]{collapsed}
About how wide is an FM voice signal with 5 kHz deviation?

:::tip[Solution]{collapsed}
About **16 kHz** by Carson's rule: 2 × (5 + 3). Between 10 and 20 kHz.
:::
::::

::::question[5. Loud and Distorted]{collapsed}
Stations say your FM signal is loud and distorted but on frequency. What's the likely cause?

:::tip[Solution]{collapsed}
**Speaking too loudly into the microphone**: overdeviation.
:::
::::

::::question[6. The Tweep]{collapsed}
Your CW signal changes frequency slightly on every dit. What's it called, and what helps?

:::tip[Solution]{collapsed}
**Chirp.** Keep the power supply voltage steady under changing load.
:::
::::

## Quick Recap

:::recap
- **Modulation**
  Modulation changes a carrier so it carries information: switching it on and off (CW), varying its strength (AM and SSB), or varying its frequency (FM).
- **Sidebands**
  Modulating a carrier creates sidebands, and the sidebands carry the information. How far they spread sets the signal's bandwidth.
- **AM**
  AM sends a carrier and two sidebands, twice as wide as the highest audio frequency: 6 kHz for voice. RBR-4 limits it to 100% modulation.
- **SSB**
  SSB sends one sideband and no carrier, in 2–3 kHz. Lower sideband sits below the dial frequency and upper sideband above it; power is measured as PEP, and both amplifiers and tuning have to be accurate.
- **FM**
  In FM the carrier's frequency swings by the deviation, giving a signal about 16 kHz wide at 5 kHz deviation. It delivers clean audio from weak signals and the capture effect, but it's too wide for the bands below 28 MHz.
:::

::flashcards

## What's Next

Every mode here is built by a chain of oscillators, mixers, filters, and amplifiers, and taken apart again by another. [Transmitters and Receivers](/radio/transmitters_and_receivers/) walks through each stage, and shows how a superheterodyne moves every station to one fixed frequency.

## Further Reading

**Regulations**

- [RBR-4](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/licences-and-certificates/regulations-reference-rbr/rbr-4-standards-operation-radio-stations-amateur-radio-service) — section 11 (AM limited to 100%, overmodulation indicators) and Schedule I (maximum bandwidth per band)

**Related Articles**

- [What Is a Radio Wave?](/radio/what_is_a_radio_wave/) — the carrier, and the frequencies sidebands occupy
- [Resonance and Tuned Circuits](/radio/resonance/) — the filters that pick a signal out by frequency
- [What You May Transmit: Bands, Power, and Identification](/radio/what_you_may_transmit/) — bandwidth and power limits, including PEP
- [Why Interference Happens](/radio/why_interference_happens/) — splatter and key clicks as out-of-band emissions, beside harmonics and overload

**In Electronics**

- [AC vs DC](/electronics/ac_dc/) — the sine wave every carrier is
- [Transistors](/electronics/transistors/) — gain, linearity, and distortion in amplifiers
