---
date: "2026-10-11 15:00"
title: "Feedlines: Coax, Ladder Line, and Baluns Explained"
description: "How the cable to an antenna works: characteristic impedance, coax and open-wire line, velocity factor, loss in dB, connectors, and why a dipole needs a balun."
heading: "Feedlines: Coax, Ladder Line, and Baluns Explained"
level: Beginner
deck:
  file: /downloads/radio/feedlines.apkg
  cards: 8
  blurb: "Coax and open-wire line, characteristic impedance from geometry, velocity factor, loss in dB per length, connectors, and baluns."
  detail: "6 concept cards and 2 practice problems. They join your *Flux & Filament* deck under *Radio*, in *Antennas & Feedlines*, beside the cards from any other article you've added."
section: radio
---

<!-- Converted from exploring_radio/docs/feedlines.md by tools/convert.py. -->

:::about
The first article in the **[Antennas & Feedlines](/radio/antennas_and_feedlines/)** topic. Covers Basic exam section B-006 (Feedlines and Antenna Systems), topics B-006-001 to B-006-004. Before this: [Reactance and Impedance](/radio/reactance_and_impedance/), [Decibels](/radio/decibels/), and [What Is a Radio Wave?](/radio/what_is_a_radio_wave/).
:::

Between every transmitter and its antenna is a cable, and the cable isn't just a wire. Thirty metres of the wrong coax at 400 MHz, just below the 70 cm band, turns 100 W from the radio into about 15 W at the antenna. The right coax at 10 MHz loses only about an eighth. A feedline is a component with its own impedance, speed, and loss, and choosing it is part of designing the station.

Two ideas cover it:

1. **A transmission line has a characteristic impedance set by its geometry.** The sizes and spacing of its conductors, and the insulation between them, fix a number in ohms that doesn't change with length. Transmitting coax for amateur radio is 50 Ω; 75 Ω coax, made for television, also turns up in amateur stations.
2. **Every line loses some power, and the loss grows with length and frequency.** It's measured in decibels per unit length, so it adds up exactly like the gains and losses in [Decibels](/radio/decibels/).

Transmitting requires an Amateur Radio Operator Certificate with the right qualification for the band; choosing and installing a feedline doesn't.

## Idea One: Impedance From Geometry

A **transmission line** carries radio-frequency (RF) energy from the transceiver, the combined transmitter and receiver at the heart of most stations, to the antenna. Amateurs use three main kinds.

<figure>
  <img src="/images/radio/feedlines/line_types.svg" alt="Three kinds of transmission line. Coaxial cable, cut back in layers: a jacket, a braid shield, a dielectric, and a centre conductor; it is unbalanced, with the shield grounded. Window line or twin-lead: two wires embedded side by side in insulation with windows cut out; it is balanced. Open-wire or ladder line: two bare wires held apart by insulated spreaders; also balanced." width="760" loading="lazy">
  <figcaption>One conductor inside another, or two side by side.</figcaption>
</figure>

- **Coaxial cable (coax):** a centre wire inside an insulating **dielectric**, covered by a metal shield, usually braid, and an outer jacket. The field is contained between the two conductors.
- **Window line:** two wires side by side, embedded in a ribbon of insulation with windows cut out of it to reduce weight and loss. Twin-lead is the same idea with a solid ribbon.
- **Open-wire (ladder) line:** two bare wires held a constant distance apart by insulated rods called spreaders.

### Characteristic Impedance

A wave travelling down a line sees a fixed ratio of voltage to current, set by the line's construction. That ratio is the line's **characteristic impedance**, and it's determined by the physical dimensions and relative positions of the conductors, together with the insulation between them. Length plays no part: cut 10 m off a 20 m piece of 52 Ω coax and both pieces are still 52 Ω.

<figure>
  <img src="/images/radio/feedlines/geometry.svg" alt="Two cross-sections. Coax: characteristic impedance is set by the ratio of the dielectric's diameter, 2.95 millimetres, to the centre conductor's, 0.81 millimetres, and by the dielectric; for RG-58 this comes to about 51.5 ohms, which is Belden's specification. Open wire: two 2 millimetre wires spaced 150 millimetres centre to centre give about 600 ohms; wider spacing or thinner wire gives higher impedance." width="760" loading="lazy">
  <figcaption>Coax depends on a ratio of diameters; open wire on spacing and wire size.</figcaption>
</figure>

For coax, what matters is the **ratio** of the shield's inside diameter *D* to the centre conductor's diameter *d*, and the dielectric's relative permittivity εr:

$$
Z_0 \approx \frac{138}{\sqrt{\varepsilon_r}} \log_{10}\frac{D}{d}
$$

RG-58 has a 0.81 mm conductor inside 2.95 mm of polyethylene (εr ≈ 2.25), which gives 92 × log(3.64) ≈ 51.5 Ω, matching the 51.5 ± 1.5 Ω on [Belden's datasheet](https://catalog.belden.com/techdata/en/8240_techdata.pdf). Because only the ratio counts, a thin cable and a thick one can have the same impedance: RG-213 is more than twice as thick as RG-58 and is also a 50 Ω cable.

For open-wire line, the impedance depends on the diameter of the wires and the distance between their centres, with *S* the spacing:

$$
Z_0 \approx 276 \log_{10}\frac{2S}{d}
$$

Two 2 mm wires 150 mm apart come to about 600 Ω. Wider spacing or thinner wire raises the impedance.

### What the Transmitter Sees

The characteristic impedance matters most at the far end. If a 50 Ω line is terminated by a purely resistive 50 Ω load, the transmitter sees 50 Ω at the input, whatever the length. If the load is very different from the line's impedance, the input impedance becomes a value that depends on the line's length, and the energy doesn't all reach the antenna cleanly. That mismatch is measured as standing wave ratio, a subject of its own.

### Velocity Factor

Signals travel more slowly in a cable than in free space, by a fraction called the **velocity factor**. The major influence is the dielectric material: the velocity factor is about 1 ÷ √εr, so polyethylene's εr of 2.25 gives 1 ÷ 1.5 ≈ 0.66. Both Belden cables above list a nominal velocity of propagation of 66%. Foam dielectrics contain air, so they're faster, and they have lower loss. The velocity factor matters whenever a length of cable has to be a particular fraction of a wavelength: a wave in RG-58 travels only two-thirds as far per cycle as in free space.

## Idea Two: Loss Grows With Length and Frequency

Some power is always lost in a feedline, as heat in the conductors and the dielectric. Line loss is expressed in **decibels per unit length**, usually dB per 100 feet or per 100 metres, so it scales directly with length: double the length and you double the loss in dB. And it **increases with frequency**.

<figure>
  <img src="/images/radio/feedlines/loss.svg" alt="Bars showing what is left of 100 watts after 30 metres, 100 feet, of coax, from Belden's datasheets. At 10 megahertz: RG-58 loses 1.1 dB, leaving 77.6 watts; RG-213 loses 0.55 dB, leaving 88.1 watts. At 100 megahertz: RG-58 3.8 dB, 41.7 watts; RG-213 1.9 dB, 64.6 watts. At 400 megahertz: RG-58 8.4 dB, 14.5 watts; RG-213 4.1 dB, 38.9 watts." width="760" loading="lazy">
  <figcaption>The thinner cable is tolerable on HF and a poor choice at UHF.</figcaption>
</figure>

From Belden's datasheets, 100 W fed into 30 m (100 ft) of each cable:

| Frequency | RG-58 (8240) | RG-213 (8267) |
|---|---|---|
| 10 MHz | 1.1 dB: 77.6 W left | 0.55 dB: 88.1 W left |
| 100 MHz | 3.8 dB: 41.7 W left | 1.9 dB: 64.6 W left |
| 400 MHz | 8.4 dB: 14.5 W left | 4.1 dB: 38.9 W left |

Three rules follow:

- **Use only the length you need.** If the antenna is 15 m away, a 60 m coil of RG-58 loses four times the dB of a 15 m run. Cut off the excess.
- **Go thicker as frequency rises.** RG-58 is acceptable for a short run on HF; at 400 MHz, just below the 70 cm band (430–450 MHz), it loses over 85% of the power in 30 m, and changing from RG-213 to RG-58 means less power radiated from the antenna.
- **Open-wire line has the lowest loss on HF.** It also tolerates a high standing wave ratio (SWR, a measure of how far the antenna is from matching the line, covered in [SWR and Matching](/radio/swr_and_matching/)) without excessive loss, which is why it's used with multiband antennas fed through a tuner.

## Coax in Practice

Coax dominates amateur stations because it's usable almost anywhere. Its field is confined inside the shield, so it can run along a metal fence, through walls, or near gutters without being affected, which open-wire and window line can't. Direct-burial cable can go underground for some distance, and coax copes with icing far better than ladder line, whose impedance changes when ice coats it. Of the shield types, a solid shield, as in hardline, shields best.

:::grid
- **PL-259 (UHF series)**
  The common connector on HF transceivers, and on RG-213 and similar cables. It mates with the SO-239 socket on the radio.
- **Type N**
  Designed to be moisture resistant, with a constant impedance through the connector; a common choice outdoors and at UHF.
- **BNC**
  A quick bayonet lock, common on low-power transceivers and test instruments.
- **SMA**
  Small and threaded; joins most modern handhelds to their antennas.
:::

Clean and tighten connectors regularly to keep their contact resistance low. Outdoors, water getting into a connector is a common way for a good feedline to go bad.

## Balanced and Unbalanced: The Balun

A line is **unbalanced** when one of its conductors is connected to ground. Coax is unbalanced: its shield is grounded at the radio. A line made of two parallel wires carrying equal and opposite currents, like window line and open-wire line, is **balanced**, and so is a dipole antenna, with its two equal halves.

<figure>
  <img src="/images/radio/feedlines/balun.svg" alt="Two panels. Coax straight to a dipole: the dipole is balanced and the coax unbalanced, so current flows on the outside of the shield, the feedline radiates, and RF can come back into the shack. With a balun at the feed point, between the coax and the antenna: the current stays inside the coax and only the antenna radiates." width="760" loading="lazy">
  <figcaption>A balun keeps the antenna's current from leaking onto the outside of the shield.</figcaption>
</figure>

Connect coax straight to a dipole and the two don't agree. Some current flows back down the *outside* of the shield, a **common-mode current**, so the feedline itself becomes part of the antenna: it radiates, distorts the antenna's pattern, and can bring RF back into the station. A **balun** (from *balanced to unbalanced*) connects a balanced system to an unbalanced one. To feed a dipole with 50 Ω coax, install it **between the coax and the antenna**, at the feed point. A balun also joins coax to window line, or an antenna tuner without a balanced output to a balanced line.

A simple and effective form is the **choke balun**: coax wound through a ferrite toroid, whose high reactance at radio frequencies blocks the common-mode current, exactly as [Reactance and Impedance](/radio/reactance_and_impedance/#putting-reactance-to-work-chokes-and-bypass-capacitors) describes. Solid-dielectric coax is preferred for winding one, because in foam the centre conductor can migrate through the softer insulation at a tight bend and short to the shield.

## Common Misconceptions

- **"Shorter coax has a different impedance."** Characteristic impedance doesn't depend on length.
- **"Thicker coax has a higher impedance."** Only the ratio of diameters matters.
- **"Coax loss is the same on every band."** It rises with frequency; RG-58 that's fine on HF is poor at 440 MHz.
- **"A spare coil of coax does no harm."** Every extra metre adds loss.
- **"Coax can connect straight to a dipole."** It works, but without a balun the shield carries current and radiates.

## Practice

::::question[1. Cut in Half]{collapsed}
A 20 m piece of RG-58 (51.5 Ω) has 10 m cut off. What's the impedance of what's left?

:::tip[Solution]{collapsed}
**51.5 Ω.** Characteristic impedance doesn't depend on length.
:::
::::

::::question[2. Same Impedance, Different Sizes]{collapsed}
Why can coax of different diameters have the same characteristic impedance?

:::tip[Solution]{collapsed}
Their impedance depends on the **ratio** of the conductor diameters (and the dielectric), not the size.
:::
::::

::::question[3. Doubling the Run]{collapsed}
You lengthen a coax run from 20 m to 40 m. How does the loss in dB change?

:::tip[Solution]{collapsed}
It **doubles**: an increase of 100%.
:::
::::

::::question[4. Too Much Coax]{collapsed}
Your antenna is 15 m from the radio, joined by 60 m of RG-58. How do you reduce the loss?

:::tip[Solution]{collapsed}
**Shorten the excess cable.**
:::
::::

::::question[5. Feeding a Dipole]{collapsed}
Where does the balun go when you feed a dipole with 50 Ω coax?

:::tip[Solution]{collapsed}
**Between the coax and the antenna**, at the feed point.
:::
::::

::::question[6. Along the Fence]{collapsed}
A feedline must run several metres along a metal fence. Which type won't be affected?

:::tip[Solution]{collapsed}
**Coax.** Its field is contained inside the shield.
:::
::::

## Quick Recap

:::recap
- **Line types**
  Amateurs use three kinds of line: coax, with a centre wire, dielectric and shield; window line; and open-wire line.
- **Characteristic impedance**
  A line's impedance is set by its geometry, not its length: for coax, the ratio of the two diameters and the dielectric between them; for open wire, the spacing and the wire's thickness.
- **Velocity factor**
  Signals travel more slowly in a cable, mainly because of the dielectric: about 0.66 of free-space speed in solid polyethylene. Foam dielectrics are faster and lose less.
- **Loss**
  Loss is stated in dB per unit length, so twice the cable loses twice the dB, and it rises with frequency. On HF, open-wire line loses least.
- **Connectors**
  The PL-259 is the usual connector on HF radios, the Type N resists moisture, the BNC suits low power and test gear, and the SMA turns up on handhelds.
:::

::flashcards

## What's Next

A feedline delivers its power cleanly only when the antenna matches its impedance. [SWR and Matching](/radio/swr_and_matching/) covers what happens when it doesn't, and how tuners and transformers fix it.

## Further Reading

**Datasheets**

- [Belden 8240 (RG-58) technical data (PDF)](https://catalog.belden.com/techdata/en/8240_techdata.pdf) — dimensions, impedance, velocity of propagation, and attenuation
- [Belden 8267 (RG-213) technical data (PDF)](https://catalog.belden.com/techdata/en/8267_techdata.pdf) — the same for a larger 50 Ω cable

**Related Articles**

- [Reactance and Impedance](/radio/reactance_and_impedance/) — impedance, and the ferrite chokes a choke balun uses
- [Decibels: Ratios You Can Add](/radio/decibels/) — turning dB of loss into watts
- [What Is a Radio Wave?](/radio/what_is_a_radio_wave/) — the speed a velocity factor is a fraction of
- [Curing Interference](/radio/curing_interference/) — a quarter-wave stub cut with the velocity factor, and ferrite chokes on station cables
