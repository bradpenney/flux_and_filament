---
date: "2026-10-09 03:30"
title: "Reactance and Impedance: How Coils and Capacitors Treat Each Frequency"
description: "Reactance in ohms: an inductor's rises with frequency (2πfL), a capacitor's falls (1/2πfC). Why an RF choke and a bypass capacitor stop RF but pass audio."
heading: "Reactance and Impedance: How Coils and Capacitors Treat Each Frequency"
level: Beginner
deck:
  file: /downloads/radio/reactance_and_impedance.apkg
  cards: 8
  blurb: "Reactance in ohms, why inductors resist RF and capacitors pass it, chokes and bypass capacitors, and impedance."
  detail: "5 concept cards and 3 practice problems. They join your *Flux & Filament* deck under *Radio*, in *Radio Fundamentals*, beside the cards from any other article you've added."
section: radio
---

<!-- Converted from exploring_radio/docs/reactance_and_impedance.md by tools/convert.py. -->

:::about
The third article in the **[Radio Fundamentals](/radio/radio_fundamentals/)** topic, after [Decibels](/radio/decibels/). Covers Basic exam section B-005 (Basic Electronics and Theory), topic B-005-010. Before this: [Capacitors](/electronics/capacitors/) and [Inductors](/electronics/inductors/).
:::

A microphone cable picks up your own transmitter and the audio starts to buzz. You clip a ferrite core around the cable and the buzz is gone, while your voice comes through exactly as before. The ferrite didn't know which signal was which. It just treats different frequencies very differently, and so does every coil and capacitor in a radio.

Two ideas explain it:

1. **Reactance is opposition that depends on frequency.** It's measured in ohms like resistance, but an inductor's reactance rises with frequency and a capacitor's falls. At audio and at radio frequencies (RF), the same part's reactance can differ by a factor of thousands.
2. **Impedance is the total opposition to alternating current (AC).** It's the ratio of AC voltage to AC current, and it combines resistance and reactance, though not by simple addition.

[Capacitors](/electronics/capacitors/) and [Inductors](/electronics/inductors/) in the Electronics section explain *why* each one's opposition moves with frequency. This article puts numbers on it.

## Idea One: Reactance, in Ohms

Reactance has the symbol *X* and is measured in ohms. For an inductor of *L* henries and a capacitor of *C* farads, at a frequency of *f* hertz:

$$
X_L = 2\pi f L \qquad\qquad X_C = \frac{1}{2\pi f C}
$$

- **Inductive reactance rises with frequency.** *f* is on top: double the frequency and the reactance doubles. A coil is nearly a short circuit to DC and low frequencies and a growing obstacle as the frequency climbs.
- **Capacitive reactance falls with frequency.** *f* is underneath: double the frequency and the reactance halves. A capacitor blocks DC, resists low frequencies, and passes high ones easily. Put the other way, its reactance increases as the frequency decreases.

<figure>
  <img src="/images/radio/reactance_and_impedance/curves.svg" alt="A log-log graph of reactance against frequency from 100 hertz to 100 megahertz. The reactance of a 1 millihenry inductor rises in a straight line, from about 6 ohms at 1 kilohertz to about 44 kilohms at 7 megahertz. The reactance of a 10 nanofarad capacitor falls in a straight line, from about 16 kilohms at 1 kilohertz to about 2 ohms at 7 megahertz. The audio range and the HF range are shaded. The two lines cross near 50 kilohertz." width="760" loading="lazy">
  <figcaption>Ten times the frequency: ten times the coil's reactance, a tenth of the capacitor's.</figcaption>
</figure>

Two ordinary parts, at an audio frequency and at a 40 m frequency:

| Part | At 1 kHz (audio) | At 7 MHz (40 m) |
|---|---|---|
| 1 mH inductor | $$2\pi \times 1{,}000 \times 0.001$$ ≈ 6.3 Ω | $$2\pi \times 7{,}000{,}000 \times 0.001$$ ≈ 44,000 Ω |
| 10 nF capacitor | ≈ 15,900 Ω | ≈ 2.3 Ω |

Seven thousand times the frequency means seven thousand times the coil's reactance, and one seven-thousandth of the capacitor's. That enormous swing is what makes both parts useful.

Reactance also differs from resistance in where the energy goes. A resistor turns energy into heat. An ideal coil or capacitor stores energy for part of each cycle, in a magnetic or electric field, and hands it back in the next. So reactance limits AC current without wasting power.

## Putting Reactance to Work: Chokes and Bypass Capacitors

The ferrite on the microphone cable, and its partner the **bypass capacitor**, a capacitor that gives RF a short path to ground, use exactly those numbers.

<figure>
  <img src="/images/radio/schematics/rf_filter.svg" alt="A schematic: audio plus stray RF comes in from the left, passes through a 1 millihenry RF choke in series, and continues to the audio amplifier on the right. At the junction after the choke, a 10 nanofarad bypass capacitor connects to ground." width="560" loading="lazy">
  <figcaption>A series choke and a capacitor to ground: the classic RF filter on an audio or power lead.</figcaption>
</figure>

- **The RF choke, in series.** A coil, or a ferrite core around a cable, which acts as a coil of one turn, has **high reactance at radio frequencies**, so it blocks RF trying to travel along the lead. It has **low reactance at low frequencies**, so the audio or DC meant to flow through it passes almost untouched. A ferrite core goes one step further: at RF, the ferrite material also turns much of the unwanted energy into heat, so its opposition there is partly resistance rather than pure reactance ([Ferrite bead](https://en.wikipedia.org/wiki/Ferrite_bead)). The question bank describes it simply as high reactance at RF.
- **The bypass capacitor, to ground.** It has **low reactance at radio frequencies**, so any RF that reaches it takes the easy path to ground instead of continuing into the amplifier. It has **high reactance at audio frequencies**, so it has little effect on the audio, which carries on to the amplifier.

<figure>
  <img src="/images/radio/reactance_and_impedance/choke_bypass.svg" alt="Two panels comparing a 1 millihenry choke in series and a 10 nanofarad bypass capacitor to ground, on a log scale. At 1 kilohertz, audio: the choke is 6.3 ohms, low, so audio passes, and the bypass capacitor is 16 kilohms, high, so audio stays on the line; audio reaches the amplifier. At 7 megahertz, RF: the choke is 44 kilohms, high, so RF is blocked, and the capacitor is 2.3 ohms, low, so RF is shunted to ground; RF never gets there." width="760" loading="lazy">
  <figcaption>Same parts, opposite roles: each frequency sees a different circuit.</figcaption>
</figure>

The same pair turns up all over a station: on power leads, on speaker and microphone lines, and inside equipment, keeping RF where it belongs.

## Idea Two: Impedance, the Total Opposition

Most real circuits have resistance and reactance together: a coil has the resistance of its wire, an antenna has both. **Impedance**, symbol *Z*, is the total opposition to alternating current, and it's defined the same way resistance is in [Ohm's law](/electronics/ohms_law/): the ratio of AC voltage to AC current.

$$
Z = \frac{V}{I}
$$

Resistance and reactance don't simply add, though. In a reactance, the current is a quarter-cycle out of step with the voltage: it lags behind in an inductor and leads in a capacitor. In a resistance they're in step. So the two combine at right angles, like the sides of a right triangle, and for a resistance and a reactance in series:

$$
Z = \sqrt{R^2 + X^2}
$$

<figure>
  <img src="/images/radio/reactance_and_impedance/impedance.svg" alt="A right triangle. The horizontal side is resistance, 30 ohms; the vertical side is reactance, 40 ohms; the hypotenuse is impedance, 50 ohms. Impedance equals the square root of R squared plus X squared: the square root of 30 squared plus 40 squared is the square root of 2,500, which is 50 ohms, not 30 plus 40 equals 70." width="760" loading="lazy">
  <figcaption>30 Ω of resistance and 40 Ω of reactance make 50 Ω of impedance, not 70.</figcaption>
</figure>

Impedance is the number radio equipment is built around. Amateur transceivers are normally designed to deliver their power into 50 Ω, and common coaxial cable is made to match. Getting an antenna system to look like 50 Ω to the transmitter is a large part of what antennas and feedlines are about.

## Common Misconceptions

- **"A capacitor's reactance rises with frequency."** It falls. The inductor's rises.
- **"Reactance burns power like resistance."** An ideal reactance stores and returns energy; only resistance turns it into heat.
- **"Impedance is resistance plus reactance."** They combine at right angles: √(R² + X²).
- **"A choke blocks everything."** It blocks high frequencies; DC and audio pass straight through.

## Practice

::::question[1. Coil and Frequency]{collapsed}
How does an inductor's reactance change as the frequency of the applied AC increases?

:::tip[Solution]{collapsed}
It **increases**. X<sub>L</sub> = 2πfL, with *f* on top.
:::
::::

::::question[2. Capacitor and Frequency]{collapsed}
When does a capacitor's reactance increase?

:::tip[Solution]{collapsed}
As the **frequency decreases**. X<sub>C</sub> = 1 ÷ 2πfC, with *f* underneath.
:::
::::

::::question[3. The Ferrite Core]{collapsed}
What property lets a ferrite core on a cable stop an interfering radio signal?

:::tip[Solution]{collapsed}
Its **high reactance at radio frequencies**.
:::
::::

::::question[4. The Bypass Capacitor]{collapsed}
Why does an RF bypass capacitor across an audio line have little effect on the audio?

:::tip[Solution]{collapsed}
Its **reactance is high at audio frequencies**, so audio doesn't flow through it to ground. At RF its reactance is low, so it diverts the RF.
:::
::::

::::question[5. Voltage over Current]{collapsed}
What term is the ratio of AC voltage to AC current in a circuit?

:::tip[Solution]{collapsed}
**Impedance.**
:::
::::

::::question[6. Combining]{collapsed}
A circuit has 30 Ω of resistance in series with 40 Ω of reactance. What's its impedance?

:::tip[Solution]{collapsed}
√(30² + 40²) = √2,500 = **50 Ω**.
:::
::::

## Quick Recap

:::recap
- **Reactance**
  Reactance is opposition to AC that depends on frequency, measured in ohms. A coil or capacitor stores energy and hands it back rather than wasting it as heat.
- **Inductors**
  A coil's reactance, X<sub>L</sub> = 2πfL, rises with frequency. It passes DC and audio but resists RF.
- **Capacitors**
  A capacitor's reactance, X<sub>C</sub> = 1 ÷ 2πfC, falls with frequency. It blocks DC but passes RF.
- **Chokes and bypasses**
  A choke in series stops RF from travelling along a lead, and a capacitor to ground drains it away. Neither has much effect on audio.
- **Impedance**
  Impedance is the total opposition to AC, the ratio of AC voltage to AC current. Resistance and reactance combine as √(R² + X²), not by simple addition.
:::

::flashcards

## What's Next

The two lines on the graph cross: at one frequency, the coil's reactance exactly equals the capacitor's. That crossing is resonance, the reason a radio can pick one station out of the many on the air: [Resonance and Tuned Circuits](/radio/resonance/).

## Further Reading

**In Electronics**

- [Capacitors](/electronics/capacitors/) — why a capacitor's opposition to AC falls with frequency
- [Inductors](/electronics/inductors/) — why a coil's rises, and what chokes are for
- [Ohm's Law and Power](/electronics/ohms_law/) — the voltage-over-current ratio that impedance extends

**Related Articles**

- [Decibels: Ratios You Can Add](/radio/decibels/) — the previous article in Radio Fundamentals
- [What Is a Radio Wave?](/radio/what_is_a_radio_wave/) — frequency, the variable everything here depends on
- [Curing Interference](/radio/curing_interference/) — chokes, bypass capacitors, and full filters at work on interference
