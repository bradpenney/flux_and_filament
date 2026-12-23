---
date: "2026-10-12 02:00"
title: "The Sun and Propagation: Solar Cycles, Flares, and Scatter"
description: "How the 11-year sunspot cycle and solar flux drive HF conditions, sudden ionospheric disturbances, and how sporadic E, aurora and meteor scatter work."
heading: "The Sun and Propagation: Solar Cycles, Flares, and Scatter"
level: Beginner
deck:
  file: /downloads/radio/sun_and_propagation.apkg
  cards: 10
  blurb: "The 11-year cycle and solar flux, sudden ionospheric disturbances, geomagnetic storms and the K and A indices, and sporadic E, aurora, and meteor scatter."
  detail: "10 concept cards. They join your *Flux & Filament* deck under *Radio*, in *Propagation*, beside the cards from any other article you've added."
section: radio
---

<!-- Converted from exploring_radio/docs/sun_and_propagation.md by tools/convert.py. -->

:::about
The third article in the **[Propagation](/radio/propagation/)** topic, after [The Ionosphere and Skip](/radio/ionosphere_and_skip/). Covers Basic exam section B-007 (Radio Wave Propagation), topic B-007-005, the solar-disturbance question of B-007-004, and the sporadic-E, auroral, and scatter questions of B-007-007 and B-007-008. Before this: [The Ionosphere and Skip](/radio/ionosphere_and_skip/).
:::

The number HF operators check every morning is measured in British Columbia. At the Penticton Radio Observatory, Canada has recorded the sun's radio output at 10.7 cm since 1947, first at Ottawa, according to [NOAA's Space Weather Prediction Center](https://www.spaceweather.gov/phenomena/f107-cm-radio-emissions). When that number is high, the 10 m band opens to the whole world; when it's low, 10 m can stay quiet for years.

Two ideas cover the sun's part in propagation:

1. **The sun's activity sets how much the ionosphere can do.** It rises and falls over an 11-year cycle, tracked by sunspots and the solar flux, and it also changes hour by hour.
2. **Unusual patches and trails of ionization open unusual paths.** Sporadic E, aurora, and meteor trails carry VHF signals far beyond the horizon, and scattering sends weak signals into places normal skip can't reach.

## Idea One: The Solar Cycle

Solar radiation influences all radio communication beyond ground-wave and line-of-sight range, and all frequencies throughout the spectrum are affected by the sun to some degree. The ionosphere's ability to refract HF signals depends on the amount of solar radiation it receives, and that amount isn't constant.

<figure>
  <img src="/images/radio/sun_and_propagation/cycle.svg" alt="An illustrative curve of solar flux over 22 years: two solar cycles, each about 11 years from minimum to minimum, rising to a maximum where more sunspots mean more ionization and the 10 metre band and above open for long-distance contacts. NOAA reports the 10.7 centimetre solar flux ranging from below 50 to above 300 units over a cycle." width="760" loading="lazy">
  <figcaption>About 11 years from one quiet sun to the next.</figcaption>
</figure>

- **Sunspots** are dark, magnetically active regions on the sun's surface. The more sunspots there are, the more extreme ultraviolet and X-ray radiation the sun emits, and the greater the ionization of the upper atmosphere. NOAA notes that this radiation varies by nearly a factor of ten over the cycle.
- **The solar cycle** averages about **11 years** from minimum to minimum, and it's the major cause of cyclical, year-to-year changes in HF propagation.
- **Solar flux** is the radio-frequency energy emitted by the sun. The **solar-flux index** is a measure of solar activity taken at one specific frequency: the 10.7 cm, 2,800 MHz, measurement from Penticton, reported in solar flux units. NOAA reports it ranging from below 50 to above 300 over a cycle, and it tracks the sunspot number closely.
- **At high sunspot numbers,** frequencies up to 40 MHz or even higher become usable for long-distance communication: 10 m and 6 m open around the world. At the bottom of the cycle, the maximum usable frequency (MUF), the highest frequency the ionosphere will return between two places, often stays below them.

On a daily basis, the sun's electromagnetic radiation and the streams of particles it sends out both influence the ionosphere.

### Sudden Ionospheric Disturbances

A **solar flare** is a sudden burst of energy from an active region, typically near a sunspot group.

<figure>
  <img src="/images/radio/sun_and_propagation/flare.svg" alt="A solar flare sends X-rays to Earth at the speed of light. On the sunlit side they charge up the D region, which absorbs HF signals; the night side is unaffected. Flares last minutes to hours; trying a higher frequency band can help." width="760" loading="lazy">
  <figcaption>A flare's X-rays arrive in about eight minutes and deepen the D region's absorption.</figcaption>
</figure>

Its X-rays reach Earth at the speed of light and produce extra ionization in the D region, the ionosphere's lowest region, which absorbs low HF signals, on the sunlit side. NOAA's description of these [radio blackouts](https://www.spaceweather.gov/phenomena/solar-flares-radio-blackouts): HF signals passing through "lose energy due to the more frequent collisions," and are degraded or absorbed, mainly across 3 to 30 MHz. This **sudden ionospheric disturbance (SID)** hits the lower frequencies hardest, since D-region absorption is strongest there. To keep an HF contact going during one, **try a higher frequency band**.

### Geomagnetic Storms

A flare is over in minutes to hours. The sun's slower eruptions do their damage a day or more later, and they hit hardest at high latitudes, under the auroral zone that crosses much of Canada.

<figure>
  <img src="/images/radio/sun_and_propagation/arrivals.svg" alt="Three things the sun sends, three arrival times, on a log time scale from one minute to four weeks. X-rays travel at the speed of light and arrive in about 8 minutes, causing a sudden ionospheric disturbance on the sunlit side that absorbs the low HF bands for minutes to hours. Energetic protons arrive in tens of minutes or less and cause polar cap absorption, blocking HF near the poles for days to weeks. A coronal mass ejection's plasma cloud arrives in 15 hours to several days and causes a geomagnetic storm, during which HF is unreliable at auroral latitudes, over much of Canada; the bar shows a day or two of disruption after a late arrival. Dots and dashed boxes show when each arrives; solid bars how long the effect lasts." width="900" loading="lazy">
  <figcaption>Spans from NOAA and Natural Resources Canada, drawn on a log scale; not measured data.</figcaption>
</figure>

- **Coronal mass ejections (CMEs)** are clouds of plasma and magnetic field thrown off the sun, often alongside a flare. NOAA's [Space Weather Prediction Center](https://www.spaceweather.gov/phenomena/coronal-mass-ejections) notes the fastest Earth-directed ones arrive in as little as 15 to 18 hours, while slower ones take several days. When one hits Earth's magnetic field, it sets off a **geomagnetic storm**, a major disturbance of the field and of the ionosphere beneath it. Fast streams of solar wind from **coronal holes** cause weaker storms the same way.
- **Energetic protons** from a large eruption arrive much sooner, in "10's of minutes or less" by NOAA's account. Earth's field steers them down near the magnetic poles, where they ionize the lowest part of the ionosphere and absorb HF signals. Natural Resources Canada calls this a **polar cap absorption (PCA)** event: it "may last from days to weeks," and HF communication in polar regions "is often impossible" while it does.

For HF, a storm disturbs the ionosphere most strongly at **auroral latitudes**. Natural Resources Canada's [space weather effects page](https://spaceweather.gc.ca/tech/index-en.php) (modified 2019-03-01) names them directly: "Ionospheric disturbances are especially significant at auroral latitudes, such as over much of Canada," and during storms there, "HF radio communication may be unreliable." Paths that cross the auroral zone, such as Canada to Europe or Asia over the pole, suffer first and most. The same storm can open the VHF [aurora](#idea-two-unusual-ionization-unusual-paths) mode described below.

#### Reading the K and A Indices

Storms are measured by magnetometers on the ground, two of them in Canada, at Meanook and Ottawa, among the observatories NOAA uses for its estimate. NOAA's [K-index page](https://www.spaceweather.gov/products/planetary-k-index) explains that the **K index** rates the disturbance of Earth's field over a three-hour interval as a whole number from 0 to 9, "with 1 being calm and 5 or more indicating a geomagnetic storm." The planetary version, **Kp**, combines observatories around the world. The **A index** is the same activity on a linear scale: the German Research Centre for Geosciences, which publishes the official Kp, derives **ap** as the linear form and **Ap** as the daily mean of ap. Propagation bulletins quote both: K for the last three hours, A for the whole day.

NOAA turns Kp into its **G scale** of storm levels, and the HF effects it lists climb with each step:

| Kp | NOAA level | HF effect, as NOAA's [scales](https://www.spaceweather.gov/noaa-scales-explanation) describe it |
|---|---|---|
| 5 | G1, minor | (none listed for HF) |
| 6 | G2, moderate | "HF radio propagation can fade at higher latitudes" |
| 7 | G3, strong | "HF radio may be intermittent" |
| 8 | G4, severe | "HF radio propagation sporadic" |
| 9 | G5, extreme | "HF (high frequency) radio propagation may be impossible in many areas for one to two days" |

The practical rule follows from the geography: when K is high, favour paths that stay south of the auroral zone, and point a VHF beam north to listen for aurora.

## Idea Two: Unusual Ionization, Unusual Paths

Beyond the everyday ionosphere, several kinds of short-lived ionization open paths that normal propagation can't.

<figure>
  <img src="/images/radio/sun_and_propagation/modes.svg" alt="Four unusual propagation modes. Sporadic E: dense patches of ionization at E-region height, most often used on 6 metres. Aurora: ionization at E-region height toward the pole, so point the beam north; CW survives the distortion. Meteor scatter: brief ionized meteor trails, effective from 30 to 100 megahertz and best on 6 metres, giving short bursts of signal. HF scatter: energy scattered into the skip zone, weak and distorted, often near the MUF." width="760" loading="lazy">
  <figcaption>Four ways a signal reaches places normal propagation doesn't.</figcaption>
</figure>

- **Sporadic E.** Patches of unusually dense ionization at the height of the ionosphere's E region, about 90 to 150 km up, appearing and vanishing unpredictably. They can return signals far higher in frequency than the normal E region can. The E region is the one that most affects sky-wave propagation on the **6 m band**, and 6 m is where sporadic E's extended-distance effect is most often heard, though it can open 10 m and, more rarely, 2 m as well.
- **Aurora.** The particles behind the northern lights ionize the atmosphere at E-region height near the pole. In the northern hemisphere, point a directional antenna **north** and bounce VHF signals off the auroral curtain. The motion of the aurora distorts everything that comes back, so **CW**, readable even when distorted, is the most reliable mode.
- **Meteor scatter.** Meteors burning up leave brief trails of ionization that reflect signals for a second or so. It's most effective from **30 to 100 MHz**, best of all on **6 m**, and works in short bursts.
- **HF scatter.** A little energy is scattered in many directions, by irregularities in the ionosphere and, separately, by rough ground where a sky wave lands. Some of it reaches the skip zone, the gap between the end of the ground wave (the signal that follows the Earth's surface) and the first returning sky wave. Scattered signals are weak, because only a small part of the energy goes that way, and distorted, because it arrives by several paths at once. A weak, distorted HF signal from a station in your skip zone, especially near the MUF, is probably scatter.

On VHF and UHF, the equivalent everyday mode is **tropospheric scatter**, covered in [Ground Wave and Line of Sight](/radio/ground_and_line_of_sight/#bending-and-ducting).

## Common Misconceptions

- **"Sunspots interfere with radio."** More sunspots mean more ionization and better HF conditions; flares are the disruptive events.
- **"A flare affects the whole planet."** The X-rays affect the sunlit side only.
- **"During a blackout, drop to a lower band."** Go higher; the D region absorbs the low frequencies most.
- **"A flare and a geomagnetic storm are the same event."** A flare's X-rays arrive in minutes and hit the sunlit D region; a storm comes from a CME's particles, hours to days later, and hits high latitudes, including much of Canada, for days.
- **"Aurora is visible-light only."** It ionizes at E-region height and returns VHF signals, distorted.

## Practice

::::question[1. More Sunspots]{collapsed}
How do more sunspots change the ionosphere?

:::tip[Solution]{collapsed}
**More ionization.**
:::
::::

::::question[2. The Cycle]{collapsed}
How long is an average sunspot cycle?

:::tip[Solution]{collapsed}
About **11 years**.
:::
::::

::::question[3. Solar Flux Index]{collapsed}
What is the solar-flux index?

:::tip[Solution]{collapsed}
A **measure of solar activity taken at a specific frequency**: 10.7 cm, 2,800 MHz, measured in Canada.
:::
::::

::::question[4. Blackout]{collapsed}
A sudden ionospheric disturbance wipes out your HF contact. What should you try?

:::tip[Solution]{collapsed}
**A higher frequency band.**
:::
::::

::::question[5. Aurora]{collapsed}
Where should a northern-hemisphere station point a beam to work auroral propagation, and in what mode?

:::tip[Solution]{collapsed}
**North**, using **CW**.
:::
::::

::::question[6. Meteors]{collapsed}
On which band is meteor scatter most effective?

:::tip[Solution]{collapsed}
**6 m** (the 30–100 MHz range).
:::
::::

::::question[7. Kp 7]{collapsed}
The forecast says Kp will reach 7. What is that on NOAA's G scale, and what do you expect on a 20 m path from Canada to Europe?

:::tip[Solution]{collapsed}
**G3, strong.** NOAA expects HF to be intermittent. The path crosses the auroral zone, which the storm disturbs most, so expect fading and dropouts; paths farther south fare better, and VHF aurora may open to the north.
:::
::::

## Quick Recap

:::recap
- **Sunspots**
  More sunspots mean more ionization and a higher MUF. Near the peak of the cycle, frequencies up to 40 MHz and above open for long-distance work.
- **The cycle**
  The sunspot cycle runs about 11 years, and it's the main reason HF conditions change from one year to the next.
- **Solar flux**
  Solar flux measures the sun's radio output. The index HF operators check is measured at 10.7 cm, 2,800 MHz, at Penticton, British Columbia.
- **SID**
  A flare's X-rays reach Earth in minutes and strengthen the D region on the sunlit side, which absorbs HF. Moving to a higher band can help.
- **Geomagnetic storms**
  A coronal mass ejection arrives 15 hours to several days later and disturbs HF most at auroral latitudes, which cover much of Canada. The K index rates the disturbance from 0 to 9 every three hours, with 5 or more counting as a storm, and the A index is the daily figure.
- **Unusual modes**
  Sporadic E opens 6 m most often, aurora rewards a beam pointed north and CW, meteor trails carry brief signals from 30 to 100 MHz, and HF scatter brings weak, distorted signals into the skip zone.
:::

::flashcards

## What's Next

That completes Propagation: [the landing page](/radio/propagation/) lists all three articles. Knowing where a signal can go is half of operating; the other half is what to say when it gets there, the subject of the exam's B-002 section and [The Amateur's Code](/radio/amateurs_code/).

## Further Reading

**Deep Dives**

- [F10.7 cm Radio Emissions: NOAA Space Weather Prediction Center](https://www.spaceweather.gov/phenomena/f107-cm-radio-emissions) — the solar flux index and its Canadian measurement
- [Solar Flares (Radio Blackouts): NOAA Space Weather Prediction Center](https://www.spaceweather.gov/phenomena/solar-flares-radio-blackouts) — how flares absorb HF signals
- [The Ionosphere: NOAA Space Weather Prediction Center](https://www.spaceweather.gov/phenomena/ionosphere) — the solar cycle's effect on ionizing radiation
- [Geomagnetic Storms: NOAA Space Weather Prediction Center](https://www.spaceweather.gov/phenomena/geomagnetic-storms) — how CMEs and fast solar wind disturb Earth's field
- [Space Weather Effects on Technology: Natural Resources Canada](https://spaceweather.gc.ca/tech/index-en.php) — HF radio, polar cap absorption, and auroral latitudes over much of Canada

**Related Articles**

- [The Ionosphere and Skip](/radio/ionosphere_and_skip/) — the regions and the MUF the sun controls
- [Ground Wave and Line of Sight](/radio/ground_and_line_of_sight/) — tropospheric bending, ducting, and scatter
- [Beam Antennas](/radio/beam_antennas/) — the directional antennas aurora and meteor-scatter work needs
