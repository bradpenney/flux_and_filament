---
date: "2026-10-12 10:00"
title: "Repeaters and Simplex: Using VHF and UHF Locally"
description: "How repeaters work: input and output frequencies, the 600 kHz offset on 2 m, CTCSS tones, time-out timers and etiquette, and when to move to simplex."
heading: "Repeaters and Simplex: Using VHF and UHF Locally"
level: Beginner
deck:
  file: /downloads/radio/repeaters_and_simplex.apkg
  cards: 8
  blurb: "How repeaters work, the 600 kHz offset on 2 m, CTCSS tones and time-out timers, repeater etiquette, and moving to simplex."
  detail: "7 concept cards and 1 practice problem. They join your *Flux & Filament* deck under *Radio*, in *On the Air*, beside the cards from any other article you've added."
section: radio
---

<!-- Converted from exploring_radio/docs/repeaters_and_simplex.md by tools/convert.py. -->

:::about
The second article in the **[On the Air](/radio/on_the_air/)** topic, after [The Amateur's Code](/radio/amateurs_code/). Covers Basic exam section B-002 (Operating and Procedures), topic B-002-001 and the simplex questions of B-002-003. Before this: [Ground Wave and Line of Sight](/radio/ground_and_line_of_sight/) and [Modulation](/radio/modulation/).
:::

Many new amateurs make their first contact through a repeater: a handheld radio, a few watts, and a machine on a hilltop or tower that hears them across a city and passes the signal on. A 5 W handheld in a valley can't reach a friend on the far side of the hill. The repeater on top can reach both.

Two ideas cover local VHF and UHF operating:

1. **A repeater hears on one frequency and talks on another.** Its main purpose is to increase the range of portable and mobile stations, and it works because its antenna is high, where [line of sight](/radio/ground_and_line_of_sight/#idea-two-line-of-sight) reaches far.
2. **A repeater is shared, so its etiquette is about leaving room.** Short transmissions, pauses for others, and moving to **simplex**, direct radio-to-radio contact, when you don't need the repeater.

The Basic qualification covers every amateur band above 30 MHz, including 2 m (144–148 MHz) and 70 cm (430–450 MHz), where most repeaters are. Transmitting needs that certificate; listening to a repeater doesn't, and it's the best way to learn how one sounds before your first call.

## Idea One: How a Repeater Works

A repeater is a receiver and a transmitter connected together, on a high site. It listens on its **input** frequency and simultaneously retransmits whatever it hears on its **output** frequency.

<figure>
  <img src="/images/radio/repeaters_and_simplex/repeater.svg" alt="Two handhelds on opposite sides of a hill that blocks the direct path between them. A repeater on the hilltop receives handheld A on its input frequency, 146.040 megahertz in this example, and retransmits on its output, 146.640 megahertz, which handheld B hears. The input is 600 kilohertz below the output, the usual 2 metre pairing." width="760" loading="lazy">
  <figcaption>You transmit on the input; everyone hears you on the output.</figcaption>
</figure>

The difference between the two frequencies is the **offset**. On the 2 m band, the standard difference between a repeater's transmit and receive frequencies is **600 kHz**. On 70 cm it's **5 MHz**: the [Radio Amateurs of Canada (RAC) 70 cm band plan](https://www.rac.ca/432-mhz-70-cm-page/) puts repeater outputs at 442–445 MHz and their inputs 5 MHz higher, at 447–450 MHz. Once the offset is programmed into a memory channel, the radio does the switching: you listen on the output and it transmits on the input.

### The Band Plan

Repeaters, simplex channels, satellites, and weak-signal modes (SSB and CW contacts on very faint signals) all share 144–148 MHz. Who goes where is set by a **band plan**, a voluntary division of the band that keeps incompatible modes from interfering with each other. In Canada, RAC publishes it.

<figure>
  <img src="/images/radio/repeaters_and_simplex/band_plan.svg" alt="The 2 metre band from 144 to 148 megahertz, laid out according to the Radio Amateurs of Canada band plan approved in 2020. APRS is at 144.390 megahertz. Repeater outputs are at 145.100 to 145.500 and 146.610 to 147.390 megahertz; repeater inputs at 146.010 to 146.370 and 147.600 to 147.990 megahertz; satellites at 145.800 to 146.000; FM simplex at 146.400 to 146.595, with 146.520 the national calling frequency. Inputs and outputs are paired 600 kilohertz apart." width="760" loading="lazy">
  <figcaption>The band edges are law; the segments inside are a convention everyone follows.</figcaption>
</figure>

From the [RAC 2 m band plan](https://www.rac.ca/144-mhz-2m-page/), approved in October 2020:

| Segment | Use | Status |
|---|---|---|
| 144.000–148.000 MHz | The 2 m band | Law (RBR-4 Schedule I) |
| 144.390 MHz | National APRS (Automatic Packet Reporting System, for positions and short messages) frequency | Band-plan convention |
| 146.010–146.370 MHz | Repeater inputs, 600 kHz below outputs 146.610–146.970 | Band-plan convention |
| 146.400–146.595 MHz | FM simplex | Band-plan convention |
| 146.520 MHz | National FM calling frequency | Band-plan convention |
| 147.000–147.390 MHz | Repeater outputs, 600 kHz below inputs 147.600–147.990 | Band-plan convention |

**Frequency coordination** goes a step further. Before a repeater goes on the air, a local coordination body recommends frequencies carefully, to minimize interference with neighbouring repeaters and other users. The RAC plan says to consult your local coordination body for repeater frequencies in your area.

### Tones and Timers

Two features control who gets through a repeater and for how long:

- **CTCSS (Continuous Tone-Coded Squelch System).** Squelch is the circuit that keeps a receiver silent until a signal arrives; CTCSS adds a key to it. It's a steady sub-audible tone, below the voice band, sent along with your audio. A receiver set for CTCSS activates its audio output only when that tone is present. Many repeaters require the right tone before they'll pass a signal, which keeps out interference and signals meant for other repeaters on the same channel.
- **Time-out timer.** A repeater interrupts lengthy transmissions. If you talk too long without a break, it stops repeating you until you let go of the microphone.

<figure>
  <img src="/images/radio/repeaters_and_simplex/ctcss.svg" alt="A voice signal between 300 and 3,000 hertz is transmitted with a steady low tone added below the voice band. A repeater receiver set for continuous tone-coded squelch passes the audio only when the right tone is present, and stays silent without it." width="760" loading="lazy">
  <figcaption>No tone, no access.</figcaption>
</figure>

## Idea Two: Sharing the Repeater

A repeater may cover a whole region, so everyone in range shares it. The conventions all make room for someone else:

- **Calling a station you know:** say their call sign, then your own: "VE1ABC, this is VA1XYZ." (Both are made-up format examples.)
- **Joining a conversation:** say your call sign during a break between transmissions.
- **Pause before and between transmissions,** so anyone else wanting the repeater, especially with an emergency, has a chance to break in.
- **Keep transmissions short.** A long transmission may prevent someone with an emergency from using the repeater, and it may trip the time-out timer.
- **Use plain language.** On a voice repeater, ask "Where are you?" rather than using Morse-style codes.
- **Signal reports through a repeater** describe what you actually hear: the quality of the station's signal and audio *as heard through the repeater*, since you're not hearing them directly.

### Moving to Simplex

**Simplex** means transmitting and receiving on the same frequency, radio to radio, without a repeater. Use it whenever signals between you are reliable without the repeater, which frees the repeater for people who need its range.

<figure>
  <img src="/images/radio/repeaters_and_simplex/simplex.svg" alt="Your friend is talking through a repeater. If you tune to the repeater's input frequency and can hear your friend's signal directly, without the repeater, you're close enough to move to a simplex channel and free the repeater for others." width="760" loading="lazy">
  <figcaption>If you can hear their input, you don't need the repeater.</figcaption>
</figure>

- **Check first:** most radios have a "reverse" button that swaps to the repeater's input. If you can clearly receive the other station there, you can talk simplex.
- **Choose simplex frequencies carefully.** Don't pick a frequency that's the input to a local repeater, or you'll be heard through it. If you find yourself on one, move.
- **Calling frequency, then move.** Use 146.520 MHz to find someone, then move to another clear simplex channel, as the band plan asks.
- **Keep local contacts local.** Use VHF and UHF for local communications, which leaves the HF bands clear for the long-distance contacts they're best suited to.

## Common Misconceptions

- **"The offset is something I choose."** It's set by the repeater; on 2 m it's 600 kHz.
- **"A repeater that won't open is broken."** It may need a CTCSS tone your radio isn't sending.
- **"146.520 is for long conversations."** It's a calling frequency: make contact, then move.
- **"The band plan is law."** Only the band edges are; the plan is voluntary, but everyone follows it.

## Practice

::::question[1. Why a Repeater?]{collapsed}
What is a repeater's main purpose?

:::tip[Solution]{collapsed}
To **increase the range of portable and mobile stations**.
:::
::::

::::question[2. The Offset]{collapsed}
What's the standard difference between a 2 m repeater's transmit and receive frequencies?

:::tip[Solution]{collapsed}
**600 kHz.**
:::
::::

::::question[3. Silent Repeater]{collapsed}
A repeater ignores your signal although you're strong into it. Your radio has CTCSS turned off. What's likely wrong?

:::tip[Solution]{collapsed}
The repeater **requires a CTCSS tone**; without it, its receiver doesn't pass your audio.
:::
::::

::::question[4. Joining In]{collapsed}
How do you join a conversation already in progress on a repeater?

:::tip[Solution]{collapsed}
**Say your call sign during a break** between transmissions.
:::
::::

::::question[5. Simplex?]{collapsed}
How can you tell whether you could talk to a station simplex instead of through the repeater?

:::tip[Solution]{collapsed}
**Listen on the repeater's input frequency**; if you hear them clearly, simplex will work.
:::
::::

::::question[6. The Long Talker]{collapsed}
Why keep repeater transmissions short?

:::tip[Solution]{collapsed}
A long transmission may **prevent someone with an emergency** from using the repeater.
:::
::::

## Quick Recap

:::recap
- **Repeaters**
  A repeater on a high site receives on its input frequency and retransmits on its output, extending the range of portable and mobile stations.
- **Offsets and plans**
  The offset between input and output is 600 kHz on 2 m and 5 MHz on 70 cm. Band plans are voluntary, and frequency coordination recommends repeater frequencies so that repeaters don't interfere with each other.
- **Tones and timers**
  Many repeaters open only for a signal carrying the right CTCSS tone, a sub-audible tone below the voice band. A time-out timer cuts off any transmission that runs too long.
- **Etiquette**
  To call a station, give their call sign, then yours, and join a conversation by giving your call sign in a break. Pause between transmissions, keep them short, and use plain language.
- **Simplex**
  Simplex means both stations on one frequency, with no repeater. Check whether you can hear the other station on the repeater's input first, stay off repeater inputs, and after calling on 146.520 MHz, move to another frequency.
:::

::flashcards

## What's Next

Repeaters carry a lot of local talk; the rest of the bands are reached by calling and answering directly. [Making a Voice Contact](/radio/making_a_voice_contact/) covers phonetics, calling CQ, sharing a busy band, and signal reports.

## Further Reading

**Band Plans & Clubs**

- [RAC Canadian Two Metre (2m) Band Plan](https://www.rac.ca/144-mhz-2m-page/) — repeater, simplex, satellite, and digital segments, approved October 2020

**Related Articles**

- [Ground Wave and Line of Sight](/radio/ground_and_line_of_sight/) — why a repeater's height gives it range
- [Modulation](/radio/modulation/) — FM, deviation, and why repeaters use it
- [What You May Transmit](/radio/what_you_may_transmit/) — the 2 m and 70 cm bands Basic opens
