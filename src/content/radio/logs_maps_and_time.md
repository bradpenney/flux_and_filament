---
date: "2026-10-12 18:00"
title: "Logs, Maps, and Time: QSL Cards, Bearings, and UTC"
description: "The paperwork of ham radio: logbooks and QSL cards, azimuthal maps and long path, Maidenhead grid locators, UTC, and the NRC's CHU time signals from Ottawa."
heading: "Logs, Maps, and Time: QSL Cards, Bearings, and UTC"
level: Beginner
deck:
  file: /downloads/radio/logs_maps_and_time.apkg
  cards: 8
  blurb: "Logbooks and QSL confirmations, bearings and the azimuthal map, grid locators, UTC, and time and frequency stations."
  detail: "6 concept cards and 2 practice problems. They join your *Flux & Filament* deck under *Radio*, in *On the Air*, beside the cards from any other article you've added."
section: radio
---

<!-- Converted from exploring_radio/docs/logs_maps_and_time.md by tools/convert.py. -->

:::about
The sixth article in the **[On the Air](/radio/on_the_air/)** topic, after [Emergencies on the Air](/radio/emergencies_on_the_air/). Covers Basic exam section B-002 (Operating and Procedures), topic B-002-009. Before this: [Making a Voice Contact](/radio/making_a_voice_contact/) and [The Ionosphere and Skip](/radio/ionosphere_and_skip/).
:::

A contact with a station on the other side of the world takes a few minutes. Proving it happened, finding which way to point a beam to make it, and agreeing on what time it was takes a small set of tools every station keeps: a log, a map centred on home, a six-character grid code, and a clock set to UTC.

Two ideas cover them:

1. **Amateurs record and confirm their contacts,** in a log and with QSL cards or online confirmations, by habit and for awards, not because the law requires it.
2. **Location and time are shared references.** Bearings come from a map centred on your station, locations from a grid locator, and times from one world clock, UTC.

## Idea One: Logs and Confirmations

A **logbook**, on paper or in software, records each contact: the date and time in UTC, the other station's call sign, the frequency or band, the mode, and the signal reports. Many operators log their unanswered CQ calls, general calls to any station, too. It's a good habit, and it's useful when an interference question comes up, but it isn't a regulatory requirement in Canada: none of RBR-4's sections, from bands and identification to power and change of address, asks for a log, and the question bank's answer is that a logbook isn't required.

<figure>
  <img src="/images/radio/logs_maps_and_time/qsl.svg" alt="A QSL card with format-example call signs: VA1XYZ in Halifax, Nova Scotia, grid FN84, confirming a contact with VE9ABC on 2027-01-15 at 19:42 UTC on 20 metres SSB, with a report of 59. Today the same proof is often an entry confirmed in a web-based logging system." width="760" loading="lazy">
  <figcaption>A QSL card carries the same details as the log entry.</figcaption>
</figure>

A **QSL card** is written proof of a contact between two amateurs, named after the Q-code (a three-letter abbreviation beginning with Q) QSL, "I acknowledge receipt." Each station sends the other a card listing the date, UTC time, band, mode, and report. Today, proof of contact is just as often an entry confirmed in a **web-based logging system**, where both stations upload their logs and matching contacts are confirmed automatically. Award programs, such as working every Canadian province or a hundred countries, accept one or both forms, depending on the program.

## Idea Two: Where and When

### Bearings and the Azimuthal Map

A radio signal between two points travels along a **great circle**, the shortest path over the curved Earth, which on an ordinary flat map looks curved. An **azimuthal map** is a projection centred on one location, and on it every straight line from the centre is a great circle. Its most useful function is to show the **bearing**, the compass direction, from home to anywhere in the world.

<figure>
  <img src="/images/radio/logs_maps_and_time/paths.svg" alt="An azimuthal map centred on Halifax, with north at the top. The short-path bearing to Auckland, New Zealand, is 259 degrees, west-southwest; the long path, the other way round the Earth, is 79 degrees, 180 degrees from the short path." width="760" loading="lazy">
  <figcaption>From Halifax, New Zealand is west-southwest the short way and east-northeast the long way.</figcaption>
</figure>

Every great circle goes all the way round the Earth, so there are two paths to any station: the **short path** and the **long path** the other way round. A beam pointed along the long path is aimed **180 degrees** from its short-path heading. From Halifax, the great-circle bearing to Auckland, New Zealand, is about 259°, west-southwest; the long path is about 79°. When local stations are working New Zealand and you can't hear it with your beam on the short path, try turning it 180 degrees: the long path may be open when the short one isn't, because propagation depends on which part of the path is in daylight.

### Grid Locators

In a VHF contest, a timed event to make as many contacts as possible on the bands above 30 MHz, the other operator, a contester, may ask for your **grid square**: your location expressed as a 4- or 6-character Maidenhead locator code.

<figure>
  <img src="/images/radio/logs_maps_and_time/grid.svg" alt="A Maidenhead grid locator narrowing down Halifax. The field FN covers 20 by 10 degrees; the square FN84 covers 2 by 1 degree; the subsquare FN84fp covers 5 by 2.5 minutes." width="760" loading="lazy">
  <figcaption>Each pair of characters narrows the location further.</figcaption>
</figure>

The first two letters give a **field** of 20° of longitude by 10° of latitude; the next two digits a **square** of 2° by 1°; the last two letters a **subsquare** of 5′ by 2.5′. Halifax, at about 44.65° N and 63.57° W, works out to **FN84fp**: four characters, FN84, are enough for most contests.

### UTC

Radio crosses time zones in milliseconds, so activity schedules, log entries, and contact confirmations use **UTC, Coordinated Universal Time**, the successor to Greenwich Mean Time. Its reference meridian, zero longitude, passes through **Greenwich, in the United Kingdom**. The two aren't quite the same thing: Greenwich Mean Time was based on the sun's position over Greenwich, while UTC is kept by atomic clocks. For logging, they read the same.

<figure>
  <img src="/images/radio/logs_maps_and_time/utc.svg" alt="Two clocks. A net scheduled for 19:00 UTC is at 13:00, 1 PM, local time in a time zone six hours behind UTC." width="760" loading="lazy">
  <figcaption>Subtract your zone's offset to get local time.</figcaption>
</figure>

To convert, apply your time zone's offset. In a zone at UTC − 6, a net scheduled for 19:00 UTC meets at 13:00, 1 PM local.

### Time and Frequency Stations

Accurate time and frequency come by radio, too. The National Research Council of Canada's station [CHU](https://nrc.canada.ca/en/certifications-evaluations-standards/canadas-official-time/nrc-shortwave-station-broadcasts-chu), 15 km southwest of Ottawa, broadcasts Canada's official time continuously on **3,330, 7,850, and 14,670 kHz**, announcing UTC each minute, and its carriers double as standard frequencies. The United States stations WWV and WWVH do the same. For amateurs, they provide accurate and precise time and frequency references: set the station clock, or check a receiver's calibration, with no internet required.

## Common Misconceptions

- **"Canadian rules require a log."** Logging is good practice, not a regulatory requirement.
- **"A beam only points one way to a station."** There's always a long path, 180 degrees from the short one.
- **"Log in local time."** Use UTC, so both stations' logs match.
- **"A grid square is a postal code."** It's a latitude-longitude code, the same everywhere in the world.

## Practice

::::question[1. QSL]{collapsed}
What is a QSL card?

:::tip[Solution]{collapsed}
**Written proof of a contact** between two amateurs.
:::
::::

::::question[2. Azimuthal Map]{collapsed}
What's the most useful function of an azimuthal map centred on your location?

:::tip[Solution]{collapsed}
To **show the bearing to any location**.
:::
::::

::::question[3. Long Path]{collapsed}
Your short-path heading to a station is 259°. Where do you point for the long path?

:::tip[Solution]{collapsed}
**79°**, 180 degrees away.
:::
::::

::::question[4. Grid Square]{collapsed}
What is a contester asking for when they ask for your grid square?

:::tip[Solution]{collapsed}
Your **location as a 4- or 6-character code**.
:::
::::

::::question[5. The Net]{collapsed}
You're in a zone at UTC − 6. A net, a scheduled on-air meeting, starts at 19:00 UTC. What time is that where you are?

:::tip[Solution]{collapsed}
**13:00, 1 PM local.**
:::
::::

::::question[6. CHU]{collapsed}
What do CHU, WWV, and WWVH provide for amateurs?

:::tip[Solution]{collapsed}
**Accurate and precise time and frequency signals.**
:::
::::

## Quick Recap

:::recap
- **Logs**
  A log records the date and UTC time, the other station's call sign, the band, the mode and the reports. Keeping one is good practice, not a regulatory requirement.
- **Confirmations**
  A QSL card, or a match in a web-based logging system, is proof that a contact happened, and it's what operating awards are built on.
- **Bearings**
  An azimuthal map centred on your home shows the bearing to anywhere on Earth. The long path runs the opposite way round, 180° from the short path.
- **Grid locators**
  A Maidenhead locator gives a location in 4 or 6 characters: field, square, then subsquare. Halifax is FN84fp.
- **Time**
  Amateurs log in UTC, referenced to the Greenwich meridian. CHU in Ottawa, and WWV and WWVH in the United States, broadcast time and frequency standards.
:::

::flashcards

## What's Next

That completes On the Air: [the landing page](/radio/on_the_air/) lists all six articles. Which bands are open, and when, is the subject of [Propagation](/radio/propagation/); what a station does to the equipment around it is the subject of [Station & Safety](/radio/station_and_safety/).

## Further Reading

**Deep Dives**

- [NRC shortwave station broadcasts (CHU)](https://nrc.canada.ca/en/certifications-evaluations-standards/canadas-official-time/nrc-shortwave-station-broadcasts-chu) — Canada's official time on 3,330, 7,850, and 14,670 kHz

**Related Articles**

- [Making a Voice Contact](/radio/making_a_voice_contact/) — the signal reports that go in the log
- [The Ionosphere and Skip](/radio/ionosphere_and_skip/) — why a long path can be open when the short one isn't
- [Beam Antennas](/radio/beam_antennas/) — the directional antennas bearings are for
