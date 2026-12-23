---
date: "2026-12-23 17:00"
title: "VHF and UHF Antennas to Build: A Ground Plane and a Tape-Measure Yagi"
description: "Two antennas for 2 m to build in an evening: ARRL's quarter-wave ground plane and WB2HOL's tape-measure Yagi, with polarization and trimming by SWR."
heading: "VHF and UHF Antennas to Build"
level: Beginner
section: radio
deck:
  file: /downloads/radio/vhf_uhf_antennas.apkg
  cards: 7
  blurb: "A quarter-wave ground plane and a tape-measure Yagi for 2 m, polarization on VHF, and trimming by SWR."
  detail: "6 concept cards and 1 practice problem. They join your *Flux & Filament* deck under *Radio*, in *Antennas & Feedlines*, beside the cards from any other article you've added."
---

:::about
The fifth article in the **[Antennas & Feedlines](/radio/antennas_and_feedlines/)** topic, after [Beam Antennas](/radio/beam_antennas/). Covers Basic exam section B-006 (Feedlines and Antenna Systems), topics B-006-007 and B-006-010, and question B-007-004-007 on polarization. Before this: [Dipoles and Verticals](/radio/dipoles_and_verticals/) and [SWR and Matching](/radio/swr_and_matching/).
:::

An HF dipole is a project for a weekend and two tall supports. An antenna for the 2 m band fits on a workbench: a quarter wave there is under half a metre, so a good one can be built in an evening from a coax connector and some brass rod. This article builds two published designs, the ARRL's quarter-wave ground plane and Joe Leggio WB2HOL's three-element tape-measure Yagi, and then tunes them with a standing wave ratio (SWR) meter.

Two ideas sit underneath both builds:

1. **At VHF and UHF, the antenna is small.** Very high frequency (VHF, 30 to 300 MHz) and ultra high frequency (UHF, 300 MHz to 3 GHz) wavelengths are a few metres or less, so the length formulas from [Dipoles and Verticals](/radio/dipoles_and_verticals/) give dimensions you can measure with a tape.
2. **Polarization has to match.** VHF and UHF signals mostly travel by line of sight and keep the polarization they left with, so a vertical antenna hears a vertical one best.

:::danger[Sharp Edges and Power Lines]
Cut steel tape measure has edges sharp enough to cut you badly: WB2HOL's instructions call for safety glasses while cutting, sanding off burrs, and taping the cut ends. Brass rod soldered with a torch stays hot long after it stops glowing. And wherever either antenna goes up, the [power-line rule](/radio/dipoles_and_verticals/) applies: nothing on a mast should be able to reach a line if it falls.
:::

## Idea One: Small Enough to Build

A wavelength in metres is 300 ÷ f, with f in MHz, so the middle of the 2 m band, 146 MHz, has a wavelength of about 2.05 m. A quarter-wave vertical for it, by the 71.3 ÷ f rule from [Dipoles and Verticals](/radio/dipoles_and_verticals/), comes to 48.8 cm. The 70 cm band, 430 to 450 MHz in Canada, is three times higher, and its antennas are a third the size.

The ARRL's published ground planes land close to the rule of thumb:

| Band | Frequency | 71.3 ÷ f | ARRL vertical | ARRL radials |
|---|---|---|---|---|
| 2 m | 146 MHz | 48.8 cm | 49.1 cm (19 5/16 in) | 47.5 cm (18 11/16 in) |
| 70 cm | 445 MHz | 16.0 cm | 16.2 cm (6 3/8 in) | 14.6 cm (5 3/4 in) |

The formula is a starting point, not a finished length. The ARRL's own lengths differ from it by a few millimetres, and its radials are shorter than its vertical. Treat any formula length as a first cut: the last step of every build here is to measure and trim.

Small also means quick to change. A 2 m beam is light enough to hold in one hand and turn, which is what makes the tape-measure Yagi below useful for finding a hidden transmitter.

## Idea Two: Match the Polarization

An antenna's polarization is the direction of the electric field it radiates, and it's set by the direction of its elements: elements perpendicular to the ground radiate a vertically polarized wave, and elements parallel to it a horizontally polarized one. [Dipoles and Verticals](/radio/dipoles_and_verticals/#polarization) covers the basics.

On VHF and UHF, polarization matters much more than on HF. The question bank gives the reason: on HF, refraction in the ionosphere changes a wave's polarization on the way, so the sending and receiving antennas rarely line up anyway. A VHF signal travelling by [line of sight](/radio/ground_and_line_of_sight/#idea-two-line-of-sight) or ground wave arrives with the polarization it left with, so a receiving antenna turned the other way hears it weakly.

- **FM and repeaters are vertical.** Handhelds and mobile whips stand upright, so a station that wants to hear them uses a vertical antenna. In the question bank's example, a mobile station's vertical whip is best received with a vertical ground plane.
- **Turn a beam to match.** A Yagi with its elements parallel to the ground is horizontally polarized. Hold the tape-measure Yagi with its elements upright to work vertical FM stations.

## Build One: A Quarter-Wave Ground Plane

A quarter-wave ground plane is a vertical element with its own artificial ground: a few radials spreading out from the base. The ARRL's simplest version, from its Technical Information Service sheet on ground planes for 144, 222 and 440 MHz, needs nothing but an SO-239 coax connector, four screws and some rod.

<figure>
  <img src="/images/radio/vhf_uhf_antennas/groundplane.svg" alt="A quarter-wave ground-plane antenna for 146 megahertz, from ARRL's design. An SO-239 coaxial connector at the base; a vertical element 49.1 centimetres, 19 and 5 sixteenths inches, long, soldered to its centre pin; and four radials 47.5 centimetres, 18 and 11 sixteenths inches, long, bolted and soldered to the connector's mounting holes and bent down at 45 degrees. The material is 3/32 inch brass welding rod, or number 10 or 12 copper wire." width="760" loading="lazy">
  <figcaption>One connector, five pieces of rod, and a 45° bend.</figcaption>
</figure>

1. **Cut the rod.** The ARRL specifies 3/32 in or 1/16 in brass welding rod, with 3/32 in preferred for 2 m; #10 or #12 copper wire also works on 2 m. Cut the vertical and four radials to the lengths in the table above.
2. **Attach the radials.** Form a small loop at the inside end of each radial and bolt it to one of the connector's four mounting holes with #4-40 hardware.
3. **Solder.** A large soldering iron or a propane torch solders each radial and its hardware to the connector, and the vertical to the centre pin.
4. **Bend the radials down 45°.**
5. **Mount and seal.** The ARRL mounts it by passing the coax up through a plastic or aluminum mast of 3/4 in inside diameter, with a hose clamp holding the PL-259 plug in the end of the mast. Outdoors, put a little RTV sealant around the centre pin to keep water out of the connector and the coax.

The 45° bend is what makes this a 50 Ω antenna. With flat radials a quarter-wave vertical's feed point is about 36 Ω; sloping the radials down brings it close to 50 Ω, the impedance of ordinary coax. [Dipoles and Verticals](/radio/dipoles_and_verticals/#the-vertical) explains why.

## Build Two: A Tape-Measure Yagi

Joe Leggio, WB2HOL, designed this three-element beam for hidden transmitter hunts, where you point a directional antenna to find a transmitter someone has hidden. Its elements are cut from 1 inch steel tape measure, stiff enough to hold their shape and springy enough to fold when you put the antenna into a car. The boom and supports are half-inch Schedule 40 PVC pipe, crosses and tees.

<figure>
  <img src="/images/radio/vhf_uhf_antennas/tape_yagi.svg" alt="WB2HOL's three-element tape-measure Yagi for 2 metres, seen from above. A PVC boom carries a reflector of 105.1 centimetres, 41 and 3 eighths inches; a driven element of two 45.1 centimetre, 17 and 3 quarter inch, halves with a 12.7 centimetre, 5 inch, hairpin of wire across their feed points and RG-58 coax to the radio; and a director of 89.2 centimetres, 35 and 1 eighth inches. The boom pipe is 7 inches from reflector to driven element and 11 and a half inches from driven element to director. The beam points toward the director." width="760" loading="lazy">
  <figcaption>Reflector longest, director shortest, as in any Yagi; only the material is unusual.</figcaption>
</figure>

| Part | WB2HOL's length |
|---|---|
| Reflector | 41 3/8 in (105.1 cm) |
| Driven element | two halves of 17 3/4 in (45.1 cm) |
| Director | 35 1/8 in (89.2 cm) |
| Boom, reflector to driven element | 7 in (17.8 cm) of pipe |
| Boom, driven element to director | 11 1/2 in (29.2 cm) of pipe |
| Hairpin match | 5 in (12.7 cm) of wire |

The element order is the one in [Beam Antennas](/radio/beam_antennas/): the reflector is the longest element, the director the shortest, and only the driven element connects to the feedline. The lengths don't follow that article's 150, 143 and 136 ÷ f rules, and the spacing is closer than the 0.2 wavelength usually given for a three-element Yagi. WB2HOL designed it with Yagi modelling software for this material, and chose the cleanest pattern and the deepest rear null over the most forward gain. Build it to his numbers, not the formulas.

**The hairpin match.** Without it, WB2HOL found the antenna showed capacitive reactance at its feed point. A 5 in length of wire across the two feed points, bent into a U, adds enough inductance to cancel it, since inductive and capacitive reactance [pull in opposite directions](/radio/resonance/). Almost any wire works, from 22 gauge hookup wire to 14 gauge house wire.

**The feedline.** RG-58 coax connects straight to the driven element halves. Scrape the paint off the tape where the coax attaches: tape measure paint is tough enough to insulate the joint. Soldering to steel tape is possible but slow, and the heat melts the PVC, so tin the elements before mounting them, or clamp the coax under the hose clamps instead.

**Tuning.** The driven element halves are held to their PVC cross with hose clamps, so they slide. Moving them closer together or further apart tunes the match; WB2HOL's prototype reached 1:1 SWR at 146.565 MHz with the halves about 1 in apart.

The modelled performance shows what the design trades for. WB2HOL's software predicted **7.3 dBd** of forward gain, about 9.4 dBi, and a front-to-back ratio of **more than 50 dB**. WB2HOL built it for that deep notch toward the rear: turn the back of the beam toward the transmitter and its signal nearly disappears, which marks the bearing.

## Tuning by SWR

Both builds end the same way: measure where the antenna is resonant and trim it if it's off. An SWR meter between the radio and the antenna, or an antenna analyzer on its own, shows the match across the band. [SWR and Matching](/radio/swr_and_matching/#reading-the-meter) explains the reading.

<figure>
  <img src="/images/radio/vhf_uhf_antennas/trim.svg" alt="Two illustrative SWR sweeps from 140 to 150 megahertz, with the 2 metre band, 144 to 148 megahertz, shaded. Before trimming, the SWR dips lowest at 142 megahertz, below the band, which means the antenna is too long. After trimming its length by the ratio 142 to 146, the dip sits at 146 megahertz, in the middle of the band." width="760" loading="lazy">
  <figcaption>A dip below the band means too long; above it, too short.</figcaption>
</figure>

The lowest SWR marks the frequency the antenna is resonant at. Length and frequency are inversely proportional, so:

- **Dip below the band:** the antenna is **too long**. Shorten it.
- **Dip above the band:** it's **too short**. Lengthen it, or rebuild that piece a little longer.
- **How much:** new length = old length × (measured frequency ÷ wanted frequency). A vertical of 50.0 cm that dips at 143 MHz needs 50.0 × 143 ÷ 146 ≈ 49.0 cm for 146 MHz.

Trimming only goes one way: a cut rod can't be made longer. Cut the first piece a little long, then remove a few millimetres at a time and measure again. On the tape-measure Yagi, slide the driven element halves first.

Make the final measurement with the antenna mounted where it will be used.

## Common Misconceptions

Five mistakes that are easy to make with a first VHF antenna.

- **"Polarization doesn't matter."** On HF the ionosphere scrambles it; on VHF and UHF a cross-polarized antenna hears a line-of-sight signal weakly.
- **"A ground plane needs to be on the ground."** Its radials are its ground. The ARRL's version mounts on top of a mast.
- **"The formula is the finished length."** It's a starting point. Measure and trim.
- **"Any Yagi follows 150, 143 and 136 ÷ f."** Those are starting points for rod elements. A modelled design like WB2HOL's uses its own lengths and spacing.
- **"A dip below the band means the antenna is too short."** Too long: a longer antenna resonates lower.

## Practice

Six questions on lengths, polarization and trimming.

::::question[1. Quarter Wave on 2 m]{collapsed}
About how long is a quarter-wave vertical for 146 MHz, by the rule of thumb?

:::tip[Solution]{collapsed}
71.3 ÷ 146 ≈ **48.8 cm**. The ARRL's design uses 49.1 cm.
:::
::::

::::question[2. Why the Bend?]{collapsed}
Why are the radials of the ARRL ground plane bent down at 45°?

:::tip[Solution]{collapsed}
Sloping the radials down brings the feed point impedance **closer to 50 Ω**, a good match to 50 Ω coax. Flat radials give about 36 Ω.
:::
::::

::::question[3. Hearing a Mobile]{collapsed}
A mobile station is using a vertical whip on 2 m. Which antenna will receive it best: a horizontal dipole or a vertical ground plane?

:::tip[Solution]{collapsed}
The **vertical ground plane**. On VHF the signal keeps its vertical polarization by line of sight, so the receiving antenna should be vertical too.
:::
::::

::::question[4. HF and VHF]{collapsed}
Why does polarization matter more on VHF and UHF than on HF?

:::tip[Solution]{collapsed}
On HF, **refraction in the ionosphere changes the wave's polarization**, so it rarely matches the transmitting antenna anyway. VHF line-of-sight signals keep theirs.
:::
::::

::::question[5. Reading the Dip]{collapsed}
Your new ground plane's SWR is lowest at 143 MHz. Is the vertical too long or too short, and about how long should a 50.0 cm vertical be for 146 MHz?

:::tip[Solution]{collapsed}
**Too long**: a dip below the band means it resonates too low. 50.0 × 143 ÷ 146 ≈ **49.0 cm**, so trim about a centimetre, a little at a time.
:::
::::

::::question[6. The Hairpin]{collapsed}
What does the 5 in hairpin across the tape-measure Yagi's feed points do?

:::tip[Solution]{collapsed}
Its **inductance cancels the capacitive reactance** at the driven element's feed point, giving a good match to the coax.
:::
::::

## Quick Recap

:::recap
- **Small antennas**
  A 2 m wavelength is about 2 m, so a quarter-wave vertical is about 49 cm; on 70 cm, about 16 cm. The 71.3 ÷ f rule gets you close, and measuring finishes the job.
- **Polarization**
  VHF and UHF signals keep their polarization by line of sight, while the ionosphere scrambles it on HF. FM and repeater stations are vertical, so their antennas should be too.
- **The ground plane**
  ARRL's design is an SO-239 connector, a vertical of 49.1 cm and four radials of 47.5 cm bent down 45°, which brings the feed point close to 50 Ω. Seal the centre pin outdoors.
- **The tape-measure Yagi**
  WB2HOL's beam uses steel tape elements on a PVC boom, with a 5 in hairpin cancelling the feed point's capacitive reactance. It was modelled for a deep rear null: 7.3 dBd forward, more than 50 dB front to back.
- **Trimming**
  An SWR dip below the band means too long, above it too short. Scale the length by measured ÷ wanted frequency, and cut a little at a time.
:::

::flashcards

## What's Next

That completes Antennas & Feedlines: [the landing page](/radio/antennas_and_feedlines/) lists all five articles. How a signal travels once it leaves the antenna, by ground wave, line of sight, or off the ionosphere, is the subject of the [Propagation](/radio/propagation/) topic, starting with [Ground Wave and Line of Sight](/radio/ground_and_line_of_sight/).

## Further Reading

**Sources**

- [Ground-plane Antennas for 144, 222 and 440 MHz, ARRL](https://www.arrl.org/files/file/Technology/tis/info/pdf/ab18-16.pdf) — the ground plane's dimensions, materials, mounting and sealing
- [Tape Measure Beam Optimized for Radio Direction Finding, WB2HOL (archived)](https://web.archive.org/web/20160115223228/http://theleggios.net/wb2hol/projects/rdf/tape_bm.htm) — Joe Leggio's construction article: lengths, hairpin match, feedline, and modelled performance
- [Amateur basic questions, ISED](https://ised-isde.canada.ca/site/amateur-radio-operator-certificate-services/en/downloads) — the full Basic Qualification question bank, the source of this article's exam answers

**Related Articles**

- [Dipoles and Verticals: Length, Pattern, and Polarization](/radio/dipoles_and_verticals/) — the 71.3 ÷ f rule, radials, and polarization
- [Beam Antennas: Yagis, Quads, and Antenna Gain](/radio/beam_antennas/) — reflectors, directors, gain and front-to-back ratio
- [SWR and Matching: Standing Waves, Tuners, and Transformers](/radio/swr_and_matching/) — what the SWR meter is telling you
- [Repeaters and Simplex: Using VHF and UHF Locally](/radio/repeaters_and_simplex/) — what to do with a 2 m antenna once it's up
