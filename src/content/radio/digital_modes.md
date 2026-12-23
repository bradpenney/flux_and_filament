---
date: "2026-12-22 22:45"
title: "Digital Modes: FT8, RTTY, PSK31 and Packet Radio"
description: "How data goes on the air: digital as agreed values, sound-card modes through an SSB radio, why FT8 is so narrow, and packet radio's digipeaters and ARQ."
heading: "Digital Modes: FT8, RTTY, PSK31 and Packet Radio"
level: Beginner
section: radio
deck:
  file: /downloads/radio/digital_modes.apkg
  cards: 13
  blurb: "Digital as agreed values, sound-card modes through SSB, RTTY, PSK31 and FT8 widths, splatter, packet radio, digipeaters and ARQ."
  detail: "13 concept cards. They join your *Flux & Filament* deck under *Radio*, in *Digital Modes & SDR*, beside the cards from any other article you've added."
---

:::about
The first article in **[Digital Modes & SDR](/radio/digital_modes_and_sdr/)**, the topic after Station & Safety. Covers Basic exam section B-003 (Station Assembly, Practice and Safety), topic B-003-015. Before this: [Modulation](/radio/modulation/) and [Repeaters and Simplex](/radio/repeaters_and_simplex/).
:::

Amateur packet radio began in Canada. In 1978, after getting authorization from the Canadian government, four members of the Montreal Amateur Radio Club started sending ASCII text (the standard computer character code) over VHF with home-built equipment ([Wikipedia, Packet radio](https://en.wikipedia.org/wiki/Packet_radio)). Today most digital operating needs no special hardware at all: a computer's sound card makes audio tones, and an ordinary SSB (single sideband) transceiver puts them on the air.

Three ideas cover it:

1. **Digital means agreed values.** Sender and receiver agree in advance on a small set of values, so a receiver only has to decide which one it heard.
2. **Sound-card modes are audio through SSB.** The mode's width is the width of its audio, which is why dozens of FT8 signals fit where one voice goes, and why too much audio splatters.
3. **Packet radio asks again.** Each packet carries call signs and a check; digipeaters relay it, and a sender that hears no acknowledgement sends it again.

## Idea One: Digital Means Agreed Values

The exam's definition of digital data is precise: it's information **encoded as discrete, pre-agreed values**. Analog information is a quantity that can take any value: the voltage from a microphone, the brightness across a photograph.

Turning one into the other is sampling: measure the analog quantity often enough, and record each measurement as the nearest of the agreed values. An Arduino does exactly this when it reads a sensor, rounding a voltage to one of 1,024 steps; [Reading an Analog Sensor](/electronics/analog_input/) walks through it. Because **any analog information can be converted to digital data** this way, a digital radio system can carry voice and pictures, not just text.

The agreed values are what let digital signals survive noise. A receiver doesn't need to reproduce the signal exactly, only to tell which of a few values was sent. A noisy tone that's still clearly closer to "mark" than to "space" decodes perfectly, and extra bits added for checking can catch, or even repair, the values that came through wrong.

## Idea Two: Sound-Card Modes Are Audio Through SSB

Most HF digital modes are generated as audio by a program on a computer, fed into a transceiver set to upper sideband (USB). [Modulation](/radio/modulation/) showed what SSB does with audio: on USB, a 1,000 Hz tone goes out 1 kHz above the dial frequency. A digital mode is a more carefully shaped set of tones, so whatever width its audio has, its radio-frequency (RF) signal has too.

<figure>
  <img src="/images/radio/digital_modes/widths.svg" alt="Four modes drawn to scale on one audio axis from 0 to 3,000 hertz. One SSB voice signal fills 2 to 3 kilohertz. In the same space, an RTTY signal is two tones 170 hertz apart needing about 250 hertz of receiver, with the next RTTY signal 250 to 500 hertz away. PSK31 signals sit under 100 hertz apart, at least twenty in one voice channel. FT8 signals are 50 hertz wide each, and 39 fit here at once." width="900" loading="lazy">
  <figcaption>The narrower the mode, the more conversations share one voice channel.</figcaption>
</figure>

### Three Modes Side by Side

The three sound-card modes on the exam trade speed for width and for how weak a signal they can copy.

- **RTTY** (radioteletype) is the oldest. It shifts between two tones, mark and space; a typical signal uses a **170 Hz shift** at 45.45 baud (symbols per second) and needs about **250 Hz** of receiver bandwidth ([Wikipedia, Radioteletype](https://en.wikipedia.org/wiki/Radioteletype)). Hence the exam's spacing: set up **250 to 500 Hz** (centre to centre) from a contact in progress.
- **PSK31** (phase-shift keying at 31.25 baud) sends live keyboard-to-keyboard chat at about typing speed by reversing the phase of a single tone. Its signals can sit **less than 100 Hz apart**, so at least twenty PSK31 conversations fit in the space of one voice channel ([Wikipedia, PSK31](https://en.wikipedia.org/wiki/PSK31)).
- **FT8** (named for its designers, Franke and Taylor, and its 8-tone frequency-shift keying) sends short, fixed messages: call signs, a signal report, a grid square. Its 8 tones at 6.25 baud occupy just **50 Hz** ([WSJT-X User Guide](https://wsjt.sourceforge.io/wsjtx-doc/wsjtx-main-2.7.0.html), section 18.2.3), and everyone transmits in **15-second periods**, so a station's clock has to be right to within a second or two.

FT8's narrow width is why **dozens of FT8 contacts can run at once** in the space of a single SSB voice signal: 2,500 Hz holds fifty 50 Hz slots side by side. Its slowness is why it decodes so far down. Spending 12.64 seconds on a 77-bit message, with strong forward error correction (extra bits that let the receiver repair errors on its own), FT8 can copy a signal about **20 dB below the noise** measured in a 2,500 Hz bandwidth: Wikipedia gives −21 dB, and the WSJT-X guide puts the decoding threshold around −20 dB. Of FT8, PSK31, RTTY and CW, FT8 works at the **lowest signal-to-noise ratio**. [Decibels](/radio/decibels/) explains what a negative figure like that means.

### Too Much Audio Splatters

A sound-card mode needs a linear transmitter: every stage after the sound card must amplify the waveform without changing its shape. In practice that means keeping the transmit audio below the level where the transmitter's automatic level control (ALC) starts acting, and turning off any speech compression or processing ([Wikipedia, PSK31](https://en.wikipedia.org/wiki/PSK31)).

Overdrive it and the result is the same as an overdriven voice signal, described in [Modulation](/radio/modulation/): **splatter**, out-of-channel emissions that land on the stations beside you. Narrow modes make it worse to get wrong, because those neighbours may be only 50 Hz away. An ALC meter that moves on every transmission is the sign of too much audio, not of a healthy signal. To check, **ask a local station to confirm your signal is free of splatter**; that it decodes proves only that it's readable, not that it's clean.

## Idea Three: Packet Radio Asks Again

Packet radio sends data in short blocks, packets, using the **AX.25** protocol (Amateur X.25). Every packet carries the sender's call sign, so the station identifies itself in every transmission ([Wikipedia, Packet radio](https://en.wikipedia.org/wiki/Packet_radio)). A **terminal node controller** (TNC) is the modem between the computer and the radio; today it's often software, such as the open-source Dire Wolf ([Wikipedia, AX.25](https://en.wikipedia.org/wiki/AX.25)).

<figure>
  <img src="/images/radio/digital_modes/packet.svg" alt="A packet radio frame has fields for the destination B, the source A, the digipeater D to go through, the data, and a check. Station A can't reach B over a hill, so it sends the frame to the digipeater D on the hilltop, which repeats it to B. B's acknowledgement comes back through D. If A hears no acknowledgement before its timeout, it sends the same packet again: automatic repeat request, ARQ." width="900" loading="lazy">
  <figcaption>The frame names its route; the acknowledgement closes the loop.</figcaption>
</figure>

### Digipeaters and Networks

A **digipeater** (digital repeater) works like the voice repeaters in [Repeaters and Simplex](/radio/repeaters_and_simplex/), with one difference: it doesn't repeat everything it hears. A packet's address field can list digipeaters to pass through, and a digipeater **retransmits only the packets marked for it**, noting in the frame that it has done so ([Wikipedia, AX.25](https://en.wikipedia.org/wiki/AX.25)). Chained together, digipeaters and network nodes form a packet **network**: a way of connecting packet stations so data can travel farther than any one station can reach. The Automatic Packet Reporting System (APRS), on 144.390 MHz in Canada, is packet radio carrying positions and short messages.

### Automatic Repeat Request

Packet's best feature for emergency work is that it knows whether a message arrived. AX.25 uses High-Level Data Link Control (HDLC) framing, in which each frame ends with a check value, the frame check sequence, computed from its contents ([Wikipedia, High-Level Data Link Control](https://en.wikipedia.org/wiki/High-Level_Data_Link_Control)). The receiver recomputes it, and a mismatch means the frame was damaged. A packet that checks out is acknowledged. **Automatic repeat request** (ARQ) is the rule that closes the loop: if the sender hears no acknowledgement within a set time, it sends the packet again ([Wikipedia, Automatic repeat request](https://en.wikipedia.org/wiki/Automatic_repeat_request)).

The check alone only *detects* an error; sending again is what *corrects* it, so the exam counts ARQ as **error correction**. And since the sender either gets an acknowledgement or runs out of retries, packet gives **reliable messaging: guaranteed delivery, or notice of failure**. That is why it suits emergency traffic, where a message silently lost is worse than one known to have failed.

FT8 and packet fix errors in opposite ways. FT8 can't stop to ask, so it sends redundant bits up front and the receiver repairs what it can (forward error correction); packet sends the data once and asks again if it fails (ARQ).

## Common Misconceptions

Four ideas that sound right and aren't.

- **"Digital modes are a different kind of radio."** On HF, most are audio tones through an ordinary SSB transceiver.
- **"An ALC meter that's working means the audio is right."** For a digital mode, ALC action means the audio is too high.
- **"If they decode me, my signal is clean."** A splattering signal can decode perfectly while it interferes with the stations beside it.
- **"Digital modes are secret."** They're published, so anyone can decode them; [What You May Say](/radio/what_you_may_say/) covers why that matters.

## Practice

Four questions on the three ideas.

::::question[1. Fitting In]{collapsed}
An FT8 signal occupies 50 Hz. Roughly how many could sit side by side in a 2,500 Hz SSB passband, and why does the answer matter?

:::tip[Solution]{collapsed}
**About fifty** (2,500 ÷ 50), fewer in practice because signals leave gaps. It's why dozens of FT8 contacts can run at once in the space one SSB voice conversation would take: the mode is narrow.
:::
::::

::::question[2. The Busy Meter]{collapsed}
You're running PSK31, and the ALC meter kicks up on every transmission. The stations you're working decode you fine. Is anything wrong?

:::tip[Solution]{collapsed}
**Yes.** ALC action means the audio is driving the transmitter into limiting, which distorts the waveform and causes **splatter** onto nearby signals, which may be under 100 Hz away. Turn the audio down until the ALC stays quiet, and ask a local station to check that your signal is free of splatter; decoding fine says nothing about that.
:::
::::

::::question[3. Two Ways to Fix an Error]{collapsed}
A packet arrives with one bit flipped. What happens under ARQ, and what would FT8 do with a damaged message instead?

:::tip[Solution]{collapsed}
Under **ARQ**, the receiver's check fails, so it doesn't acknowledge; the sender times out and **sends the packet again**. FT8 can't ask again inside its 15-second period, so it relies on **forward error correction**: redundant bits sent with the message let the receiver repair the damage itself.
:::
::::

::::question[4. Through the Hill]{collapsed}
Station A can't hear station B directly, but both can hear a digipeater on a hill. A digipeater hears hundreds of packets an hour. Which does it repeat?

:::tip[Solution]{collapsed}
**Only the packets addressed through it.** A packet's address field lists the digipeaters it should pass through; the digipeater retransmits the ones that name it and marks them as repeated. It's not a voice repeater that relays everything it hears.
:::
::::

## Quick Recap

:::recap
- **Digital**
  Digital data is encoded as discrete, pre-agreed values; any analog information, voice and pictures included, can be sampled into it. The receiver only has to tell which value was sent.
- **Sound-card modes**
  Audio tones from a computer go through an SSB transceiver on USB, so the RF signal is as wide as the audio. RTTY: two tones 170 Hz apart, about 250 Hz wide; stay 250 to 500 Hz from a contact in progress. PSK31: under 100 Hz apart, at least twenty in a voice channel. FT8: 50 Hz, 15-second periods, and the lowest signal-to-noise ratio of the four.
- **Clean audio**
  Keep the audio below where ALC acts and turn off speech processing; too much audio causes splatter. Ask a local station to confirm your signal is free of splatter.
- **Packet radio**
  AX.25 packets carry call signs, a route, and a check. A digipeater retransmits only packets marked for it; chained stations form a network. ARQ resends anything unacknowledged, which corrects errors and gives guaranteed delivery or notice of failure, the reason packet suits emergencies.
:::

::flashcards

## What's Next

Every signal in this article is easier to find when you can see the band. **[Software-Defined Radio](/radio/software_defined_radio/)** covers receivers that sample a slice of spectrum and draw it as a waterfall, where FT8 and packet bursts show up at a glance.

## Further Reading

**Sources**

- [WSJT-X User Guide](https://wsjt.sourceforge.io/wsjtx-doc/wsjtx-main-2.7.0.html) — FT8's tones, baud rate and 50 Hz bandwidth, and its decoding threshold
- [Wikipedia: PSK31](https://en.wikipedia.org/wiki/PSK31) — the symbol rate, channel spacing, and keeping the audio below ALC
- [Wikipedia: Packet radio](https://en.wikipedia.org/wiki/Packet_radio) — AX.25, digipeaters, and packet's start in Montreal in 1978
- [Wikipedia: Automatic repeat request](https://en.wikipedia.org/wiki/Automatic_repeat_request) — acknowledgements and timeouts, the method behind reliable delivery

**Related Articles**

- [Modulation](/radio/modulation/) — how SSB turns audio into RF, and splatter
- [Repeaters and Simplex](/radio/repeaters_and_simplex/) — voice repeaters, and the APRS frequency on the 2 m band plan
- [Reading an Analog Sensor](/electronics/analog_input/) — sampling an analog voltage into 1,024 agreed values
