---
date: "2026-10-11 19:00"
title: "Dipoles and Verticals: Length, Pattern, and Polarization"
description: "Half-wave dipoles (143 ÷ MHz) and quarter-wave verticals (71.3 ÷ MHz): their patterns, feed impedances, polarization, radials, loading coils and traps."
heading: "Dipoles and Verticals: Length, Pattern, and Polarization"
level: Beginner
deck:
  file: /downloads/radio/dipoles_and_verticals.apkg
  cards: 9
  blurb: "Antenna length and frequency, the dipole's pattern and takeoff angle, polarization, verticals and radials, loading coils, and multi-band antennas."
  detail: "7 concept cards and 2 practice problems. They join your *Flux & Filament* deck under *Radio*, in *Antennas & Feedlines*, beside the cards from any other article you've added."
section: radio
---

<!-- Converted from exploring_radio/docs/dipoles_and_verticals.md by tools/convert.py. -->

:::about
The third article in the **[Antennas & Feedlines](/radio/antennas_and_feedlines/)** topic, after [SWR and Matching](/radio/swr_and_matching/). Covers Basic exam section B-006 (Feedlines and Antenna Systems), topics B-006-007, B-006-008, B-006-010, and B-006-012. Before this: [What Is a Radio Wave?](/radio/what_is_a_radio_wave/), [Resonance and Tuned Circuits](/radio/resonance/), and [SWR and Matching](/radio/swr_and_matching/).
:::

A length of wire cut to the right size, hung between two trees and fed in the middle, is one of the best antennas an amateur can own. Stand a rod upright over a few more wires and you have the other. A great many antennas on the air are one of these two, or a refinement of them, and both start from one number: the wavelength.

Two ideas cover them:

1. **An antenna is a resonant circuit you can see.** Its length sets its resonant frequency: a half-wave dipole is about 143 ÷ f metres long, a quarter-wave vertical about 71.3 ÷ f. Longer means lower, and a coil adds electrical length.
2. **Shape sets the pattern and the polarization.** A dipole radiates a donut around the wire, strongest broadside; a vertical radiates equally all the way around. The direction of the wire is the direction of the wave's electric field.

Putting up and transmitting through an antenna needs an Amateur Radio Operator Certificate for the band you transmit on; building one and listening with it doesn't.

:::danger[Keep Every Antenna Clear of Power Lines]
Contact with an overhead power line is the most dangerous mistake you can make putting up an antenna, and it kills. Site every antenna, mast, and support so that if it falls, in any direction, it **cannot reach a power line**: the distance to the nearest line must be greater than the antenna's full height, plus a margin. Never throw a support line, raise a mast, or string a wire anywhere a line could be touched, and treat every overhead line as live.
:::

## Idea One: Length Sets the Frequency

A wire antenna has inductance and capacitance spread along its length, so like any [tuned circuit](/radio/resonance/) it resonates at one frequency. The simplest resonant antenna is a **half-wave dipole**: a wire half a wavelength long, cut in the middle and fed there.

In free space, half a wavelength is 150 ÷ f metres, from the [300 ÷ f rule](/radio/what_is_a_radio_wave/). A real wire resonates a little shorter, because of its thickness and the insulators at its ends, so the working formula shortens it about 5%:

$$
\text{half-wave dipole (m)} \approx \frac{143}{f\ (\text{MHz})} \qquad\qquad \text{quarter-wave (m)} \approx \frac{71.3}{f\ (\text{MHz})}
$$

<figure>
  <img src="/images/radio/dipoles_and_verticals/lengths.svg" alt="Bars on a logarithmic scale of half-wave dipole length, 143 divided by frequency in megahertz: 3.75 megahertz in the 80 metre band, 38.1 metres; 7.15 megahertz in the 40 metre band, 20.0 metres; 14.2 megahertz in the 20 metre band, 10.1 metres; 28.15 megahertz in the 10 metre band, 5.08 metres; 146 megahertz in the 2 metre band, 0.98 metres." width="760" loading="lazy">
  <figcaption>From a backyard-spanning wire on 80 m to a metre-long rod on 2 m.</figcaption>
</figure>

| Antenna | Frequency | Calculation | Length |
|---|---|---|---|
| Half-wave dipole | 3.75 MHz | 143 ÷ 3.75 | 38.13 m |
| Half-wave dipole | 28.150 MHz | 143 ÷ 28.15 | 5.08 m |
| Quarter-wave vertical | 21.125 MHz | 71.3 ÷ 21.125 | 3.38 m |

These lengths are starting points. Cut a little long, measure with an [antenna analyzer](/radio/swr_and_matching/#reading-the-meter), and trim. The rules for trimming are the rules of any resonant circuit:

- **Longer resonates lower.** A dipole resonant on 3,900 kHz must be made longer to move it to 3,600 kHz.
- **Shorter resonates higher.** Shortening the radiating element raises the resonant frequency.
- **A series inductor lowers it too.** Adding inductance in series makes the antenna behave as if it were longer.
- **Insulators set where it ends.** The insulators at the ends of a suspended wire limit its electrical length to the wire you measured, instead of continuing into the supports.

:::tip[On the exam: the 223 MHz half-wave]
For a half-wave antenna on 223 MHz, the question bank's answer is 67 cm, which is the free-space half wavelength, 150 ÷ 223. The 143 rule gives 64 cm. The other choices are far off (32, 105, 135 cm), so 67 cm is the one that fits. The bank is asking for the free-space figure; a real antenna for 223 MHz, cut by the 143 rule, comes out a few centimetres shorter.
:::

::antennacalc

## Idea Two: Shape Sets the Pattern and Polarization

No real antenna radiates equally in every direction. The reference for comparing them is the **isotropic radiator**, a hypothetical point source that does, with a radiation pattern that's a perfect sphere. It's the "i" in the [dBi](/radio/decibels/#antenna-gain-dbi-and-dbd) gain figures on antenna specifications.

<figure>
  <img src="/images/radio/dipoles_and_verticals/patterns.svg" alt="Three panels. An isotropic radiator, a hypothetical point source, radiates equally in every direction: a sphere. A half-wave dipole radiates in a torus, a donut, around the wire, with nothing off its ends. Seen from above, a horizontal dipole with its ends pointing north and south radiates mostly east and west, broadside to the wire." width="760" loading="lazy">
  <figcaption>A dipole is strongest broadside and silent off its ends.</figcaption>
</figure>

### The Half-Wave Dipole

- **Pattern:** in free space, a **torus**, a donut shape around the wire. It radiates most broadside to the wire and almost nothing off its ends. A horizontal dipole with its ends pointing north and south radiates mostly **east and west**, ignoring the effect of the ground.
- **Feed impedance**, the impedance the feedline sees where it connects: about **73 Ω** in free space, close enough to 50 Ω coax for a usable match, and closer still once the ground and the height of the wire come into play.
- **Gain:** about 2.15 dB over isotropic, written **2.15 dBi**, which is why a dipole is the reference for dBd.

### Height Above Ground: The Takeoff Angle

The torus is the free-space picture. A real horizontal dipole hangs over the Earth, and the ground reflects the half of its radiation that heads downward. At each upward angle, the direct wave and the reflected wave add or cancel, depending on how far the reflected one has travelled extra. That reshapes the torus into lobes at particular **elevation angles**, and the angle of the lowest lobe is the antenna's **takeoff angle**.

For a horizontal wire the result depends only on its height measured in wavelengths. Over perfectly conducting ground, the lowest lobe peaks where

$$
\sin \theta = \frac{\lambda}{4h}
$$

so the same wire is a different antenna on every band. Hang a dipole 10.6 m up, a common backyard height:

<figure>
  <img src="/images/radio/dipoles_and_verticals/takeoff.svg" alt="One wire, 10.6 metres up: the band decides how high it is. On 40 metres, 7.1 megahertz, it is a quarter wavelength high and radiates mostly straight up, at 90 degrees: near vertical incidence sky wave. On 20 metres, 14.2 megahertz, it is half a wavelength high and its pattern peaks at 30 degrees. On 10 metres, 28.4 megahertz, it is one wavelength high: the main lobe peaks at 14.5 degrees and a second lobe at 48.6 degrees. Elevation patterns broadside to the wire, computed over perfectly conducting ground. Lower angles reach farther per hop." width="900" loading="lazy">
  <figcaption>Height counts in wavelengths, not metres. Real ground shifts the angles a little and fills the nulls.</figcaption>
</figure>

- **On 40 m** (λ = 300 ÷ 7.1 = 42.25 m), 10.6 m is a quarter wavelength. The energy goes mostly straight up, which is [near vertical incidence sky wave (NVIS)](/radio/ionosphere_and_skip/#near-vertical-incidence-sky-wave-nvis): excellent for regional contacts out to a few hundred kilometres, poor for long distance.
- **On 20 m** (21.13 m), it's half a wavelength, and the pattern peaks at 30°.
- **On 10 m** (10.56 m), it's a full wavelength. The main lobe drops to 14.5°, with a second lobe at about 48.6°.

Lower angles matter because of [hop geometry](/radio/ionosphere_and_skip/#how-far-one-hop-goes): the lower the angle a wave leaves at, the farther it lands, so a low takeoff angle means fewer hops, and less loss, to reach another continent. That's why long-distance operators raise their HF antennas as high as they can. On the low bands a wavelength is 80 to 160 m, and few hams can get a horizontal wire even half a wavelength up, which is one reason verticals, with their low-angle radiation and nothing straight up, are popular for distance work on 80 m and 160 m.

Height also moves the feed impedance. The 73 Ω figure is for free space; the ground reflection swings it above and below 73 Ω as the height changes, and very close to the ground it falls well below.

### Polarization

An antenna's **polarization** is the orientation of its electric field relative to the Earth's surface, and the electric field lies along the radiating element.

<figure>
  <img src="/images/radio/dipoles_and_verticals/polarization.svg" alt="Two panels. Horizontal polarization: an antenna with its elements parallel to the ground sends out a wave whose electric field lies parallel to the Earth's surface. Vertical polarization: an antenna perpendicular to the ground sends out a wave whose electric field is perpendicular to the Earth's surface." width="760" loading="lazy">
  <figcaption>The wave's electric field lies the same way as the antenna.</figcaption>
</figure>

- **Horizontal polarization:** the electric lines of force are parallel to the Earth's surface. A dipole, or a Yagi with its elements, parallel to the ground is horizontally polarized.
- **Vertical polarization:** the electric lines of force are perpendicular to the Earth's surface. A half-wave antenna mounted vertically, a dipole stood on end, and a whip are all vertically polarized.

On VHF and UHF, where signals travel in straight lines or along the ground, the polarization arrives as it left: a vertically polarized wave arriving by ground wave usually arrives still vertical, though reflections off hills and buildings can twist it. So the receiving antenna should match. A vertical antenna receives a vertically polarized wave at higher strength than a horizontal one, and a mobile station's vertical whip is best received on a vertical antenna, such as a ground plane.

## The Vertical

Half a dipole, stood on end over a reflecting surface, makes a **quarter-wave vertical**. The other half is supplied by the surface beneath it: a car roof, the earth, or a set of wires called **radials**.

<figure>
  <img src="/images/radio/dipoles_and_verticals/verticals.svg" alt="Three panels. An elevated quarter-wave ground plane with horizontal radials has a feed impedance of about 36 ohms, half a dipole's 73 ohms. Drooping the radials downward brings it close to 50 ohms, a good match to 50 ohm coax. A short whip on a vehicle roof is too short for its band, so it shows capacitive reactance; a loading coil in series adds inductance that cancels it and lowers the resonant frequency." width="760" loading="lazy">
  <figcaption>Radials complete the antenna; a coil makes a short one resonant.</figcaption>
</figure>

- **Pattern:** a vertical radiates equally well in all horizontal directions. A quarter-wave whip on a car roof sends its energy out all the way around.
- **Radials and impedance:** a quarter-wave vertical with horizontal radials has a feed impedance of about 36 Ω, half a dipole's. Bending the radials **downward** brings the feed point impedance closer to 50 Ω, so downward-sloping quarter-wave radials match an elevated ground plane to 50 Ω coax, which is the line that matches its base best.
- **Ground losses:** a vertical mounted at ground level returns its current through the soil, which wastes power. A wire ground system, radials laid on or just under the ground at the base, reduces those losses.
- **Five-eighths wave:** a 5/8-wavelength vertical has more gain than a quarter-wave, concentrating its energy toward the horizon, which is why it's popular for VHF and UHF mobile antennas.

### Loading Coils

An HF mobile antenna can't be a quarter wave long on 80 m, which would be nearly 20 m. A whip much shorter than a quarter wave behaves like a capacitor at its operating frequency: it has **capacitive reactance**. A **loading coil** in series adds inductive reactance to tune it out, making a 2 m whip resonate on the 80 m band, exactly as [Reactance and Impedance](/radio/reactance_and_impedance/) predicts. The price is a narrow bandwidth and some loss in the coil.

## More Than One Band

Three common designs get several bands from one antenna:

- **Trap dipoles.** A trap is a coil and capacitor in parallel, placed partway along each side; at its resonant frequency it cuts off the wire beyond, as [Resonance and Tuned Circuits](/radio/resonance/#where-tuned-circuits-work) explains. The advantage is multi-band operation; the disadvantage, as the question bank puts it, is that a trap antenna may radiate harmonics more readily, since it's resonant on more than one frequency.
- **End-fed half-wave (EFHW).** A half-wave wire fed at one end, through a [transformer](/radio/swr_and_matching/#transformers), works on the bands where it's a whole number of half waves long: it's capable of multi-band operation from a single feed point.
- **Random wire.** A wire of no particular length, fed through a tuner. It's easy to put up, but much of the station's wiring becomes part of the antenna, and you may experience RF feedback in the station: hot equipment cases, distorted audio, or a tingle from the microphone.

## Common Misconceptions

- **"A dipole radiates equally all round."** It's strongest broadside and nearly silent off its ends.
- **"To lower the frequency, shorten it."** Lengthen it, or add a series coil.
- **"143 ÷ f gives the exact length."** It's a starting point; trim with an analyzer.
- **"Higher is always better."** For long distance, mostly yes; for regional HF contacts, a low horizontal wire that sends its energy straight up (NVIS) is the better antenna.
- **"Polarization doesn't matter."** On VHF and UHF a mismatch costs a lot of signal.
- **"A loading coil makes a short whip as good as a full-size one."** It makes it resonant, not efficient.

## Practice

::::question[1. A 10 m Dipole]{collapsed}
About how long is a half-wave dipole for 28.150 MHz?

:::tip[Solution]{collapsed}
143 ÷ 28.15 ≈ **5.08 m**.
:::
::::

::::question[2. A 15 m Vertical]{collapsed}
About how long is a quarter-wave vertical for 21.125 MHz?

:::tip[Solution]{collapsed}
71.3 ÷ 21.125 ≈ **3.38 m**.
:::
::::

::::question[3. Moving Down the Band]{collapsed}
Your dipole resonates at 3,900 kHz. How do you move it to 3,600 kHz?

:::tip[Solution]{collapsed}
**Make it longer.**
:::
::::

::::question[4. Which Way?]{collapsed}
A horizontal dipole runs north to south. Ignoring ground effects, where does it radiate most?

:::tip[Solution]{collapsed}
**East and west**, broadside to the wire.
:::
::::

::::question[5. Drooping Radials]{collapsed}
Why slope a ground plane's radials downward?

:::tip[Solution]{collapsed}
It brings the **feed point impedance closer to 50 Ω**.
:::
::::

::::question[6. The Mobile Whip]{collapsed}
Why does an HF mobile whip need a loading coil?

:::tip[Solution]{collapsed}
To **tune out its capacitive reactance**, since it's much shorter than a quarter wave.
:::
::::

::::question[7. Same Wire, Two Bands]{collapsed}
A dipole is 10.6 m above the ground. Using the perfect-ground formula, at what angle does its lowest lobe peak on 20 m (λ = 21.13 m), and which band, 40 m or 20 m, suits a contact 3,000 km away better?

:::tip[Solution]{collapsed}
sin θ = 21.13 ÷ (4 × 10.6) = 0.50, so θ ≈ **30°**. **20 m**: on 40 m the same wire is only a quarter wavelength up and sends its energy nearly straight up, which suits contacts within a few hundred kilometres.
:::
::::

## Quick Recap

:::recap
- **Lengths**
  A half-wave dipole is about 143 ÷ f metres long and a quarter-wave vertical about 71.3 ÷ f. Making either longer, or adding a coil in series, lowers its resonant frequency.
- **Dipole**
  A dipole radiates in a donut-shaped pattern, a torus, strongest broadside to the wire, with about 73 Ω feed impedance in free space and 2.15 dBi of gain. Over the ground, its height in wavelengths sets the takeoff angle: a quarter wave up sends energy straight up, and higher means lower angles and longer hops.
- **Polarization**
  Polarization is the orientation of the electric field to the ground, and it lies along the antenna's element. On VHF and UHF, transmitting and receiving antennas should match.
- **Vertical**
  A vertical radiates equally in all horizontal directions, and its radials complete it: horizontal radials give about 36 Ω, drooping ones about 50 Ω. Ground radials cut losses, and a 5/8-wave vertical has more gain than a quarter wave.
- **Multi-band**
  Traps, end-fed half-wave antennas and random wires all let one antenna cover several bands. Each has a cost: traps may radiate harmonics more readily, and a random wire can bring RF into the shack.
:::

::flashcards

## What's Next

A dipole radiates equally to both sides. Add a few more rods beside it and it can be made to favour one direction: [Beam Antennas](/radio/beam_antennas/) covers Yagis, quads, and what antenna gain really means.

## Further Reading

**Sources**

- [Amateur basic questions, ISED](https://ised-isde.canada.ca/site/amateur-radio-operator-certificate-services/en/downloads) — the full Basic Qualification question bank, the source of this article's exam answers
- [Dipole antenna, Wikipedia](https://en.wikipedia.org/wiki/Dipole_antenna) — the 73 Ω feed resistance, 2.15 dBi gain, the pattern, and the shortening factor
- [Monopole antenna, Wikipedia](https://en.wikipedia.org/wiki/Monopole_antenna) — the quarter-wave vertical at half a dipole's impedance, and the 5/8-wave vertical
- [Loading coil, Wikipedia](https://en.wikipedia.org/wiki/Loading_coil) — how a series coil cancels a short whip's capacitive reactance
- [Near vertical incidence skywave, Wikipedia](https://en.wikipedia.org/wiki/Near_vertical_incidence_skywave) — why a low horizontal wire sends its energy straight up

**Related Articles**

- [What Is a Radio Wave?](/radio/what_is_a_radio_wave/) — wavelength, the starting point for every length here
- [Resonance and Tuned Circuits](/radio/resonance/) — why length sets frequency, and how traps work
- [SWR and Matching](/radio/swr_and_matching/) — matching the feed point to the line
- [Antennas and Neighbours](/radio/antennas_and_neighbours/) — consultation, Safety Code 6, and interference
