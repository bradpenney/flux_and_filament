---
date: "2026-12-07 14:00"
title: "Why Interference Happens: Harmonics, Overload, and Intermod"
description: "Why a ham transmitter shows up on a neighbour's TV or stereo: harmonics, splatter, key clicks, overload, desensitization, intermodulation, audio rectification."
heading: "Why Interference Happens: Harmonics, Overload, and Intermod"
level: Beginner
deck:
  file: /downloads/radio/why_interference_happens.apkg
  cards: 14
  blurb: "Source, path, and victim; harmonics, splatter, key clicks, and parasitics; overload, desensitization, intermodulation, and audio rectification."
  detail: "11 concept cards and 3 practice problems. They join your *Flux & Filament* deck under *Radio*, in *Station & Safety*, beside the cards from any other article you've added."
section: radio
---

<!-- Converted from exploring_radio/docs/why_interference_happens.md by tools/convert.py. -->

:::about
The first article in the **[Station & Safety](/radio/station_and_safety/)** topic. Covers Basic exam section B-008 (Interference and Suppression), topics B-008-001, B-008-003 and B-008-004, and the audio rectification questions of B-008-002. Before this: [Diodes and LEDs](/electronics/diodes_and_leds/), [Transistors](/electronics/transistors/), [Modulation](/radio/modulation/), and [Transmitters and Receivers](/radio/transmitters_and_receivers/).
:::

A transmitter that works perfectly can still put a buzz in a neighbour's speakers, lines across a television picture, or garbled voices on a frequency its owner never touched. Interference complaints are a common way for an amateur station to come to the neighbours' attention, and nearly all of them come down to one of a handful of mechanisms.

Every interference problem has three parts: a **source** (the transmitter), a **path** (the air, or the wires that carry RF, radio-frequency energy, from one to the other) and a **victim** (whatever misbehaves). This article asks one question of every case: which of the three is at fault? That answer decides where the fix goes, and the next article applies the fixes.

1. **Idea One: the signal is wrong.** The transmitter puts energy on frequencies it isn't using. The fault is at the source.
2. **Idea Two: the signal is right, but too strong.** A clean signal reaches equipment that can't ignore it. The fault is at the victim.

<figure>
  <img src="/images/radio/why_interference_happens/three_parts.svg" alt="Every interference problem has a source, the transmitter; a path, the air or the wires; and a victim, whatever misbehaves. Either the signal is wrong, energy on frequencies you are not using: spurious emissions such as harmonics and parasitic oscillations, and out-of-band emissions such as splatter and key clicks, together called unwanted emissions and fixed at the source. Or the signal is right but too strong, and the victim reacts to a clean signal it should ignore: overload, desensitization, intermodulation and audio rectification, fixed at the victim." width="900" loading="lazy">
  <figcaption>Two families of fault, and each is fixed where it lives.</figcaption>
</figure>

## Idea One: The Signal Is Wrong

A transmitter is supposed to occupy only the frequencies its mode needs. The International Telecommunication Union (ITU) Radio Regulations call that the **necessary bandwidth**: "just sufficient to ensure the transmission of information at the rate and with the quality required." Anything outside it is an **unwanted emission**, and the regulations split those into two kinds by where they come from:

- **Out-of-band emissions** sit "immediately outside the necessary bandwidth" and result "from the modulation process": the signal's own edges, spread too wide.
- **Spurious emissions** are "outside the necessary bandwidth and the level of which may be reduced without affecting the corresponding transmission of information." They include harmonics, parasitic oscillations, and the products of mixing. A spurious emission carries nothing useful, so, as the definition says, it can be reduced without affecting the wanted transmission.

(The definitions are in Article 1 of the ITU Radio Regulations, reproduced word for word in the US [47 CFR 2.1](https://www.ecfr.gov/current/title-47/part-2/section-2.1), which is the easiest place to read them.)

### Harmonics

[What Is a Radio Wave?](/radio/what_is_a_radio_wave/#two-words-for-comparing-waves) introduced harmonics as whole-number multiples of a frequency. Every amplifier makes some, because no amplifier is perfectly linear: wherever the output stops being an exact scaled copy of the input, new frequencies appear at two, three, four times the original. A transmitter's output filter is there to keep them tens of decibels below the signal, and it usually does.

They become a problem in two ways. The filter can fail or be bypassed, or a stage can be **overdriven**: pushed with more input than it can handle, so it clips the tops of the waveform and the harmonics grow. Excessive drive to the power amplifier is the classic cause.

<figure>
  <img src="/images/radio/why_interference_happens/harmonics.svg" alt="A transmitter on 21.2 megahertz, in the 15 metre band, also produces weaker harmonics at whole-number multiples: 42.4, 63.6, 84.8 and 106.0 megahertz. The third harmonic falls in TV channel 3, 60 to 66 megahertz, the fourth in channel 6, 82 to 88 megahertz, and the fifth in the FM broadcast band, 88 to 108 megahertz. Bar heights are schematic: in a good transmitter each harmonic is tens of decibels down." width="900" loading="lazy">
  <figcaption>The arithmetic that turns a 15 m signal into a channel 3 complaint.</figcaption>
</figure>

The arithmetic is how you recognize one. A transmitter on the 15 m band (21.0–21.45 MHz) at 21.2 MHz has its third harmonic at 3 × 21.2 = 63.6 MHz, inside VHF television channel 3 (60–66 MHz). A complaint that names **one or two channels, only while you're on one band**, is the signature of a harmonic. Harmonics also land on other amateurs: a signal on 7.1 MHz has its second harmonic at 14.2 MHz and its third at 21.3 MHz, both inside amateur bands, where another station can hear you on a frequency you never tuned to.

### Splatter and Flat-Topping

[Modulation](/radio/modulation/#when-modulation-goes-wrong) covers **splatter**: an overmodulated SSB (single sideband) signal that spreads into its neighbours. It's the textbook out-of-band emission. One more name for the same fault is worth knowing: **flat-topping**. A linear amplifier driven past its limit can't make its voice peaks any bigger, so it flattens them, and that clipping is exactly the non-linearity that spreads the signal. The usual cause is too much microphone gain, and the automatic level control (ALC) meter is the guide to setting it.

### Key Clicks

Morse code switches a carrier on and off. If it switches too abruptly, the signal splashes far beyond the few hundred hertz a CW (continuous wave, Morse) signal needs. The sharp edges are the problem: a fast change in amplitude is, in frequency terms, a wide spread of energy. A distant receiver hears it as a click on each dit and dah, far up and down the band.

<figure>
  <img src="/images/radio/why_interference_happens/key_clicks.svg" alt="Key clicks. One 60 millisecond Morse dit keyed two ways: with hard 0.1 millisecond edges and with shaped 5 millisecond edges. The computed spectra show the shaped signal 70 decibels down at 500 hertz either side of the carrier, while the hard-keyed one is only 39 decibels down there and stays high out past 1.5 kilohertz. Same Morse, same power: the hard edges put energy hundreds of hertz either side." width="900" loading="lazy">
  <figcaption>Computed spectra of one dit at 20 words per minute: only the edges differ.</figcaption>
</figure>

The cure is to round the edges. A transmitter's **keying filter** stretches each rise and fall to a few milliseconds, which costs nothing in readability and drops the energy 500 Hz away by about 30 dB in the figure. When a transmitter that used to be clean starts clicking, check the keying filter, and check the stages after it too: an amplifier driven into clipping squares the rounded edges off again.

A second, separate kind of click stays local. The key's contacts make and break a circuit, and a small spark at the contacts radiates broadband noise that can be heard nearby. That one is a source fault too, cured at the key.

### Parasitic Oscillations

An amplifier is meant to amplify. Give it **unwanted positive feedback**, some of its output finding its way back to its input in the right phase, and it becomes an oscillator instead, generating a signal of its own. These **parasitic oscillations** can appear above or below the operating frequency (an HF, high-frequency, amplifier oscillating somewhere in VHF, very high frequency, is a common case), and they can be strong. Amplifiers carry small **parasitic suppressors**, a resistor and coil that soak up energy at the unwanted frequency, for exactly this reason.

### Shielding: Why the Covers Stay On

A transmitter's metal case is part of its filtering. Inside, oscillators, mixers, and multipliers generate all kinds of frequencies on their way to the one you want, and the output filter only cleans what goes out the antenna connector. Take the cover off and those internal signals radiate directly, as spurious emissions, before any filter can touch them. The same goes for a handheld whose shielding is damaged: another station complaining that you're interfering *near* your frequency points at spurious emissions.

:::danger[Covers Stay On, Power Stays Off]
The case also stands between you and the voltages inside. A solid-state 100 W transceiver runs from 13.8 V but can deliver an RF burn from its output stage; a vacuum-tube linear amplifier runs its tubes at thousands of volts, enough to kill. Its filter capacitors can hold that charge long after the power switch is off. Never operate with a cover removed, and leave the inside of tube equipment to someone trained to discharge it safely.
:::

Every fault in this section starts at the sending station, inside the transmitter or at its key, so every cure does too. The second family is different: the transmitter is clean, and it's still the cause.

## Idea Two: The Signal Is Right, but Too Strong

A clean signal can still cause trouble if it arrives strongly enough. Field strength falls off with distance: the power spreads over an ever larger sphere, so the power per square metre falls with the square of the distance (the **inverse-square law**), and the field strength in volts per metre falls in direct proportion to it. Double the distance and the field halves, 6 dB less. Next door, a neighbour's electronics may sit in a field thousands of times stronger than anything they were designed for.

<figure>
  <img src="/images/radio/why_interference_happens/field_strength.svg" alt="Field strength from 100 watts into a half-wave dipole, falling with distance: about 7.0 volts per metre at 10 metres and 3.5 at 20 metres; doubling the distance halves the field, 6 decibels less. It drops below 1.83 volts per metre, EMCAB-2's criterion for broadcast receivers, at about 38 metres. The curve is a far-field estimate, rough within a wavelength or so, 21 metres on the 20 metre band." width="900" loading="lazy">
  <figcaption>100 W at a neighbour's distance is a strong field by any receiver's standard.</figcaption>
</figure>

A rough number makes the point. In the far field, the field strength from an antenna is about

$$
E \approx \frac{\sqrt{30\,P\,G}}{d}
$$

with *E* in volts per metre, *P* the power in watts, *G* the antenna's gain as a plain ratio over an isotropic antenna (1.64 for a half-wave dipole, its 2.15 dBi), and *d* the distance in metres. For 100 W into a dipole, the top works out to the square root of 4,920, about 70.1, so the field is about 7.0 V/m at 10 m and 3.5 V/m at 20 m. Innovation, Science and Economic Development Canada (ISED) uses **1.83 V/m** as the line for broadcast receivers in its Electromagnetic Compatibility Advisory Bulletin EMCAB-2, covered in [Antennas and Neighbours](/radio/antennas_and_neighbours/#interference-complaints-emcab-2); this station crosses it at about 38 m. The formula is only an estimate closer than a wavelength or so, but no correction turns a neighbour's house into a weak-signal location.

What a strong signal does depends on where it gets in.

### Overload

A receiver's first stages, its **front end**, are built to handle microvolts. A strong signal nearby, even one far from the frequency the receiver is tuned to, can push the first amplifier or mixer out of its linear range, and then the receiver behaves badly across the board. This is **fundamental overload**: the transmitter's own, intended signal, too strong for the victim.

Its signature is that it doesn't care about frequency. Change bands, and the television still shows lines; the interference follows you to every band you use. Contrast that with a harmonic, which hits one channel from one band.

### Desensitization

**Desensitization** ("desense") is overload's quieter form. A strong signal near the receiver's frequency makes the receiver turn its gain down, through its automatic gain control (AGC) or by compressing its front end, and every weak signal disappears along with it. Nothing new is heard; things just go quiet.

Two stations operating near each other on the same band show it best. At a club field day, a CW station and an SSB station on the same band a few metres apart will desense each other's receivers every time either transmits. Two mobile stations talking through a repeater can lose each other the same way as they pull up side by side: each one's transmitter is now strong enough at the other's receiver to swamp it.

### Intermodulation

When a device isn't linear, two signals going in don't just come out louder. They **mix**, producing new frequencies at their sums and differences, the same process a [superheterodyne's mixer](/radio/transmitters_and_receivers/#idea-two-the-superheterodyne-receiver) uses on purpose. **Intermodulation** ("intermod") is that mixing happening where nobody wants it.

The troublesome products are usually the **third-order** ones, at twice one frequency minus the other: 2f1 − f2 and 2f2 − f1. They land close to the original signals, often right where a receiver is listening.

<figure>
  <img src="/images/radio/why_interference_happens/intermod.svg" alt="Intermodulation. Two strong land-mobile transmitters nearby, at 152.48 and 158.70 megahertz, mix in a receiver pushed out of its linear range. The third-order products land at twice f1 minus f2, 146.26 megahertz, inside the 2 metre band, 144 to 148 megahertz, and at twice f2 minus f1, 164.92 megahertz. Neither station sent the 146.26 megahertz signal." width="900" loading="lazy">
  <figcaption>2 × 152.48 − 158.70 = 146.26 MHz: a signal neither station sent, in the middle of 2 m.</figcaption>
</figure>

Two land-mobile transmitters at 152.48 MHz and 158.70 MHz are both outside the 2 m amateur band (144–148 MHz, RBR-4 Schedule I). Mixed in an overloaded receiver, they produce 2 × 152.48 − 158.70 = 146.26 MHz, right in the band. What you hear is a jumble of both stations' audio, with their different modulations, on a frequency neither of them uses. It often starts the day a handheld is connected to a big outside antenna: the antenna's gain delivers both signals strongly enough to overload a front end that coped with its rubber duck.

The mixing doesn't have to happen in a receiver at all. A corroded joint in a fence, a gutter, or a tower acts as a crude diode, and two strong signals reaching it can mix there and re-radiate the product. Hams call it the "rusty bolt effect"; it's intermodulation outside the radio.

### Audio Rectification

Some victims have no radio in them at all. A stereo amplifier, a public address system, a telephone, or a set of computer speakers can still reproduce an amateur's transmission, because every transistor and diode contains a **junction**, and a junction is a [diode](/electronics/diodes_and_leds/). RF picked up by a speaker lead or a microphone cable reaches the first junction it meets, which **rectifies** it: it passes the RF one way more than the other and recovers the signal's envelope, the outline traced by the peaks of the RF wave as its strength changes, the same job a crystal radio's detector does.

<figure>
  <img src="/images/radio/why_interference_happens/rectification.svg" alt="Audio rectification. RF picked up by a speaker or microphone lead reaches a semiconductor junction, which detects its envelope. SSB voice, whose envelope follows the speech, comes out as distorted, muffled speech. CW, a carrier switched on and off, comes out as clicks or a hum in time with the keying. FM has a constant envelope, so it gives a thump at key-up and key-down and little else. The volume control can't help when the RF gets in after it, at the power amplifier." width="900" loading="lazy">
  <figcaption>What comes out depends on the envelope, which depends on the mode.</figcaption>
</figure>

What the victim hears depends on the mode:

- **SSB** has an envelope that follows the speech, so out comes **distorted, muffled speech**.
- **CW** is a carrier switched on and off, so out comes **on-and-off clicking or humming** in time with the Morse.
- **FM** (frequency modulation) has a constant envelope. Rectified, it's a steady DC (direct current) shift that a speaker doesn't reproduce, so it's heard mostly as a thump when the transmitter keys up and down.

Two clues identify it. The transmission is heard in a device with **no RF circuitry at all**, or heard **across the whole dial** of a radio receiver, because it isn't being received through the tuner. And turning the volume down doesn't help when the RF enters after the volume control, typically at the power amplifier through the speaker leads.

The leads are the reason. A pair of speaker wires several metres long is an antenna: a few metres is a sizeable fraction of a wavelength at HF (a quarter wave on the 10 m band is about 2.6 m). The way RF travels on those wires decides what will stop it, and that's where the cures begin.

## The Path: How RF Gets In

Between source and victim, RF takes one of two routes:

- **Radiated:** through the air, straight into the victim's antenna, its circuit boards, or its leads acting as antennas.
- **Conducted:** along a wire. A signal picked up on one cable travels into the equipment it plugs into, and the AC (alternating current) power wiring carries RF from room to room.

On cables, RF travels in two ways that the cures treat differently. **Differential mode** is the normal way signals travel on a pair: equal and opposite currents on the two conductors. **Common mode** is the same current flowing the same direction on every conductor at once, the whole cable acting as one wire. [Feedlines](/radio/feedlines/#balanced-and-unbalanced-the-balun) met common mode on the outside of a coax shield. Pickup on speaker leads, telephone cords, and power cords is mostly common mode, which is why a ferrite choke around the whole cable, as in [Reactance and Impedance](/radio/reactance_and_impedance/#putting-reactance-to-work-chokes-and-bypass-capacitors), so often works.

## The First Question: When Does It Happen?

Every mechanism in this article leaves a different fingerprint, and the fastest way to tell them apart is to ask when the interference happens. It's the question to ask before touching anything, because its answer says whether to work on your own station or on the victim.

<figure>
  <img src="/images/radio/why_interference_happens/first_question.svg" alt="The first diagnostic question: when does it happen? If it happens whenever you transmit on every band, it is overload or audio rectification: the victim is too sensitive, so fix it there. On one band and one channel only: a harmonic or spurious emission, so the transmitter is at fault. Near another station on the same band: desensitization, cured by distance and filtering at both ends. As a blend of other signals: intermodulation, cured by a filter ahead of the receiver." width="900" loading="lazy">
  <figcaption>The pattern of the complaint points to the mechanism, and the mechanism to the fix.</figcaption>
</figure>

That explains the television in the opening paragraph. A neighbour's television shows lines whenever you transmit, on any band: overload, a victim problem, and a high-pass filter at the TV is the first thing to try. The lines appear on channel 3 only while you're on 15 m: a harmonic, a source problem, and the filter belongs at your transmitter.

## Common Misconceptions

- **"If my signal is clean, interference isn't my concern."** A clean signal still causes overload and audio rectification. The fix may belong at the victim, but the conversation with the neighbour is still yours.
- **"Interference on every band means my transmitter is dirty."** The opposite: interference that follows you from band to band points at the victim's overload. A dirty transmitter usually shows on specific frequencies.
- **"Harmonics are a sign of a broken transmitter."** Every transmitter makes them. A working one keeps them far enough down not to matter.
- **"Intermod is someone else transmitting on my frequency."** No one is on that frequency. The signal is made in the receiver, or in a rusty joint, from two strong signals elsewhere.
- **"Equipment with no radio in it can't pick up radio."** Any junction is a detector, and any long lead is an antenna.

## Practice

::::question[1. Which Channel?]{collapsed}
You're transmitting on 28.4 MHz. Which harmonic might show up in TV channel 2 (54–60 MHz), and at what frequency?

:::tip[Solution]{collapsed}
**The second harmonic, 56.8 MHz**: 2 × 28.4 = 56.8 MHz, inside 54–60 MHz.
:::
::::

::::question[2. Every Band]{collapsed}
A neighbour's stereo buzzes whenever you transmit, and switching from 40 m to 20 m to 15 m makes no difference. Source fault or victim fault? Which mechanism?

:::tip[Solution]{collapsed}
**A victim fault.** Interference that follows you to every band isn't a harmonic. In an audio system with no tuner, it's **audio rectification**; in a receiver or television, **overload**.
:::
::::

::::question[3. The Third Signal]{collapsed}
Strong transmitters at 145.40 MHz and 146.10 MHz are both near your receiver. Where are the two third-order intermodulation products?

:::tip[Solution]{collapsed}
2 × 145.40 − 146.10 = **144.70 MHz**, and 2 × 146.10 − 145.40 = **146.80 MHz**. Both are in the 2 m band, which is why intermod is so often heard on amateur frequencies.
:::
::::

::::question[4. Twice as Far]{collapsed}
Moving an antenna from 15 m to 30 m away from a neighbour's house: what happens to the field strength there, in volts per metre and in decibels?

:::tip[Solution]{collapsed}
It **halves**, 6 dB less. Field strength falls in proportion to distance (power density with its square), so doubling the distance halves the field.
:::
::::

::::question[5. The Clicks]{collapsed}
A distant station reports clicks far either side of your CW signal, and your keying filter checks out fine. Where do you look next, and why?

:::tip[Solution]{collapsed}
**The stages after the keying filter.** An overdriven or clipping amplifier squares the shaped edges off again, and sharp edges are what spread the signal.
:::
::::

::::question[6. Field Day]{collapsed}
Two stations at a field day are both on 20 m, one on CW and one on SSB, a few metres apart. The SSB operator loses weak stations every time the CW station keys. What's happening, and is either transmitter at fault?

:::tip[Solution]{collapsed}
**Desensitization.** The CW signal is so strong at the SSB receiver that it cuts the receiver's gain. Neither transmitter needs to be dirty; the fix is distance and filtering.
:::
::::

## Quick Recap

:::recap
- **Source, path, victim**
  Every interference problem has a source, a path and a victim. Working out which one is at fault comes before fixing anything.
- **Unwanted emissions**
  Out-of-band emissions, such as splatter and key clicks, come from the modulation; spurious emissions, such as harmonics, parasitics and mixing products, fall outside the signal altogether. Both are fixed at the transmitter.
- **Harmonics**
  Harmonics are whole-number multiples of the operating frequency, and an overdriven stage makes more of them. Interference on one TV channel, only while you're on one band, points to a harmonic.
- **Overload and desense**
  Overload is a clean signal too strong for a receiver's front end, and it follows you to every band. Desense is its quieter form, where weak signals simply vanish.
- **Intermodulation**
  When two strong signals mix in a non-linear device, often producing 2f₁ − f₂, a third signal appears that neither station sent.
- **Audio rectification**
  Equipment with no radio in it can still pick up RF on its leads and detect it at a semiconductor junction. SSB comes out as muffled speech and CW as clicks or hum, and the volume control can't help when the RF gets in after it.
:::

::flashcards

## What's Next

Knowing where the fault lives is half the job. [Curing Interference](/radio/curing_interference/) puts the fixes in place: low-pass filters at the transmitter, high-pass and band-pass filters at the victim, ferrite chokes on leads, and the step-by-step way to work through a complaint with a neighbour.

## Further Reading

**Regulations**

- [EMCAB-2](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/safety-and-compliance/electromagnetic-compatibility-advisory-bulletins-emcab/emcab-2-criteria-resolution-immunity-complaints-involving-fundamental-emissions-radiocommunications) — ISED's field-strength criteria for deciding who fixes an immunity complaint
- [47 CFR 2.1](https://www.ecfr.gov/current/title-47/part-2/section-2.1) — the ITU Radio Regulations' definitions of necessary bandwidth, out-of-band, spurious, and unwanted emissions, reproduced verbatim

**Related Articles**

- [Antennas and Neighbours](/radio/antennas_and_neighbours/) — EMCAB-2 in detail, and the rules for siting an antenna
- [Modulation](/radio/modulation/) — splatter, chirp, and overdeviation
- [Transmitters and Receivers](/radio/transmitters_and_receivers/) — the front end, the mixer, and AGC that overload and desense act on
- [Feedlines](/radio/feedlines/) — common-mode current and the choke balun

**In Electronics**

- [Diodes and LEDs](/electronics/diodes_and_leds/) — the junction that rectifies RF in audio equipment
- [Transistors](/electronics/transistors/) — linear amplification, and the clipping that makes harmonics
