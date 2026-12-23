---
date: "2026-10-12 00:30"
title: "The Ionosphere and Skip: How HF Signals Cross Oceans"
description: "How the sun builds the ionosphere's D, E and F regions, why HF skips thousands of kilometres, the skip zone, critical frequency and MUF, and why signals fade."
heading: "The Ionosphere and Skip: How HF Signals Cross Oceans"
level: Beginner
deck:
  file: /downloads/radio/ionosphere_and_skip.apkg
  cards: 8
  blurb: "The D, E, and F regions, day and night on the low bands, skip and hop distances, NVIS, the critical frequency and MUF, and HF fading."
  detail: "7 concept cards and 1 practice problem. They join your *Flux & Filament* deck under *Radio*, in *Propagation*, beside the cards from any other article you've added."
section: radio
---

<!-- Converted from exploring_radio/docs/ionosphere_and_skip.md by tools/convert.py. -->

:::about
The second article in the **[Propagation](/radio/propagation/)** topic, after [Ground Wave and Line of Sight](/radio/ground_and_line_of_sight/). Covers Basic exam section B-007 (Radio Wave Propagation), topics B-007-002, B-007-003, and B-007-006, and the HF questions of B-007-004. Before this: [Ground Wave and Line of Sight](/radio/ground_and_line_of_sight/) and [What Is a Radio Wave?](/radio/what_is_a_radio_wave/).
:::

A 100 W transmitter in Nova Scotia can be heard in Europe on 20 m with a wire antenna, with no satellite and no repeater in between. The signal goes up, is bent back down by a layer of charged gas a few hundred kilometres overhead, and lands an ocean away. That layer is the ionosphere, and the sun builds it fresh every morning.

Two ideas explain HF propagation:

1. **The sun ionizes the upper atmosphere into regions that bend radio waves back to Earth.** How strongly depends on the time of day, the season, and the sun's activity.
2. **Whether a signal comes back depends on its frequency and its angle.** Below the maximum usable frequency it's refracted home; above it, it's lost to space. The geometry of the bend sets how far each hop goes.

## Idea One: The Sun Builds the Ionosphere

The ionosphere forms when solar radiation ionizes the outer atmosphere: extreme ultraviolet light and X-rays knock electrons free from atoms and molecules, between about 80 and 600 km up, according to [NOAA's Space Weather Prediction Center](https://www.spaceweather.gov/phenomena/ionosphere). By day the lowest region reaches a little further down, to about 60 km. The question bank names ultraviolet as the type of radiation most responsible. Those free electrons are what bend radio waves.

<figure>
  <img src="/images/radio/ionosphere_and_skip/regions.svg" alt="The ionosphere's regions by day and night, heights approximate. By day: the D region at about 60 to 90 kilometres, which absorbs low HF; the E region at about 90 to 150 kilometres; and the F region split into F1 and F2, which gives the longest skip. By night: the D region is gone, the E region is weak, and F1 and F2 merge into a single F region." width="760" loading="lazy">
  <figcaption>The sun builds the lower regions each morning; they fade after sunset.</figcaption>
</figure>

The ionization forms in regions at different heights, which [UCAR's Center for Science Education](https://scied.ucar.edu/learning-zone/atmosphere/ionosphere) describes as having no sharp boundaries:

- **D region,** about 60 to 90 km, the closest to Earth. It doesn't return signals; it **absorbs** low-frequency HF waves during the day, and it's the least useful region for long-distance work. It disappears on most nights.
- **E region,** about 90 to 150 km, below the F region. It returns signals by day and weakens at night.
- **F region,** from about 150 km up to as high as 500 km. In daytime it separates into two sub-regions, **F1** and **F2**; at night they merge again. **F2** is the highest region, and that's why it's mainly responsible for the longest-distance propagation.

Ionization rises as the sun climbs and falls after it sets: the ionosphere is **most ionized around midday** and **least ionized shortly before dawn**, after a whole night of electrons recombining with no sunlight to replace them.

### Day and Night on the Low Bands

The D region explains a pattern every operator learns. In daylight it absorbs the low HF frequencies before they can reach the higher regions, so the **160 m and 80 m bands** are useful mainly for short-distance, ground-wave communication during the day, and they're at their worst in summer daytime, when the sun is highest and the D region strongest. After dark the D region vanishes, the signals reach the F region, and the same bands open over long distances. It's also why distant AM broadcast stations, around 1 MHz, come in at night but not during the day.

## Idea Two: Frequency, Angle, and Skip

A radio wave entering the ionosphere is gradually **refracted**, bent, by the increasing density of free electrons, the way light bends entering water. If it bends enough before it reaches the top of the ionization, it curves back down to Earth as a **sky wave**, the name for any signal returned by the ionosphere (a **ground wave**, by contrast, follows the Earth's surface, as [Ground Wave and Line of Sight](/radio/ground_and_line_of_sight/) explains). That's what causes **skip**, a signal leaping over the ground between where it leaves and where it lands.

<figure>
  <img src="/images/radio/ionosphere_and_skip/skip.svg" alt="A transmitter on the curved Earth with the F region above. A ground wave covers a short distance along the surface. Beyond it lies the skip zone, where nothing is heard: too far for the ground wave, too close for the sky wave. Sky waves going up at different angles are refracted back by the F region and land farther away; the first one lands at the end of the skip zone." width="760" loading="lazy">
  <figcaption>The skip zone sits between the end of the ground wave and the first returning sky wave.</figcaption>
</figure>

- **Skip distance** is the shortest distance at which a signal comes back down after one refraction by the ionosphere: the far edge of the skip zone. Waves sent up more steeply than that pass through the ionosphere instead of returning.
- **Hop distance** is how far any one returning wave travels before it lands, which depends on the angle it left at.
- **The skip zone** is the area too distant for the ground wave but too close for the sky wave: the gap between where the ground wave ends and where the first refracted wave comes down. Stations there hear nothing, or only scatter.

### How Far One Hop Goes

The geometry of a hop is simple triangles.

<figure>
  <img src="/images/radio/ionosphere_and_skip/geometry.svg" alt="Two panels of hop geometry. Lower angle, longer hop: from the same layer height, a wave leaving at 35 degrees lands much farther away than one leaving at 60 degrees. Higher layer, longer hop: at the same take-off angle, a wave refracted from a higher layer lands farther away than one from a lower layer." width="760" loading="lazy">
  <figcaption>Lower angles and higher regions both stretch the hop.</figcaption>
</figure>

- **A higher radiation angle shortens the hop;** the hop is longest when the angle between the ground and the radiated wave is smallest. That's why low-angle antennas are prized for long-distance work. The question bank uses "skip distance" for this hop length too, which is why it says skip distance is greatest at the lowest angle; the strict skip distance is simply the shortest hop the ionosphere will return.
- **A higher refracting region lengthens it,** at the same angle.
- **The limit:** even a wave leaving right along the horizon can only go so far before the Earth curves away. Working that out for a region at height *h* above an Earth of radius 6,371 km gives about 2,350 km for the E region at 110 km and 3,840 km for F2 at 300 km. Operators round these to the figures the exam uses: about **2,000 km per hop off the E region** and **4,000 km off F2**.

Farther than that takes more than one hop. Europe at 5,000 km from eastern Canada is a **multi-hop** path: the signal comes down, is **reflected** off the Earth's surface, and goes back up for a second hop.

### Near Vertical Incidence Sky Wave (NVIS)

Point the energy almost straight up, with a low horizontal antenna on a low HF band such as 80 m or 40 m, and it can come back down all around you, filling in the skip zone. **NVIS** gives medium-range HF coverage regardless of hills and valleys in between, which makes it valuable for emergency communications in difficult terrain.

### Critical Frequency and Maximum Usable Frequency

Whether a wave comes back depends on its frequency: the higher the frequency, the less the ionosphere bends it.

<figure>
  <img src="/images/radio/ionosphere_and_skip/muf.svg" alt="Two panels. Straight up: frequencies below the critical frequency are returned to Earth, and those above it pass through; the critical frequency is the highest a region returns at vertical incidence. At a slant: frequencies below the maximum usable frequency are bent back to Earth and those above it are lost; an oblique path returns frequencies well above the critical frequency." width="760" loading="lazy">
  <figcaption>The slant of the path raises the highest usable frequency.</figcaption>
</figure>

- **Critical frequency:** observatories probe the ionosphere with signals sent straight up, at vertical incidence. The highest frequency a region reflects that way is its critical frequency.
- **Oblique paths go higher.** A wave entering the ionosphere at a slant needs less bending to turn around, so two continents can communicate at a frequency well above the local critical frequency.
- **Maximum usable frequency (MUF):** the highest frequency that will reach a given destination. Waves below the MUF are bent back to Earth; above it they pass through into space.
- **Optimum working frequency:** usually slightly lower than the MUF, for the most reliable long-range signal.

The MUF varies with the amount of solar radiation the ionosphere receives, so it rises every morning as ultraviolet increases and falls at night. Some practical consequences:

- **20 m is the reliable daytime band.** It usually supports long-distance daytime propagation even near the bottom of the solar cycle, when the higher bands are closed.
- **10 m needs a high MUF.** Listening for 10 m beacon stations, low-power transmitters that send their call signs continuously, is a quick test of whether a path to western Europe is open on 28 MHz.
- **On the low bands, the MUF isn't the problem.** It's D-region absorption by day.

## Fading on HF

HF signals rarely hold steady. A signal arriving by more than one path, a one-hop and a two-hop path for example, varies in strength as small changes in the ionosphere shift the paths' relative timing, the HF version of the [multipath fading](/radio/ground_and_line_of_sight/#when-two-paths-arrive) heard on VHF.

- **Selective fading** happens when different frequencies within one signal fade differently, because of phase differences between the signal's components at the receiver. It's more pronounced on **wide-bandwidth** signals, which is one reason HF voice is single sideband (SSB, explained in [Modulation](/radio/modulation/)), not FM: AM and wideband modes come out garbled as different parts of the signal fade at different moments. The other main reason is space: an SSB signal needs about 3 kHz, half an AM signal's width and a fraction of FM's, and HF bands are narrow.
- **Polarization rarely survives the trip.** Refraction, reflection, and Faraday rotation (a twisting of the wave's polarization by the Earth's magnetic field as it passes through the charged gas) all change a wave's polarization along the way. That's why matching polarization matters on VHF and UHF but much less on HF.

## Common Misconceptions

- **"The ionosphere is a mirror."** It refracts gradually; a wave bends back rather than bouncing off a surface.
- **"The D region reflects low-band signals."** It absorbs them, by day.
- **"Higher frequencies always go farther."** Only up to the MUF; above it, the signal is gone.
- **"The skip zone is where signals are weakest."** It's where nothing comes back at all, between ground wave and sky wave.

## Practice

::::question[1. What Forms the Ionosphere]{collapsed}
What causes the ionosphere to form?

:::tip[Solution]{collapsed}
**Solar radiation ionizing the outer atmosphere**: mainly ultraviolet, by the bank's answer.
:::
::::

::::question[2. Daytime 80 m]{collapsed}
Why are 160 m and 80 m mostly short-range during daylight?

:::tip[Solution]{collapsed}
**D-region absorption.**
:::
::::

::::question[3. One Hop]{collapsed}
About how far does one F2 hop normally go? One E hop?

:::tip[Solution]{collapsed}
About **4,000 km** for F2 and **2,000 km** for E.
:::
::::

::::question[4. Raising the Angle]{collapsed}
With the same refracting height, what does a higher radiation angle do to the length of a hop (what the question bank calls skip distance)?

:::tip[Solution]{collapsed}
It **decreases** it: a steeper wave comes back down closer to the transmitter.
:::
::::

::::question[5. MUF]{collapsed}
What happens to waves below the maximum usable frequency when they reach the ionosphere?

:::tip[Solution]{collapsed}
They're **bent back to Earth**.
:::
::::

::::question[6. Across the Ocean]{collapsed}
Why can two continents communicate on a frequency above the local critical frequency?

:::tip[Solution]{collapsed}
The signal enters the ionosphere at an **oblique angle**.
:::
::::

## Quick Recap

:::recap
- **Formation**
  Ultraviolet light and X-rays from the sun ionize the upper atmosphere, from about 60 km up by day to about 600 km. It's most ionized at midday and least just before dawn.
- **Regions**
  The D region absorbs low HF signals by day and fades away at night. The E region sits below the F region, which splits into F1 and F2 in daylight; F2, the highest, gives the longest hops.
- **Skip**
  Refraction bends a wave back to Earth. Between the end of the ground wave and the first returning sky wave lies the skip zone, where nothing is heard. A lower angle or a higher region makes each hop longer.
- **Distances**
  One hop reaches about 2,000 km off the E region and 4,000 km off F2. Anything farther needs several hops, with the signal reflecting off the Earth in between.
- **MUF**
  The critical frequency is the highest one that returns from straight overhead; a slanting path returns much higher frequencies, up to the MUF. The MUF moves with the sun, and the most reliable frequency sits a little below it.
- **On the exam**
  The question bank uses "skip distance" for the length of a hop as well as for the shortest distance a sky wave returns. That's why its answers say skip distance is greatest at the lowest angle; [How Far One Hop Goes](#how-far-one-hop-goes) shows how the two meanings fit together.
:::

::flashcards

## What's Next

Everything here depends on how much the sun is giving the ionosphere to work with. [The Sun and Propagation](/radio/sun_and_propagation/) covers the 11-year solar cycle, solar flares, and the unusual paths that sporadic E, aurora, and meteors open.

## Further Reading

**Deep Dives**

- [The Ionosphere: NOAA Space Weather Prediction Center](https://www.spaceweather.gov/phenomena/ionosphere) — how solar radiation forms it, and its height range
- [The Ionosphere: UCAR Center for Science Education](https://scied.ucar.edu/learning-zone/atmosphere/ionosphere) — the D, E, and F regions, day and night

**Related Articles**

- [Ground Wave and Line of Sight](/radio/ground_and_line_of_sight/) — ground wave, line of sight, and multipath
- [Dipoles and Verticals](/radio/dipoles_and_verticals/) — the antennas, and their polarization
- [Modulation](/radio/modulation/) — why narrow modes cope with selective fading better
