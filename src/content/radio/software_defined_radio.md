---
date: "2026-12-23 09:45"
title: "Software-Defined Radio: A Receiver Made of Samples and Software"
description: "How a software-defined radio works: tuning and sampling a slice of spectrum, I/Q samples, sample rate and bandwidth, the waterfall, and an RTL-SDR to start."
heading: "Software-Defined Radio"
level: Beginner
section: radio
deck:
  file: /downloads/radio/software_defined_radio.apkg
  cards: 11
  blurb: "Tuning and sampling a slice of spectrum, I/Q, sample rate and bits, the waterfall, and an RTL-SDR as a first receiver."
  detail: "11 concept cards. They join your *Flux & Filament* deck under *Radio*, in *Digital Modes & SDR*, beside the cards from any other article you've added."
---

:::about
The second article in **[Digital Modes & SDR](/radio/digital_modes_and_sdr/)**, after [Digital Modes](/radio/digital_modes/). Beyond the Basic exam. Before this: [Transmitters and Receivers](/radio/transmitters_and_receivers/#idea-two-the-superheterodyne-receiver), for the hardware receiver an SDR replaces, and [Reading an Analog Sensor](/electronics/analog_input/), for sampling.
:::

The cheapest wideband receiver most people can buy began as a television tuner. Mass-produced USB dongles for digital TV, built on Realtek's RTL2832U chip, turned out to give direct access to the raw radio samples inside them. Custom software made the TV stick a receiver covering, in its common form, 24 to 1,766 MHz for about US$30 ([rtl-sdr.com, About RTL-SDR](https://www.rtl-sdr.com/about-rtl-sdr/)). It's called an RTL-SDR, after the chip, and it can't transmit.

What it demonstrates is the idea behind every software-defined radio (SDR). Three ideas cover it:

1. **The hardware stops at samples.** The radio tunes to a slice of spectrum and digitizes it; software does the filtering and demodulation a hardware receiver does with circuits.
2. **The sample rate sets the view.** How fast the samples come decides how wide a slice is seen at once, and how many bits each sample has decides how weak a signal can sit beside a strong one.
3. **The waterfall shows the slice.** A scrolling picture of frequency against time makes a band's activity visible at a glance.

## Idea One: The Hardware Stops at Samples

A conventional receiver, the superheterodyne in [Transmitters and Receivers](/radio/transmitters_and_receivers/#idea-two-the-superheterodyne-receiver), is a chain of circuits: amplify, mix down to an intermediate frequency, filter, detect. Each stage is built for its job, and changing the filter width or the mode means switching in different hardware.

<figure>
  <img src="/images/radio/software_defined_radio/chain.svg" alt="Two receivers compared. A superheterodyne receiver is a chain of hardware stages: RF amplifier, mixer and local oscillator, IF filter, detector, audio. An RTL-SDR has only a tuner that picks a slice of spectrum, an 8-bit analog-to-digital converter producing I/Q samples, and USB; filtering, demodulation and the display are done by a program on the computer." width="900" loading="lazy">
  <figcaption>The front end still mixes the signal down; everything after the converter is a program.</figcaption>
</figure>

An SDR keeps only the front of that chain. Its tuner mixes a slice of spectrum down, just as a superhet's mixer does, and an analog-to-digital converter (ADC) samples it. From there the radio is a program. As rtl-sdr.com puts it, components "such as modulators, demodulators and tuners are traditionally implemented in analogue hardware components," and modern computers and converters let them be "implemented in software instead." A new mode, a narrower filter or a decoder for some data signal is a change in software.

### I/Q Samples

The samples come in pairs, called **I/Q**: an in-phase (I) value and a quadrature (Q) value taken a quarter-cycle apart. One number at each instant gives the strength of the signal; two, a quarter-cycle apart, also give its phase, so the software can tell a signal just above the tuned frequency from one just below it. That's why an SDR's display is centred on the frequency it's tuned to, with signals spread out on both sides. It also keeps the data rate manageable: an I/Q capture is sampled at a rate set by the width of the slice, not by the radio frequency itself ([Wikipedia, In-phase and quadrature components](https://en.wikipedia.org/wiki/In-phase_and_quadrature_components)).

## Idea Two: The Sample Rate Sets the View

Two numbers describe what a sampled slice can show: how wide it is, and how much difference in strength it can hold.

### Sample Rate and Bandwidth

With I/Q sampling, the width of spectrum on screen equals the sample rate. The RTL-SDR's maximum is **3.2 million samples per second** (MS/s), but at that rate it drops samples; **2.56 MS/s** is the highest that doesn't, and rtl-sdr.com lists the dongle's receive bandwidth the same way, "3.2 / 2.56 Stable" MHz. A common setting is 2.4 MS/s, which shows a 2.4 MHz slice: 1.2 MHz either side of the tuned frequency, more than half of the 4 MHz-wide 2 m band at once.

### Bits and Dynamic Range

Each sample is a number from the ADC, and [Reading an Analog Sensor](/electronics/analog_input/) explains the trade: more bits, finer steps. The RTL-SDR's ADC has **8 bits**, 256 steps, with an effective resolution estimated at about 7 bits. Coarse steps limit the **dynamic range**, the spread between the strongest and weakest signals the radio can handle at once: a strong local station in the slice uses up the steps, and a weak one beside it can disappear into them. More expensive receivers in rtl-sdr.com's comparison, the Airspy and SDRplay, use 12-bit converters and wider slices (10 and 8 MHz).

## Idea Three: The Waterfall Shows the Slice

An SDR program usually shows two things above its audio: a **spectrum**, signal strength against frequency right now, and below it a **waterfall**, the same spectrum recorded row by row and scrolled downward, with strength shown as brightness or colour ([Wikipedia, Waterfall plot](https://en.wikipedia.org/wiki/Waterfall_plot)). The spectrum shows the present; the waterfall shows the recent past.

<figure>
  <img src="/images/radio/software_defined_radio/waterfall.svg" alt="A waterfall of a 2.4 megahertz slice of the 2 metre band, tuned to 145.4 megahertz and sampled at 2.4 million samples per second, so it shows 144.2 to 146.6. Above it, a spectrum trace shows signal strength now. Below, each row is a moment, scrolling down as it ages, with brightness for strength. Short bursts at 144.390 are APRS packets; a long bar near 145.27 is a repeater output carrying conversations; a short mark at 146.520 is a call on the simplex calling frequency." width="900" loading="lazy">
  <figcaption>Each kind of traffic leaves its own mark: packets as dots, a busy repeater as a long bar, a call as a short dash.</figcaption>
</figure>

Reading a waterfall is mostly recognizing shapes. A packet station's bursts are short dots; a repeater carrying a conversation draws a bar as long as each transmission; on the high-frequency (HF) bands, the [digital modes](/radio/digital_modes/) appear as their own shapes, FT8's narrow 50 Hz signals lined up in their 15-second periods. Clicking a signal tunes the demodulator to it. That's the practical advantage over a hardware receiver: instead of tuning across a band hoping to land on something, you see where the activity is and go straight to it.

## A First Receiver

An RTL-SDR is the usual place to start. The common tuner chips, Rafael Micro's R820T, R860 and R828D, cover **24 to 1,766 MHz**; below 24 MHz, the HF bands need a dongle with added hardware for it, such as the RTL-SDR Blog V3 and V4. The input is about 75 ohms, since it was designed for TV; on 50-ohm coax the mismatch loss is under 0.18 dB, rtl-sdr.com notes, small enough to ignore.

Among the uses rtl-sdr.com lists: VHF (very high frequency) amateur radio and APRS (Automatic Packet Reporting System) packets, aircraft positions from ADS-B (Automatic Dependent Surveillance–Broadcast), ships' positions from AIS (Automatic Identification System), FM broadcast, and as a panadapter beside a conventional radio. In Canada, listening needs no certificate; what the law restricts is using or repeating what you hear. Section 9(2) of the Radiocommunication Act, covered in [What You May Say](/radio/what_you_may_say/#privacy-and-penalties), makes it an offence to intercept and divulge or make use of a radiocommunication without the sender's or intended receiver's permission, with broadcasting exempt.

## Common Misconceptions

Four beliefs about SDRs that don't hold.

- **"An SDR has no analog parts."** It still has a tuner that amplifies and mixes the signal down before the ADC; only what comes after is software.
- **"A higher sample rate is always better."** It widens the view, but the RTL-SDR drops samples above 2.56 MS/s, and dropped samples spoil decoding.
- **"An RTL-SDR can transmit."** It can't; it's a receiver only.
- **"If I can receive it, I can share it."** Hearing is allowed; using or divulging a non-broadcast radiocommunication without permission is an offence under section 9(2).

## Practice

Four questions on sampling and the waterfall.

::::question[1. How Wide a View]{collapsed}
An RTL-SDR is tuned to 145.0 MHz with a sample rate of 2.4 MS/s. What frequencies appear on the waterfall?

:::tip[Solution]{collapsed}
**143.8 to 146.2 MHz.** With I/Q sampling the slice is as wide as the sample rate, 2.4 MHz, centred on the tuned frequency: 1.2 MHz either side.
:::
::::

::::question[2. Turning It Up]{collapsed}
Why not run the RTL-SDR at its maximum 3.2 MS/s to see more of the band?

:::tip[Solution]{collapsed}
**It drops samples at that rate.** rtl-sdr.com gives 2.56 MS/s as the highest rate that doesn't. Dropped samples are fine for looking at a spectrum, but they corrupt anything being demodulated or decoded.
:::
::::

::::question[3. The Missing Weak Signal]{collapsed}
A weak station is audible on a conventional radio, but on the RTL-SDR it vanishes whenever a strong local repeater in the same slice is transmitting. Why?

:::tip[Solution]{collapsed}
**Dynamic range.** The RTL-SDR's 8-bit converter has only 256 steps (about 7 effective bits). The strong signal sets the scale, and the weak one is too small to register in those coarse steps. A 12-bit SDR, or tuning so the strong signal falls outside the slice, helps.
:::
::::

::::question[4. Below 24 MHz]{collapsed}
Can a standard RTL-SDR with an R820T tuner receive FT8 on 14.074 MHz?

:::tip[Solution]{collapsed}
**Not on its own.** The R820T's range starts at 24 MHz; 14.074 MHz is below it. HF reception needs a dongle with added hardware for it, such as the RTL-SDR Blog V3 or V4, or an upconverter.
:::
::::

## Quick Recap

:::recap
- **Software-defined**
  The tuner picks a slice and the ADC samples it; filtering, demodulation and display are software.
- **I/Q**
  Paired samples a quarter-cycle apart carry phase as well as strength, so the display is centred on the tuned frequency with signals on both sides.
- **Sample rate**
  The slice is as wide as the sample rate. RTL-SDR: 3.2 MS/s maximum, 2.56 MS/s without dropped samples, 2.4 MS/s a common setting.
- **Bits**
  8 bits (about 7 effective) limit dynamic range: a strong signal can bury a weak one in the same slice. 12-bit SDRs do better.
- **Waterfall**
  Frequency across, time scrolling down, strength as brightness: packets show as dots, conversations as bars.
- **RTL-SDR**
  24 to 1,766 MHz with the common tuners, about US$30, receive only, 75-ohm input. Listening needs no certificate; using or divulging what you hear is restricted by section 9(2).
:::

::flashcards

## What's Next

Tuned to 144.390 MHz, an SDR shows the short bursts of APRS, the packet radio that broadcasts positions and messages to everyone in range: **[APRS](/radio/aprs/)** reads them field by field. The [Practical Tools](/radio/tools/flashcards/) shelf has the decks for every Radio article, and the full ISED question bank for exam practice.

## Further Reading

**Sources**

- [rtl-sdr.com: About RTL-SDR](https://www.rtl-sdr.com/about-rtl-sdr/) — tuner ranges, sample rates, ADC resolution, uses, and comparisons with other SDRs
- [Wikipedia: In-phase and quadrature components](https://en.wikipedia.org/wiki/In-phase_and_quadrature_components) — I/Q, and why it keeps the sample rate tied to the slice
- [Wikipedia: Waterfall plot](https://en.wikipedia.org/wiki/Waterfall_plot) — the display, including its use in SDR software

**Related Articles**

- [Transmitters and Receivers](/radio/transmitters_and_receivers/) — the superheterodyne receiver an SDR replaces after the mixer
- [Digital Modes](/radio/digital_modes/) — the signals an SDR's waterfall makes easy to find
- [Reading an Analog Sensor](/electronics/analog_input/) — sampling, steps and bits on an Arduino
- [What You May Say](/radio/what_you_may_say/) — section 9(2) and what you may do with what you hear
