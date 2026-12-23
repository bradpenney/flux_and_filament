---
date: "2026-10-11 12:00"
title: "Transmitters and Receivers: Inside a Radio, Stage by Stage"
description: "What each stage of a CW, SSB and FM transmitter does, how a superheterodyne moves every station to one IF, and what sensitivity, selectivity and AGC mean."
heading: "Transmitters and Receivers: Inside a Radio, Stage by Stage"
level: Beginner
deck:
  file: /downloads/radio/transmitters_and_receivers.apkg
  cards: 10
  blurb: "CW, SSB, and FM transmitters stage by stage, the superheterodyne receiver, the image, and sensitivity, selectivity, and AGC."
  detail: "8 concept cards and 2 practice problems. They join your *Flux & Filament* deck under *Radio*, in *Radio Fundamentals*, beside the cards from any other article you've added."
section: radio
---

<!-- Converted from exploring_radio/docs/transmitters_and_receivers.md by tools/convert.py. -->

:::about
The sixth article in the **[Radio Fundamentals](/radio/radio_fundamentals/)** topic, after [Modulation](/radio/modulation/). Covers Basic exam section B-003 (Station Assembly, Practice and Safety), topics B-003-002 to B-003-006, and the receiver and oscillator questions of B-003-010, B-003-011, and B-003-013. Before this: [Transistors](/electronics/transistors/), [Resonance and Tuned Circuits](/radio/resonance/), and [Modulation](/radio/modulation/).
:::

Every amateur transceiver, from a pocket handheld to a desktop HF rig, is a chain of a few kinds of stage: oscillators that make a frequency, mixers that move signals from one frequency to another, filters that pick one signal out, and amplifiers that make it bigger. A transmitter strings them together to build a signal; a receiver strings them together to take one apart. Learn the stages once and every block diagram reads the same way.

Two ideas carry the article:

1. **A transmitter builds its signal in steps:** generate a frequency, put the information on it, move it to where it belongs, and amplify it. CW, SSB, and FM differ mainly in where the information goes in.
2. **A receiver runs the process backwards, with one trick.** The superheterodyne converts whatever station you tune to a single fixed *intermediate frequency*, so the hard work of filtering and amplifying is done once, at one frequency, for every station.

## Idea One: Building a Signal

Each transmitter stage is an [amplifier](/electronics/transistors/), an oscillator, a modulator, a mixer, or a filter, and each one runs on direct current from the power supply. The figure shows three transmitters side by side.

<figure>
  <img src="/images/radio/transmitters_and_receivers/transmitters.svg" alt="Three transmitter block diagrams. CW: an oscillator, a VFO or crystal, sets the frequency; a buffer or driver isolates it; a power amplifier raises the power to the antenna; the key switches the carrier on and off. SSB: a speech amplifier boosts the weak microphone signal; a balanced modulator, fed by a fixed RF oscillator, moves the audio to RF with no carrier; a sideband filter removes one sideband; a mixer, fed by a VFO that sets the frequency, moves the signal to the operating frequency; a final amplifier with SWR protection drives the antenna. FM: a speech amplifier feeds a modulator that shifts an oscillator, for example at 12.2 megahertz; a frequency multiplier times 12 brings it to 146.4 megahertz; the power amplifier draws the most power." width="760" loading="lazy">
  <figcaption>The same building blocks, arranged three ways.</figcaption>
</figure>

### The CW Transmitter

The simplest transmitter has three stages:

- **Oscillator.** Generates the carrier, at the frequency that will be transmitted. A **variable frequency oscillator (VFO)** can be tuned anywhere in the band; a crystal oscillator is very stable but fixed to the crystals you own. Either way, an oscillator must be electrically and mechanically stable, or its frequency **drifts** over time.
- **Buffer or driver.** Sits between the oscillator and the power amplifier so that changes in the load further down the chain can't pull the oscillator off frequency.
- **Power amplifier.** Raises the signal to the transmitter's output power.

The **key** switches the carrier on and off, which is to say it controls the carrier's amplitude, from full to zero.

### The SSB Transmitter

Single sideband needs more stages, because the signal is built at one fixed frequency and then moved to the operating frequency:

- **Speech amplifier.** Microphones produce very little power, so the audio is amplified first.
- **Fixed RF oscillator and balanced modulator.** The oscillator produces an RF carrier at a fixed frequency; the balanced modulator combines it with the audio, moving the voice from the audio spectrum to the radio spectrum while suppressing the carrier, as [Modulation](/radio/modulation/#ssb-one-sideband-no-carrier) explains.
- **Sideband filter.** Removes the unwanted sideband. Because the signal is still at the fixed frequency, this filter can be built once, tuned near the fixed oscillator's frequency, rather than having to follow you around the band.
- **Mixer and VFO.** The mixer combines the finished sideband with the VFO's output and transposes it to the operating frequency. The VFO is where you set the frequency you transmit on.
- **Final amplifier.** Raises the power, and usually includes a circuit that protects it from an excessive standing wave ratio (SWR). SWR is the ratio of the highest to the lowest voltage along the feedline, and it rises when the antenna is badly matched and sends power back toward the radio ([SWR and Matching](/radio/swr_and_matching/)).

### The FM Transmitter

In FM the information goes in at the very start, into the oscillator itself:

- **Microphone and speech amplifier.** The microphone turns air-pressure changes into an electrical signal, which drives the speech amplifier.
- **Modulator and oscillator.** Here's the difference from every other mode: the modulator alters the *oscillator's* frequency directly. In CW, AM, and SSB, the oscillator stays put and the information is added later.
- **Frequency multiplier.** A stable oscillator is easier to build at a lower frequency, so many FM transmitters run the oscillator low and use a multiplier, a stage that produces a useful [harmonic](/radio/what_is_a_radio_wave/#two-words-for-comparing-waves) (a whole-number multiple of the oscillator's frequency), to reach the output frequency. A 12.2 MHz oscillator multiplied by 12 lands on 146.4 MHz, and the deviation is multiplied along with it.
- **Power amplifier.** The last stage, and the one that draws the most power from the supply.

### Where the Power Goes

No amplifier converts all the DC it draws into RF. Its **efficiency** is the ratio of RF output to DC input, and the rest leaves as heat.

<figure>
  <img src="/images/radio/transmitters_and_receivers/efficiency.svg" alt="A final amplifier takes 200 watts of DC in and delivers 125 watts of RF out; the remaining 75 watts become heat. Efficiency is RF out divided by DC in: 125 divided by 200, 62.5 percent." width="700" loading="lazy">
  <figcaption>The difference between DC in and RF out is heat.</figcaption>
</figure>

A final stage drawing 200 W of DC and delivering 125 W of RF is 62.5% efficient; the other 75 W warms its heat sink. That heat is why many transmitters carry heat sinks and fans, and why RBR-4, ISED's operating standard for amateur stations, can state a power limit either way, as DC input or as RF output, as [What You May Transmit](/radio/what_you_may_transmit/#how-strong-power) shows.

## Idea Two: The Superheterodyne Receiver

A receiver's first job is to pick one weak signal out of everything the antenna delivers. Building a sharp filter that can be tuned across a whole band is hard. The **superheterodyne** receiver avoids the problem: it moves every station to one fixed **intermediate frequency (IF)**, where a fixed, sharp filter and a high-gain amplifier wait.

<figure>
  <img src="/images/radio/transmitters_and_receivers/superhet.svg" alt="A superheterodyne receiver tuned to 3.540 megahertz. The antenna feeds the RF amplifier, the front end, which must be low-noise. The mixer combines the 3.540 megahertz signal with a 3.995 megahertz local oscillator, which sets the received frequency, and converts it to the 455 kilohertz intermediate frequency. The IF filter provides the selectivity and the IF amplifier most of the gain. The detector, a product detector fed by the beat frequency oscillator for SSB and CW, or an FM detector, recovers the audio, and the AF amplifier, which carries the volume control, squelch and any audio filter, drives the speaker." width="760" loading="lazy">
  <figcaption>Every station is moved to the same 455 kHz, so one filter and one amplifier serve them all.</figcaption>
</figure>

Following a signal on 3.540 MHz through the receiver:

- **Antenna.** Converts the passing electromagnetic wave into a tiny electrical current.
- **RF amplifier, the front end.** Increases the receiver's sensitivity. It has to add as little noise of its own as possible, which matters most on VHF and above, where there's little natural noise to hide it.
- **Mixer and local oscillator.** The mixer combines the signal with the **local oscillator**, and the oscillator's frequency is what decides which station you receive. Turning the tuning knob moves the oscillator.
- **IF filter.** Provides most of the receiver's **selectivity**, rejecting signals on adjacent channels.
- **IF amplifier.** Provides most of the receiver's gain, delivering the final signal power to drive the detector.
- **Detector.** Recovers the original information from the IF. For SSB and CW it's a **product detector**, which mixes the IF with a **beat frequency oscillator (BFO)** to replace the missing carrier. For FM, a **limiter** first removes amplitude variations, and a **discriminator** turns the frequency swings back into audio.
- **AF amplifier.** Raises the recovered audio to drive the speaker. The volume control is here, and so is the FM squelch and any audio band-pass filter.

### The Mixer's Arithmetic

A mixer's output contains the sum and the difference of the two frequencies fed into it. The IF filter keeps one and discards the rest.

<figure>
  <img src="/images/radio/transmitters_and_receivers/mixer.svg" alt="A frequency axis from 0 to 8 megahertz. A 3.540 megahertz signal and a 3.995 megahertz oscillator go into the mixer. Out come their difference, 0.455 megahertz, kept as the intermediate frequency, and their sum, 7.535 megahertz, which is filtered out." width="760" loading="lazy">
  <figcaption>The oscillator chooses which station lands on the IF.</figcaption>
</figure>

With a 455 kHz IF and the local oscillator running above the received frequency, the oscillator must sit 455 kHz higher:

$$
f_{\text{LO}} = 3.540 + 0.455 = 3.995 \text{ MHz}
$$

The difference, 3.995 − 3.540, is 0.455 MHz: the IF. Retune the oscillator to 4.455 MHz and a station on 4.000 MHz lands on the same IF instead. The mixer is also what allows detection to work at a single frequency, whatever frequency you're receiving.

### The Image: A Second Station on the Same IF

The mixer's arithmetic has a catch. A mixer only cares about the *difference* from its oscillator, and there are two frequencies 455 kHz away from 3.995 MHz: the 3.540 MHz station below it, and 4.450 MHz above it.

$$
4.450 - 3.995 = 0.455 \text{ MHz}
$$

A signal on 4.450 MHz therefore lands on the IF just as neatly as the station you tuned. It's called the **image**, and it always sits twice the IF away from the wanted signal, on the far side of the oscillator: here 2 × 455 kHz = 910 kHz above 3.540 MHz.

<figure>
  <img src="/images/radio/transmitters_and_receivers/image.svg" alt="The image: a second frequency that lands on the same IF. Top: with a 455 kilohertz IF and the oscillator at 3.995 megahertz, both the 3.540 megahertz signal and an image at 4.450 megahertz are 455 kilohertz from the oscillator, so both mix to the IF. A front-end tuned circuit centred on 3.54 megahertz with a Q of 20 reduces the image by only 19 decibels. Bottom: with a 45 megahertz first IF the oscillator moves to 48.54 megahertz and the image to 93.54 megahertz, in the FM broadcast band. A 30 megahertz low-pass filter ahead of the mixer stops it 49 decibels down while the signal passes." width="900" loading="lazy">
  <figcaption>Computed responses; the Q of 20 and the 45 MHz IF are illustrative values, not any particular radio.</figcaption>
</figure>

Once the image reaches the IF, nothing downstream can tell it apart from the station you want: the IF filter passes it, the IF amplifier amplifies it, and you hear it. The only place to stop it is **ahead of the mixer**, which gives the RF amplifier's tuned circuits a second job besides gain and low noise: they're the receiver's **image rejection**. A strong station on the image frequency that gets through is heard 910 kHz from where it's really transmitting. On SSB it also arrives with its sideband flipped, so an upper-sideband image needs the receiver's lower-sideband setting to make sense, a useful clue that the signal isn't really on the dial frequency.

The difficulty is that 910 kHz is close. Take a single tuned circuit at 3.54 MHz with a loaded [Q](/radio/resonance/#bandwidth), its sharpness, of 20, an illustrative value: it knocks a 4.450 MHz signal down by only about 19 dB, and the higher the band, the smaller that gap is as a fraction of the frequency. The cure is to choose a higher IF. Many HF receivers convert first to an IF well above the HF bands: with a first IF of, say, 45 MHz, the oscillator sits at 48.54 MHz and the image moves to 93.54 MHz, out in the FM broadcast band, where a five-pole low-pass filter cut off at 30 MHz, ahead of the mixer, stops it about 49 dB down. A wide filter at a high IF can't give SSB or CW selectivity, though, so these receivers mix a second time, down to a low IF where narrow filters are practical. That's a **dual-conversion** receiver: a high first IF for image rejection, a low second IF for selectivity.

### The Noise Between FM Signals

Tune an FM receiver to an empty channel and it roars. With no signal to work on, the very large gain of the stages ahead of the discriminator amplifies their own noise, and the discriminator turns it into a rush of sound. The **squelch** circuit in the AF amplifier mutes the audio until a real signal arrives.

### Measuring a Receiver

Three numbers describe how good a communications receiver is:

- **Sensitivity:** the weakest RF input that still gives a stated signal-to-noise ratio. Lower is better.
- **Selectivity:** how well it rejects signals close to the one you want, set mainly by the IF filter.
- **Dynamic range:** how well it copes with very strong and very weak signals at the same time, without being overloaded by the strong ones.

Two features help the operator. **Automatic gain control (AGC)** turns the gain down for strong signals and up for weak ones, limiting the change in volume as signals vary. And the **waterfall** display on a modern receiver plots signals across the band: frequency left to right, amplitude as brightness, scrolling down over time.

## Common Misconceptions

- **"The tuning knob tunes a filter to the station."** In a superheterodyne it moves the local oscillator; the filter stays put at the IF.
- **"The IF filter and the sideband filter follow your frequency."** Both sit at fixed frequencies; that's the point of the design.
- **"The IF filter rejects every unwanted signal."** Not the image: it arrives at the IF already, so only the front end, ahead of the mixer, can stop it.
- **"Every transmitter modulates the oscillator."** Only FM does; CW, AM, and SSB add the information after the oscillator.
- **"A 100 W transmitter draws 100 W."** Its final stage alone draws considerably more; the difference is heat.

## Practice

::::question[1. The Oscillator Above]{collapsed}
A superheterodyne receiver has a 455 kHz IF, with the local oscillator above the signal. Where must the oscillator be to receive 3.540 MHz?

:::tip[Solution]{collapsed}
3.540 + 0.455 = **3.995 MHz**.
:::
::::

::::question[2. Where the Gain Is]{collapsed}
Which stage of a superheterodyne provides most of the gain, and which most of the selectivity?

:::tip[Solution]{collapsed}
**The IF amplifier** provides most of the gain; **the IF filter** most of the selectivity.
:::
::::

::::question[3. The Missing Carrier]{collapsed}
In an SSB receiver, what does the beat frequency oscillator do?

:::tip[Solution]{collapsed}
Its signal is **mixed with the IF to recover the modulation**, replacing the carrier that SSB suppressed.
:::
::::

::::question[4. The Buffer]{collapsed}
Why does a CW transmitter put a buffer stage after its oscillator?

:::tip[Solution]{collapsed}
To **stop changes in the load from shifting the oscillator's frequency**.
:::
::::

::::question[5. The FM Difference]{collapsed}
How is an FM transmitter's oscillator different from those in CW, AM, and SSB transmitters?

:::tip[Solution]{collapsed}
**The modulator alters its frequency.**
:::
::::

::::question[6. Heat]{collapsed}
A final stage draws 200 W of DC and delivers 125 W of RF. What happened to the other 75 W?

:::tip[Solution]{collapsed}
It was **dissipated as heat**. The stage is 62.5% efficient.
:::
::::

::::question[7. The Image]{collapsed}
A receiver with a 455 kHz IF and its local oscillator above the signal is tuned to 7.100 MHz. Where are the oscillator and the image, and which stage has to reject the image?

:::tip[Solution]{collapsed}
Oscillator: 7.100 + 0.455 = **7.555 MHz**. Image: 7.555 + 0.455 = **8.010 MHz**, twice the IF above the signal. Only the **RF stage's tuned circuits**, ahead of the mixer, can reject it; once it's mixed to the IF, the IF filter passes it.
:::
::::

## Quick Recap

:::recap
- **CW transmitter**
  An oscillator at the transmitted frequency feeds a buffer, then a power amplifier, and the key switches the carrier on and off. Whatever sets the frequency, crystal or VFO, it must not drift.
- **SSB transmitter**
  A speech amplifier raises the microphone's signal, a balanced modulator and sideband filter make one sideband at a fixed frequency, and a mixer with a VFO moves it to the operating frequency. The final amplifier usually protects itself against high SWR.
- **FM transmitter**
  The modulator shifts the oscillator's frequency, and a multiplier can use a harmonic to reach the output frequency. The power amplifier draws the most power of any stage.
- **Superheterodyne**
  A receiver amplifies the signal, then a mixer and local oscillator convert every station to one fixed intermediate frequency (IF), where filters and amplifiers do most of the work. The image, twice the IF away, has to be stopped before the mixer, which is why many receivers use a high first IF and then convert a second time.
- **Detectors**
  SSB and CW are recovered by a product detector with a beat frequency oscillator, and FM by a limiter followed by a discriminator. Squelch silences an FM receiver's noise when no signal is present.
:::

::flashcards

## What's Next

That completes Radio Fundamentals: [the landing page](/radio/radio_fundamentals/) lists all six articles in order. The signal a transmitter builds has to leave through an antenna and a feedline, the subject of the exam's B-006 section.

## Further Reading

**Sources**

- [Amateur basic questions, ISED](https://ised-isde.canada.ca/site/amateur-radio-operator-certificate-services/en/downloads) — the full Basic Qualification question bank, the source of this article's exam answers
- [Superheterodyne receiver, Wikipedia](https://en.wikipedia.org/wiki/Superheterodyne_receiver) — the mixer, the intermediate frequency, the image twice the IF away, and dual conversion

**Related Articles**

- [Modulation: How CW, AM, SSB, and FM Carry a Signal](/radio/modulation/) — what each transmitter puts on the carrier
- [Resonance and Tuned Circuits](/radio/resonance/) — the tuned circuits inside every filter and oscillator
- [What Is a Radio Wave?](/radio/what_is_a_radio_wave/) — harmonics, which a frequency multiplier puts to use
- [Software-Defined Radio](/radio/software_defined_radio/) — a receiver that keeps the mixer and does the rest in software

**In Electronics**

- [Transistors](/electronics/transistors/) — the amplifying device in almost every stage
- [Voltage Regulators](/electronics/voltage_regulators/) — the steady DC every stage runs on
