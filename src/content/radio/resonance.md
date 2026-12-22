---
date: "2026-10-09 04:30"
title: "Resonance and Tuned Circuits: Picking One Frequency Out of Thousands"
description: "Resonance, where a coil's reactance equals a capacitor's: the resonant frequency, series and parallel circuits, bandwidth, and how receivers and traps use it."
heading: "Resonance and Tuned Circuits: Picking One Frequency Out of Thousands"
level: Beginner
deck:
  file: /downloads/radio/resonance.apkg
  cards: 8
  blurb: "Resonance where the reactances cancel, series and parallel tuned circuits, bandwidth and Q, and traps."
  detail: "6 concept cards and 2 practice problems. They join your *Flux & Filament* deck under *Radio*, in *Radio Fundamentals*, beside the cards from any other article you've added."
section: radio
---

<!-- Converted from exploring_radio/docs/resonance.md by tools/convert.py. -->

:::about
The fourth article in the **[Radio Fundamentals](/radio/radio_fundamentals/)** topic, after [Reactance and Impedance](/radio/reactance_and_impedance/). Covers Basic exam section B-005 (Basic Electronics and Theory), topic B-005-012, and the trap question in B-006-008. Before this: [Capacitors](/electronics/capacitors/), [Inductors](/electronics/inductors/), and [Reactance and Impedance](/radio/reactance_and_impedance/).
:::

An antenna delivers every signal it can catch to the receiver at once: broadcast stations, amateurs on every band, lightning crashes from three provinces away. Turning the tuning knob picks one of them and makes the rest disappear. The part doing the picking is usually just a coil and a capacitor.

Two ideas explain how:

1. **Resonance is where a coil's reactance equals a capacitor's.** One rises with frequency and the other falls, so there's exactly one frequency where they're equal. There, they cancel each other out.
2. **How the parts are connected decides what resonance does.** In series, a tuned circuit has its *lowest* impedance at resonance and passes that frequency; in parallel, its *highest*, and blocks it. Either way, resistance sets how wide a range of frequencies it responds to.

This builds directly on [Reactance and Impedance](/radio/reactance_and_impedance/), where the two reactance lines cross.

## Idea One: Where the Reactances Meet

An inductor's reactance rises with frequency; a capacitor's falls. Plot both and the lines cross at one point. That frequency is the **resonant frequency**, and **resonance** is the condition where the inductive reactance and capacitive reactance are equal.

<figure>
  <img src="/images/radio/resonance/crossing.svg" alt="A log-log graph from 2 to 25 megahertz. The reactance of a 10 microhenry coil rises and the reactance of a 50 picofarad capacitor falls; they cross at 7.12 megahertz, where both are 447 ohms. Below resonance the capacitor dominates, above it the coil does, and at resonance they cancel." width="760" loading="lazy">
  <figcaption>A 10 µH coil and a 50 pF capacitor resonate in the 40 m band.</figcaption>
</figure>

They don't just match; they cancel. In a coil the current lags the voltage by a quarter-cycle, and in a capacitor it leads by a quarter-cycle, so their effects pull in exactly opposite directions. Engineers write inductive reactance as positive and capacitive reactance as negative, which is why the exam also describes resonance as the reactances being "equal and opposite in sign." At resonance their sum is zero, and only the circuit's resistance is left.

Setting 2πfL equal to 1 ÷ 2πfC and solving for *f* gives the resonant frequency:

$$
f = \frac{1}{2\pi\sqrt{LC}}
$$

For a 10 µH coil and a 50 pF capacitor, that's 7.12 MHz, where each reactance is about 447 Ω. Three things follow from the formula:

- **It takes both parts.** A tuned circuit needs an inductor and a capacitor; neither alone resonates.
- **Changing either part retunes it.** *L* and *C* are under a square root, so it takes four times the capacitance to halve the frequency: 200 pF with the same coil tunes 3.56 MHz, and 12.5 pF tunes 14.2 MHz. A tuning knob turning a variable capacitor is doing exactly this.
- **Resistance doesn't move it.** *R* isn't in the formula. Adding a resistor to a series tuned circuit leaves the resonant frequency where it was, though it changes how sharply the circuit responds. In a parallel tank, resistance in the coil's own wire nudges the frequency very slightly, too little to matter in most circuits.

## Idea Two: Series or Parallel

The same coil and capacitor behave in opposite ways depending on how they're connected.

<figure>
  <img src="/images/radio/schematics/series_lc.svg" alt="A series tuned circuit: an AC source, a 10 microhenry coil and a 50 picofarad capacitor in one loop." width="320" loading="lazy">
  <figcaption>Series (left): one path through both parts. Parallel (right): two paths side by side.</figcaption>
</figure>

- **Series: lowest impedance.** With the coil and capacitor in series, the current has to go through both. At resonance their reactances cancel, so the impedance falls to just the resistance of the circuit, and the **current reaches its maximum**. A series tuned circuit passes its resonant frequency and resists the rest.
- **Parallel: highest impedance.** With the coil and capacitor side by side, the same cancellation works the other way. At resonance, energy sloshes back and forth between the coil's magnetic field and the capacitor's electric field, and very little current needs to flow in from outside. To the circuit feeding it, a parallel tuned circuit, often called a **tank**, looks like a very **high impedance** at its resonant frequency.

<figure>
  <img src="/images/radio/resonance/series_parallel.svg" alt="Two graphs of impedance against frequency from 5 to 10 megahertz, for a 10 microhenry coil and a 50 picofarad capacitor. Series: the impedance dips sharply to its lowest at the 7.12 megahertz resonance, where the current is greatest, so the circuit passes that frequency. Parallel: the impedance peaks sharply at the same frequency, so the circuit blocks it." width="760" loading="lazy">
  <figcaption>The same two parts: a sharp dip in series, a sharp peak in parallel.</figcaption>
</figure>

### Bandwidth

A tuned circuit has one resonant frequency, but it responds significantly over a range around it. That range is its **bandwidth**, usually measured between the points where the response has fallen to half power: −3 dB, as [Decibels](/radio/decibels/) explains.

<figure>
  <img src="/images/radio/resonance/bandwidth.svg" alt="Power delivered by a series tuned circuit of 10 microhenries and 50 picofarads, against frequency from 5.5 to 8.7 megahertz, for two series resistances. With 5 ohms the response is a narrow spike about 80 kilohertz wide at the half-power points; with 50 ohms it is a broad hump about 800 kilohertz wide. Both are centred on 7.12 megahertz." width="760" loading="lazy">
  <figcaption>Ten times the resistance, ten times the bandwidth, same centre.</figcaption>
</figure>

Resistance sets the width. The sharpness is called the circuit's **Q**, its quality factor: for a series circuit, the reactance at resonance divided by the series resistance. For a parallel tank it's the other way round: the resistance across the tank divided by the reactance, so a parallel tank gets sharper as that resistance gets *higher*. With 5 Ω of resistance, Q is about 447 ÷ 5 ≈ 89 and the bandwidth about 7.12 MHz ÷ 89 ≈ 80 kHz. With 50 Ω, Q drops to about 9 and the bandwidth grows to about 800 kHz. A receiver wants a narrow response to separate stations; a circuit that has to cover a whole band wants a broader one.

## Where Tuned Circuits Work

- **Selecting a signal.** A receiver's resonant circuits select the desired signal frequency and reject the others. Each stage of tuning narrows the field further.
- **Traps on antennas.** A **trap** is a coil and capacitor in parallel, placed partway along an antenna wire. On its resonant frequency it's a very high impedance, so it cuts off the wire beyond it; on lower frequencies it passes the current on. One antenna, two bands.

<figure>
  <img src="/images/radio/resonance/trap_dipole.svg" alt="A dipole with a trap, a parallel coil and capacitor, partway along each side. Top: on the trap's own resonant frequency the traps are high impedance, so only the inner sections of wire radiate and the outer sections are cut off. Bottom: on a lower band the traps pass the current on, and the whole wire radiates." width="760" loading="lazy">
  <figcaption>The trap's parallel resonance switches the outer wire in and out by frequency.</figcaption>
</figure>

- **The antenna itself.** A wire antenna has inductance and capacitance spread along its length, so it resonates too. Like any tuned circuit, it resonates lower if you add to it: a longer wire, or a coil in series, lowers its resonant frequency, and shortening it raises the frequency. The starting length comes from the wavelength, as [What Is a Radio Wave?](/radio/what_is_a_radio_wave/) shows.

## Common Misconceptions

- **"At resonance the reactances add up."** They cancel: equal in size, opposite in sign.
- **"Every tuned circuit has low impedance at resonance."** Only series circuits. Parallel circuits have high impedance.
- **"A resistor shifts the resonant frequency."** It widens the bandwidth; the frequency stays put.
- **"Double the capacitance, halve the frequency."** It takes four times the capacitance, because of the square root.

## Practice

::::question[1. The Condition]{collapsed}
What condition defines resonance?

:::tip[Solution]{collapsed}
**Inductive reactance and capacitive reactance are equal** (and opposite in sign, so they cancel).
:::
::::

::::question[2. The Parts]{collapsed}
What two components are needed to make a tuned circuit?

:::tip[Solution]{collapsed}
An **inductor and a capacitor**.
:::
::::

::::question[3. Parallel at Resonance]{collapsed}
What impedance does a parallel tuned circuit present at resonance?

:::tip[Solution]{collapsed}
**High impedance.**
:::
::::

::::question[4. Series at Resonance]{collapsed}
What happens to the current in a series RLC circuit (a resistor, coil and capacitor in one loop) tuned to the source's frequency?

:::tip[Solution]{collapsed}
It **reaches its maximum**, because the impedance is at its lowest.
:::
::::

::::question[5. Adding Resistance]{collapsed}
You add a resistor to a resonant circuit. What happens to the resonant frequency?

:::tip[Solution]{collapsed}
**Nothing.** Resistance isn't in the formula; it only widens the bandwidth.
:::
::::

::::question[6. The Trap]{collapsed}
What is an antenna trap made of?

:::tip[Solution]{collapsed}
**A coil and a capacitor in parallel.**
:::
::::

## Quick Recap

:::recap
- **Resonance**
  At one frequency a coil's reactance equals a capacitor's, and because the two are opposite in sign they cancel. That frequency is f = 1 ÷ 2π√(LC).
- **Retuning**
  Changing L or C moves the resonant frequency, and four times the capacitance halves it. Resistance changes how sharp the response is, not where it sits.
- **Series**
  A series circuit has its lowest impedance and greatest current at resonance, so it passes that one frequency.
- **Parallel**
  A parallel tank has its highest impedance at resonance, which makes it useful as a trap or a filter that blocks one frequency.
- **Bandwidth**
  Bandwidth is the range of frequencies the circuit responds to, measured between the half-power points. In a series circuit, more resistance means a lower Q and a wider bandwidth.
:::

::flashcards

## What's Next

Resonance completes this topic's circuit ideas. The next step is what a transmitter does to the carrier it tunes: [Modulation](/radio/modulation/) covers CW, AM, single sideband, and FM, and why each takes the bandwidth it does.

## Further Reading

**Sources**

- [Amateur basic questions, ISED](https://ised-isde.canada.ca/site/amateur-radio-operator-certificate-services/en/downloads) — the full Basic Qualification question bank, the source of this article's exam answers
- [LC circuit, Wikipedia](https://en.wikipedia.org/wiki/LC_circuit) — the resonant frequency, and why series and parallel circuits behave oppositely
- [Q factor, Wikipedia](https://en.wikipedia.org/wiki/Q_factor) — Q for series and parallel circuits, and bandwidth as f ÷ Q

**Related Articles**

- [Reactance and Impedance: How Coils and Capacitors Treat Each Frequency](/radio/reactance_and_impedance/) — the two reactances that resonance balances
- [Decibels: Ratios You Can Add](/radio/decibels/) — the half-power (−3 dB) points that define bandwidth
- [What Is a Radio Wave?](/radio/what_is_a_radio_wave/) — wavelength, the starting point for an antenna's resonant length

**In Electronics**

- [Capacitors](/electronics/capacitors/) and [Inductors](/electronics/inductors/) — the two halves of every tuned circuit
