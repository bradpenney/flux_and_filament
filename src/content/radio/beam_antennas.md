---
date: "2026-10-11 21:00"
title: "Beam Antennas: Yagis, Quads, and Antenna Gain"
description: "How parasitic elements turn a dipole into a Yagi: what sets gain and front-to-back ratio, reflector and director lengths, and quad and delta loop antennas."
heading: "Beam Antennas: Yagis, Quads, and Antenna Gain"
level: Beginner
deck:
  file: /downloads/radio/beam_antennas.apkg
  cards: 6
  blurb: "Yagis and their parasitic elements, gain, front-to-back ratio and bandwidth, and quads and delta loops."
  detail: "5 concept cards and 1 practice problem. They join your *Flux & Filament* deck under *Radio*, in *Antennas & Feedlines*, beside the cards from any other article you've added."
section: radio
---

<!-- Converted from exploring_radio/docs/beam_antennas.md by tools/convert.py. -->

:::about
The fourth article in the **[Antennas & Feedlines](/radio/antennas_and_feedlines/)** topic, after [Dipoles and Verticals](/radio/dipoles_and_verticals/). Covers Basic exam section B-006 (Feedlines and Antenna Systems), topics B-006-009, B-006-011, and B-006-013. Before this: [Dipoles and Verticals](/radio/dipoles_and_verticals/) and [Decibels](/radio/decibels/).
:::

The rooftop TV antenna of a generation ago, a row of rods along a boom, is a Yagi, and amateurs use the same design on most bands from 20 m up. Nothing in it is magic: one element is fed like a dipole and the rest are plain metal rods, not connected to anything. Their lengths and spacing are what turn a dipole's two equal lobes into one strong beam. A **beam** is any antenna that concentrates its signal in one direction; the Yagi is the most familiar kind, and the quad, covered below, is another.

Two ideas explain beam antennas:

1. **Parasitic elements redirect a dipole's energy.** A rod placed beside a driven dipole picks up its field and re-radiates it. A slightly longer rod reflects; a slightly shorter one directs.
2. **Gain is borrowed, not created.** A beam radiates more in one direction because it radiates less in others. Gain, front-to-back ratio (how much more it radiates forward than backward), and bandwidth all describe how that trade is made.

:::danger[Towers and Rotators Are Climbing Work]
Beams usually go on masts and towers, often with a rotator. Never climb alone, use fall protection on every climb, and keep the whole installation, as it would fall in any direction, clear of power lines. The [power-line rule](/radio/dipoles_and_verticals/) applies to every antenna.
:::

## Idea One: Parasitic Elements

A **parasitic element** isn't connected to the feedline. It's energized by induction or radiation from the **driven element** beside it: the passing field induces a current in it, and that current radiates in turn. Its re-radiated wave combines with the driven element's, reinforcing in one direction and cancelling in another. Adding one or more parasitic elements is how a half-wave dipole's directivity is increased.

<figure>
  <img src="/images/radio/beam_antennas/parasitic.svg" alt="Two panels. Adding a slightly shorter parasitic element, a director, beside a dipole makes radiation stronger in the direction from the dipole toward the new element. Adding a slightly longer element, a reflector, makes it stronger in the direction from the new element toward the dipole." width="760" loading="lazy">
  <figcaption>Shorter elements lead the beam forward; longer ones push it away.</figcaption>
</figure>

- **A slightly shorter element is a director.** Radiation strengthens in the direction from the dipole toward it.
- **A slightly longer element is a reflector.** Radiation strengthens in the direction from it toward the dipole.

Put a reflector behind a driven element and a director in front, all on one boom, and you have the classic three-element **Yagi**.

<figure>
  <img src="/images/radio/beam_antennas/yagi.svg" alt="A three-element Yagi for 21.1 megahertz, seen from above, on a boom. The reflector, about 150 divided by f, is the longest at 7.11 metres; the driven element, about 143 divided by f, is fed and is 6.78 metres; the director, about 136 divided by f, is the shortest at 6.45 metres. The elements are spaced about 0.2 wavelength, 2.84 metres, apart. Radiation is strongest in the direction from the reflector through the director." width="760" loading="lazy">
  <figcaption>Reflector longest, director shortest, the driven element in between.</figcaption>
</figure>

The usual starting lengths, in metres with *f* in MHz, are the dipole's 143 ÷ f, about 5% more for the reflector and 5% less for the director:

| Element | Formula | At 14.0 MHz | At 21.1 MHz | At 28.1 MHz |
|---|---|---|---|---|
| Reflector | ≈ 150 ÷ f | 10.71 m | 7.11 m | 5.34 m |
| Driven element | ≈ 143 ÷ f | 10.21 m | 6.78 m | 5.09 m |
| Director | ≈ 136 ÷ f | 9.71 m | 6.45 m | 4.84 m |

For a three-element Yagi, spacing the elements about **0.2 wavelength** apart gives the best compromise between gain and front-to-back ratio: 2.84 m at 21.1 MHz.

Yagis are common on the HF bands from 20 m to 10 m because there each element is about 10 m long or less, small enough to build a high-gain antenna that can be rotated to point anywhere. A single Yagi can cover 20, 15, and 10 m by adding **traps** to its elements, the same [parallel tuned circuits](/radio/resonance/#where-tuned-circuits-work) used in trap dipoles.

## Idea Two: What Gain Means

**Antenna gain** is the ratio of an antenna's radiated signal strength, in its best direction, to that of a reference antenna. The reference is part of the unit, as [Decibels](/radio/decibels/#antenna-gain-dbi-and-dbd) explains: dBi against an isotropic radiator, dBd against a half-wave dipole, which itself has about 2.1 dB of gain over isotropic.

<figure>
  <img src="/images/radio/beam_antennas/patterns.svg" alt="Two radiation patterns seen from above, illustrative shapes rather than modelled data. A dipole has two equal lobes, as much signal behind as in front. A three-element Yagi has one main forward lobe and a small back lobe; the front-to-back ratio is the forward power divided by the backward power." width="760" loading="lazy">
  <figcaption>Gain in front is paid for with less signal everywhere else.</figcaption>
</figure>

- **Front-to-back ratio** is the ratio of the power radiated forward to the power radiated in the opposite direction. A dipole's is 1:1; a good Yagi's is large, which also helps it reject signals and noise from behind.
- **More gain:** a longer boom with more directors increases gain, and so does wider spacing between elements, up to a point.
- **Stacking:** two identical beams correctly phased together double the forward power, about 3 dB. Two 10 dBi Yagis stacked give about 13 dBi.
- **Bandwidth** is the range of frequencies over which an antenna performs well. Thicker elements broaden a Yagi's bandwidth.

## Quads and Delta Loops

A **quad** antenna uses two or more parallel four-sided wire loops instead of straight rods, each loop about **one wavelength** around. A **delta loop** does the same with triangular loops, and a horizontal loop is a single full-wave loop laid flat. All are about 2% longer than a free-space wavelength:

$$
\text{full-wave loop (m)} \approx \frac{306}{f\ (\text{MHz})}
$$

| Loop | Frequency | Calculation | Length around |
|---|---|---|---|
| Quad driven element | 21.4 MHz | 306 ÷ 21.4 | 14.30 m |
| Quad driven element | 14.3 MHz | 306 ÷ 14.3 | 21.40 m |
| Delta loop | 28.7 MHz | 306 ÷ 28.7 | 10.66 m |
| Horizontal loop | 7.15 MHz | 306 ÷ 7.15 | 42.80 m |

<figure>
  <img src="/images/radio/beam_antennas/loops.svg" alt="Three loop antennas, each about one wavelength around, 306 divided by f metres. A quad loop fed at the centre of its bottom side is horizontally polarized. The same loop fed on a vertical side is vertically polarized. A delta loop, a triangle with its bottom side parallel to the ground, fed in the centre of the bottom side, is horizontally polarized." width="760" loading="lazy">
  <figcaption>Where the loop is fed decides its polarization.</figcaption>
</figure>

The **feed point sets the polarization**. A quad fed in the middle of a side parallel to the ground is horizontally polarized; move the feed to a vertical side and it becomes vertically polarized. A delta loop with its bottom side parallel to the ground, fed in the centre of that side, is horizontally polarized. Compared with a Yagi of the same number of elements and boom length, a quad's major disadvantage, in the question bank's words, is that its wire loops and spreaders are more susceptible to weather damage, especially ice and wind.

## Common Misconceptions

- **"Parasitic elements are wired to the feedline."** They're energized only by the driven element's field.
- **"The longer element points the beam toward itself."** A longer element reflects: the beam goes away from it.
- **"A beam amplifies the signal."** It concentrates it; there's less everywhere else.
- **"A quad loop is half a wavelength, like a dipole."** Each loop is about a full wavelength around.

## Practice

::::question[1. Which Way?]{collapsed}
You add a slightly shorter parasitic element beside a dipole. Which way does radiation increase?

:::tip[Solution]{collapsed}
**From the dipole toward the new element**: it's a director.
:::
::::

::::question[2. Driven Element]{collapsed}
About how long is a Yagi's driven element for 14.0 MHz?

:::tip[Solution]{collapsed}
143 ÷ 14.0 ≈ **10.21 m**.
:::
::::

::::question[3. The Reflector]{collapsed}
About how long is a Yagi's reflector for 28.1 MHz?

:::tip[Solution]{collapsed}
150 ÷ 28.1 ≈ **5.34 m**.
:::
::::

::::question[4. Front to Back]{collapsed}
What does a Yagi's front-to-back ratio describe?

:::tip[Solution]{collapsed}
The ratio of the **power radiated forward to the power radiated in the opposite direction**.
:::
::::

::::question[5. The Quad]{collapsed}
About how long is the driven loop of a quad for 21.4 MHz?

:::tip[Solution]{collapsed}
306 ÷ 21.4 ≈ **14.30 m**, about one wavelength around.
:::
::::

::::question[6. Changing Polarization]{collapsed}
You move a quad's feed point from a horizontal side to a vertical side. What changes?

:::tip[Solution]{collapsed}
Its polarization changes **from horizontal to vertical**.
:::
::::

## Quick Recap

:::recap
- **Parasitic elements**
  Rods that aren't connected to anything pick up the driven element's field and re-radiate it. A shorter rod, the director, pulls the beam toward itself; a longer one, the reflector, pushes it away.
- **Yagi lengths**
  The reflector is about 150 ÷ f metres, the driven element about 143 ÷ f, and the director about 136 ÷ f. A three-element beam spaces them about 0.2 wavelength apart.
- **Gain**
  Gain compares an antenna's strongest signal with a reference. More directors, a longer boom and wider spacing all add gain, and stacking two identical beams adds about 3 dB.
- **Front-to-back and bandwidth**
  Front-to-back ratio is the forward power divided by the backward power. Bandwidth is the range of frequencies the antenna works well over, and thicker elements widen it.
- **Loops**
  In quads and delta loops each loop is about one wavelength around, 306 ÷ f metres, and where the loop is fed sets its polarization. Quads are more easily damaged by ice and wind than Yagis.
:::

::flashcards

## What's Next

That completes Antennas & Feedlines: [the landing page](/radio/antennas_and_feedlines/) lists all four articles. How a signal travels once it leaves the antenna, by ground wave, line of sight, or off the ionosphere, is the subject of the exam's B-007 section.

## Further Reading

**Sources**

- [Amateur basic questions, ISED](https://ised-isde.canada.ca/site/amateur-radio-operator-certificate-services/en/downloads) — the full Basic Qualification question bank, the source of this article's exam answers
- [Yagi–Uda antenna, Wikipedia](https://en.wikipedia.org/wiki/Yagi%E2%80%93Uda_antenna) — parasitic elements, reflector and director lengths, spacing, and traps
- [Quad antenna, Wikipedia](https://en.wikipedia.org/wiki/Quad_antenna) — loop elements, and changing polarization by moving the feed point

**Related Articles**

- [Dipoles and Verticals: Length, Pattern, and Polarization](/radio/dipoles_and_verticals/) — the driven element a Yagi starts from
- [Decibels: Ratios You Can Add](/radio/decibels/) — dBi, dBd, and why stacking adds 3 dB
- [Resonance and Tuned Circuits](/radio/resonance/) — the traps in a multiband Yagi
- [Antennas and Neighbours](/radio/antennas_and_neighbours/) — consultation rules for towers over 15 m
