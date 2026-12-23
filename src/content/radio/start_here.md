---
date: "2026-10-01 14:00"
title: "Start Here: The Electricity Behind Amateur Radio"
description: "Where to start with amateur radio in Canada: every topic in reading order, mapped to the Basic Qualification exam, and the electricity worth learning first."
heading: "Start Here: The Electricity Behind Radio"
level: Beginner
kind: standalone
section: radio
---

<!-- Converted from exploring_radio/docs/start_here.md by tools/convert.py. -->

:::about
The first page to read in this section. No prior knowledge required.
:::

A radio signal is alternating current: the same current that flows in a flashlight, except that it reverses direction millions of times a second and leaves the antenna as a wave. Every idea in amateur radio, from antennas to propagation to the power limits in the regulations, is built on a handful of facts about electricity.

This page is the map of the whole site. The radio topics come first, in the order they're meant to be read; the electricity they rest on follows, as a path to take first if it's new to you.

## The Radio Topics, in Order

The Basic Qualification exam is divided into eight sections, numbered B-001 to B-008 in the Innovation, Science and Economic Development Canada (ISED) question bank. The topics in this section follow them:

1. **[Getting Licensed](/radio/getting_licensed/):** the certificate, the exam, call signs, and the regulations (B-001). It needs no electricity, so it's the natural place to begin.
2. **[Radio Fundamentals](/radio/radio_fundamentals/):** radio waves, decibels, reactance, resonance, modulation, and how transmitters and receivers work (the radio-specific parts of B-005, and the transmitter and receiver questions in B-003).
3. **[Antennas & Feedlines](/radio/antennas_and_feedlines/):** coax, standing wave ratio (SWR), matching, dipoles, verticals, and beams (B-006).
4. **[Propagation](/radio/propagation/):** ground wave, line of sight, the ionosphere, skip, and the sun (B-007).
5. **[On the Air](/radio/on_the_air/):** conduct, repeaters, voice and Morse procedure, emergencies, and logging (B-002).
6. **[Station & Safety](/radio/station_and_safety/):** setting up a station, working safely around its power, and interference (station topics from B-003, and all of B-008).
7. **[Digital Modes & SDR](/radio/digital_modes_and_sdr/):** [Digital Modes](/radio/digital_modes/), on RTTY, PSK31, FT8 and packet radio (B-003-015), then [Software-Defined Radio](/radio/software_defined_radio/), which goes beyond the exam.

Radio Fundamentals is where the electricity matters. If Ohm's law, AC and capacitors are already familiar, go straight to it; if not, take the path below first.

:::tip[Rusty on electricity? Take this path first]
The foundations live in the **[Electronics](/electronics/)** section, so they're written once and shared rather than repeated here. The path keeps that section's own reading order, so nothing here has to be read twice in a different sequence. The map shows its two lines meeting at Radio Fundamentals, and the table under it lists every stop in order with the exam topics it covers.
:::

<figure class="transit-map">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 670" width="1080" height="670" style="max-width:100%;height:auto" role="group" aria-labelledby="tm-title tm-desc" font-family="IBM Plex Sans, Helvetica, Arial, sans-serif">
<title id="tm-title">The path from electricity to radio, as a transit map</title>
<desc id="tm-desc">A transit map of the path from electricity to radio, in Electronics' reading order. The amber Circuit Foundations line runs through stops 1 to 12: conductors, prefixes, voltage, current, resistance, Ohm's law, fuses, AC vs DC, magnetism, series and parallel, capacitors, and inductors. The green Components and Power line runs through stops 13 to 18: resistor types, diodes and LEDs, transistors, vacuum tubes, batteries, and voltage regulators. The two lines meet at the Radio Fundamentals interchange, where the blue Radio line in this section begins, running on to antennas and feedlines, propagation, on the air, and station and safety. Every stop, and the interchange, is a link to its article or topic.</desc>
<style>.tm-stop .tm-ring{stroke:#1a202c;stroke-width:3;transition:stroke .15s}.tm-stop:hover .tm-ring,.tm-stop:focus-visible .tm-ring{stroke:#2b2417;stroke-width:4}.tm-stop:hover .tm-lbl,.tm-stop:focus-visible .tm-lbl{fill:#2b2417;text-decoration:underline}.tm-stop:focus{outline:none}</style>
<defs>
<linearGradient id="tm-panel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eeebe5"/><stop offset="1" stop-color="#e9e5de"/></linearGradient>
<linearGradient id="tm-gloss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0.45"/><stop offset="0.45" stop-color="#ffffff" stop-opacity="0.05"/><stop offset="0.55" stop-color="#000000" stop-opacity="0"/><stop offset="1" stop-color="#000000" stop-opacity="0.35"/></linearGradient>
<radialGradient id="tm-ball-dc" cx="35%" cy="32%" r="70%"><stop offset="0" stop-color="#fbd89d"/><stop offset="0.45" stop-color="#f59e0b"/><stop offset="1" stop-color="#6e4704"/></radialGradient>
<radialGradient id="tm-ball-parts" cx="35%" cy="32%" r="70%"><stop offset="0" stop-color="#b5e3c9"/><stop offset="0.45" stop-color="#48bb78"/><stop offset="1" stop-color="#205435"/></radialGradient>
<radialGradient id="tm-ball-radio" cx="35%" cy="32%" r="70%"><stop offset="0" stop-color="#b3d6f3"/><stop offset="0.45" stop-color="#4299e1"/><stop offset="1" stop-color="#1d4465"/></radialGradient>
</defs>
<rect x="15" y="15" width="1050" height="640" rx="14" fill="url(#tm-panel)" stroke="#aaa395" stroke-opacity="0.6"/>
<text x="540.0" y="52.0" font-size="13" fill="#5a676e" text-anchor="middle" font-weight="normal" font-style="italic">Click any stop to open its article</text>
<path d="M900,150 L900,450 Q900,470 880,470 L600,470" fill="none" stroke="#000000" stroke-opacity="0.45" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" transform="translate(2,4)"/>
<path d="M900,150 L900,450 Q900,470 880,470 L600,470" fill="none" stroke="#48bb78" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M900,150 L900,450 Q900,470 880,470 L600,470" fill="none" stroke="#3a9d63" stroke-opacity="0.55" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" transform="translate(-1,-2)"/>
<path d="M500,490 L500,560 Q500,580 520,580 L935,580" fill="none" stroke="#000000" stroke-opacity="0.45" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" transform="translate(2,4)"/>
<path d="M500,490 L500,560 Q500,580 520,580 L935,580" fill="none" stroke="#4299e1" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M500,490 L500,560 Q500,580 520,580 L935,580" fill="none" stroke="#2d8fde" stroke-opacity="0.55" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" transform="translate(-1,-2)"/>
<path d="M60,130 L780,130 Q800,130 800,150 L800,240 Q800,260 780,260 L100,260 Q80,260 80,280 L80,450 Q80,470 100,470 L400,470" fill="none" stroke="#000000" stroke-opacity="0.45" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" transform="translate(2,4)"/>
<path d="M60,130 L780,130 Q800,130 800,150 L800,240 Q800,260 780,260 L100,260 Q80,260 80,280 L80,450 Q80,470 100,470 L400,470" fill="none" stroke="#f59e0b" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M60,130 L780,130 Q800,130 800,150 L800,240 Q800,260 780,260 L100,260 Q80,260 80,280 L80,450 Q80,470 100,470 L400,470" fill="none" stroke="#c07a08" stroke-opacity="0.55" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" transform="translate(-1,-2)"/>
<a class="tm-stop" href="/radio/radio_fundamentals/" aria-label="Radio Fundamentals, in Radio">
<title>Radio Fundamentals, in Radio</title>
<rect x="403.0" y="453.0" width="200" height="44" rx="22" fill="#000000" fill-opacity="0.4"/>
<rect x="400.0" y="448.0" width="200" height="44" rx="22" fill="#e6e3dd" stroke="#4299e1" stroke-width="4"/>
<rect x="400.0" y="448.0" width="200" height="44" rx="22" fill="url(#tm-gloss)" opacity="0.5"/>
<text x="500.0" y="468.0" font-size="15" fill="#106aa3" text-anchor="middle" font-weight="bold">Radio Fundamentals</text>
<text x="500.0" y="484.0" font-size="11" fill="#5a676d" text-anchor="middle" font-weight="normal" font-style="italic">decibels, reactance, resonance</text>
</a>
<a class="tm-stop" href="/electronics/conductors_and_insulators/" aria-label="1. Conductors, in Electronics">
<title>1. Conductors, in Electronics</title>
<circle cx="62" cy="134" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="60" cy="130" r="15" fill="url(#tm-ball-dc)"/>
<text x="60" y="135" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">1</text>
<text class="tm-lbl" x="60" y="104" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">Conductors</text>
</a>
<a class="tm-stop" href="/electronics/metric_prefixes/" aria-label="2. Prefixes, in Electronics">
<title>2. Prefixes, in Electronics</title>
<circle cx="172" cy="134" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="170" cy="130" r="15" fill="url(#tm-ball-dc)"/>
<text x="170" y="135" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">2</text>
<text class="tm-lbl" x="170" y="104" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">Prefixes</text>
</a>
<a class="tm-stop" href="/electronics/voltage/" aria-label="3. Voltage, in Electronics">
<title>3. Voltage, in Electronics</title>
<circle cx="282" cy="134" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="280" cy="130" r="15" fill="url(#tm-ball-dc)"/>
<text x="280" y="135" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">3</text>
<text class="tm-lbl" x="280" y="104" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">Voltage</text>
</a>
<a class="tm-stop" href="/electronics/current/" aria-label="4. Current, in Electronics">
<title>4. Current, in Electronics</title>
<circle cx="392" cy="134" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="390" cy="130" r="15" fill="url(#tm-ball-dc)"/>
<text x="390" y="135" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">4</text>
<text class="tm-lbl" x="390" y="104" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">Current</text>
</a>
<a class="tm-stop" href="/electronics/resistance/" aria-label="5. Resistance, in Electronics">
<title>5. Resistance, in Electronics</title>
<circle cx="502" cy="134" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="500" cy="130" r="15" fill="url(#tm-ball-dc)"/>
<text x="500" y="135" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">5</text>
<text class="tm-lbl" x="500" y="104" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">Resistance</text>
</a>
<a class="tm-stop" href="/electronics/ohms_law/" aria-label="6. Ohm's Law, in Electronics">
<title>6. Ohm's Law, in Electronics</title>
<circle cx="612" cy="134" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="610" cy="130" r="15" fill="url(#tm-ball-dc)"/>
<text x="610" y="135" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">6</text>
<text class="tm-lbl" x="610" y="104" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">Ohm's Law</text>
</a>
<a class="tm-stop" href="/electronics/open_short_fuses/" aria-label="7. Fuses, in Electronics">
<title>7. Fuses, in Electronics</title>
<circle cx="722" cy="134" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="720" cy="130" r="15" fill="url(#tm-ball-dc)"/>
<text x="720" y="135" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">7</text>
<text class="tm-lbl" x="720" y="104" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">Fuses</text>
</a>
<a class="tm-stop" href="/electronics/ac_dc/" aria-label="8. AC vs DC, in Electronics">
<title>8. AC vs DC, in Electronics</title>
<circle cx="702" cy="264" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="700" cy="260" r="15" fill="url(#tm-ball-dc)"/>
<text x="700" y="265" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">8</text>
<text class="tm-lbl" x="700" y="296" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">AC vs DC</text>
</a>
<a class="tm-stop" href="/electronics/magnetism/" aria-label="9. Magnetism, in Electronics">
<title>9. Magnetism, in Electronics</title>
<circle cx="582" cy="264" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="580" cy="260" r="15" fill="url(#tm-ball-dc)"/>
<text x="580" y="265" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">9</text>
<text class="tm-lbl" x="580" y="296" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">Magnetism</text>
</a>
<a class="tm-stop" href="/electronics/series_and_parallel/" aria-label="10. Series &amp; Parallel, in Electronics">
<title>10. Series &amp; Parallel, in Electronics</title>
<circle cx="462" cy="264" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="460" cy="260" r="15" fill="url(#tm-ball-dc)"/>
<text x="460" y="265" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">10</text>
<text class="tm-lbl" x="460" y="296" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">Series &amp;</text>
<text class="tm-lbl" x="460" y="314" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">Parallel</text>
</a>
<a class="tm-stop" href="/electronics/capacitors/" aria-label="11. Capacitors, in Electronics">
<title>11. Capacitors, in Electronics</title>
<circle cx="342" cy="264" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="340" cy="260" r="15" fill="url(#tm-ball-dc)"/>
<text x="340" y="265" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">11</text>
<text class="tm-lbl" x="340" y="296" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">Capacitors</text>
</a>
<a class="tm-stop" href="/electronics/inductors/" aria-label="12. Inductors, in Electronics">
<title>12. Inductors, in Electronics</title>
<circle cx="222" cy="264" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="220" cy="260" r="15" fill="url(#tm-ball-dc)"/>
<text x="220" y="265" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">12</text>
<text class="tm-lbl" x="220" y="296" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">Inductors</text>
</a>
<a class="tm-stop" href="/electronics/resistor_types/" aria-label="13. Resistor Types, in Electronics">
<title>13. Resistor Types, in Electronics</title>
<circle cx="902" cy="174" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="900" cy="170" r="15" fill="url(#tm-ball-parts)"/>
<text x="900" y="175" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">13</text>
<text class="tm-lbl" x="924" y="175" font-size="15" fill="#5a676e" text-anchor="start" font-weight="bold">Resistor Types</text>
</a>
<a class="tm-stop" href="/electronics/diodes_and_leds/" aria-label="14. Diodes &amp; LEDs, in Electronics">
<title>14. Diodes &amp; LEDs, in Electronics</title>
<circle cx="902" cy="226" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="900" cy="222" r="15" fill="url(#tm-ball-parts)"/>
<text x="900" y="227" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">14</text>
<text class="tm-lbl" x="924" y="227" font-size="15" fill="#5a676e" text-anchor="start" font-weight="bold">Diodes &amp; LEDs</text>
</a>
<a class="tm-stop" href="/electronics/transistors/" aria-label="15. Transistors, in Electronics">
<title>15. Transistors, in Electronics</title>
<circle cx="902" cy="278" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="900" cy="274" r="15" fill="url(#tm-ball-parts)"/>
<text x="900" y="279" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">15</text>
<text class="tm-lbl" x="924" y="279" font-size="15" fill="#5a676e" text-anchor="start" font-weight="bold">Transistors</text>
</a>
<a class="tm-stop" href="/electronics/vacuum_tubes/" aria-label="16. Vacuum Tubes, in Electronics">
<title>16. Vacuum Tubes, in Electronics</title>
<circle cx="902" cy="330" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="900" cy="326" r="15" fill="url(#tm-ball-parts)"/>
<text x="900" y="331" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">16</text>
<text class="tm-lbl" x="924" y="331" font-size="15" fill="#5a676e" text-anchor="start" font-weight="bold">Vacuum Tubes</text>
</a>
<a class="tm-stop" href="/electronics/batteries/" aria-label="17. Batteries, in Electronics">
<title>17. Batteries, in Electronics</title>
<circle cx="902" cy="382" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="900" cy="378" r="15" fill="url(#tm-ball-parts)"/>
<text x="900" y="383" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">17</text>
<text class="tm-lbl" x="924" y="383" font-size="15" fill="#5a676e" text-anchor="start" font-weight="bold">Batteries</text>
</a>
<a class="tm-stop" href="/electronics/voltage_regulators/" aria-label="18. Regulators, in Electronics">
<title>18. Regulators, in Electronics</title>
<circle cx="902" cy="434" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="900" cy="430" r="15" fill="url(#tm-ball-parts)"/>
<text x="900" y="435" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="bold">18</text>
<text class="tm-lbl" x="924" y="435" font-size="15" fill="#5a676e" text-anchor="start" font-weight="bold">Regulators</text>
</a>
<a class="tm-stop" href="/radio/antennas_and_feedlines/" aria-label="Antennas &amp; Feedlines, in Radio">
<title>Antennas &amp; Feedlines, in Radio</title>
<circle cx="612" cy="584" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="610" cy="580" r="15" fill="url(#tm-ball-radio)"/>
<text class="tm-lbl" x="610" y="616" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">Antennas &amp;</text>
<text class="tm-lbl" x="610" y="634" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">Feedlines</text>
</a>
<a class="tm-stop" href="/radio/propagation/" aria-label="Propagation, in Radio">
<title>Propagation, in Radio</title>
<circle cx="722" cy="584" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="720" cy="580" r="15" fill="url(#tm-ball-radio)"/>
<text class="tm-lbl" x="720" y="616" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">Propagation</text>
</a>
<a class="tm-stop" href="/radio/on_the_air/" aria-label="On the Air, in Radio">
<title>On the Air, in Radio</title>
<circle cx="832" cy="584" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="830" cy="580" r="15" fill="url(#tm-ball-radio)"/>
<text class="tm-lbl" x="830" y="616" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">On the Air</text>
</a>
<a class="tm-stop" href="/radio/station_and_safety/" aria-label="Station &amp; Safety, in Radio">
<title>Station &amp; Safety, in Radio</title>
<circle cx="937" cy="584" r="15" fill="#000000" fill-opacity="0.4"/>
<circle class="tm-ring" cx="935" cy="580" r="15" fill="url(#tm-ball-radio)"/>
<text class="tm-lbl" x="935" y="616" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">Station &amp;</text>
<text class="tm-lbl" x="935" y="634" font-size="15" fill="#5a676e" text-anchor="middle" font-weight="bold">Safety</text>
</a>
<text x="40.0" y="520.0" font-size="13" fill="#5a676e" text-anchor="start" font-weight="bold">Electronics</text>
<line x1="40" y1="537" x2="74" y2="537" stroke="#f59e0b" stroke-width="8" stroke-linecap="round"/>
<text x="86.0" y="542.0" font-size="13" fill="#5a676e" text-anchor="start" font-weight="normal">Circuit Foundations line</text>
<line x1="40" y1="559" x2="74" y2="559" stroke="#48bb78" stroke-width="8" stroke-linecap="round"/>
<text x="86.0" y="564.0" font-size="13" fill="#5a676e" text-anchor="start" font-weight="normal">Components and Power line</text>
<text x="40.0" y="592.0" font-size="13" fill="#5a676e" text-anchor="start" font-weight="bold">Radio</text>
<line x1="40" y1="609" x2="74" y2="609" stroke="#4299e1" stroke-width="8" stroke-linecap="round"/>
<text x="86.0" y="614.0" font-size="13" fill="#5a676e" text-anchor="start" font-weight="normal">Radio line</text>
</svg>
<figcaption>Two lines in Electronics meet at Radio Fundamentals, where Radio's line begins. Every filled stop is a link, and the numbers match the table below.</figcaption>
</figure>

## The Foundations, in Order

Each article stands on its own, but they're written to be read in this order, the same one the Electronics section uses: its Circuit Foundations articles, then Components, then Power. The last column gives the Basic Qualification exam topics each one covers, by their question-bank number (the B-005-002 questions, for example, are about conductors, insulators, and current).

| # | Read | Why it matters for radio | Exam topics |
|---|---|---|---|
| 1 | [Conductors, Insulators, and Semiconductors](/electronics/conductors_and_insulators/) | why antennas are copper and their insulators are ceramic | B-005-002 |
| 2 | [Metric Prefixes and Units](/electronics/metric_prefixes/) | every frequency is in kilo-, mega-, or gigahertz; every capacitor in micro- to picofarads | B-005-001 |
| 3 | [Voltage](/electronics/voltage/) | the push behind every signal, and what electromotive force (EMF) means | B-005-002, B-005-013 |
| 4 | [Current](/electronics/current/) | what flows in an antenna, and why current is what hurts | B-005-002, B-005-013 |
| 5 | [Resistance and Conductance](/electronics/resistance/) | feedline loss starts here, and the exam asks about conductance | B-005-002 |
| 6 | [Ohm's Law and Power](/electronics/ohms_law/) | transmitter power, dummy loads, and the power-law questions | B-005-003, B-005-004, B-005-006 |
| 7 | [Open Circuits, Short Circuits, and Fuses](/electronics/open_short_fuses/) | why a radio's power cord is fused, and what a blown fuse is telling you | B-005-003, B-003-019 |
| 8 | [AC vs DC](/electronics/ac_dc/) | frequency, hertz, sine waves, and RMS: the language of every radio signal | B-005-007 |
| 9 | [Magnetism and Electromagnetism](/electronics/magnetism/) | coils, transformers, and the fields that become radio waves | B-005-011 |
| 10 | [Series and Parallel Circuits](/electronics/series_and_parallel/) | combining resistors, and how a supply shares out its voltage | B-005-005 |
| 11 | [Capacitors](/electronics/capacitors/) | stored charge, the RC time constant, and why a capacitor passes AC but blocks DC: half of every tuned circuit | B-005-009 |
| 12 | [Inductors](/electronics/inductors/) | coils, what sets their inductance, chokes, and the other half of every tuned circuit | B-005-009 |
| 13 | [Resistor Types](/electronics/resistor_types/) | colour codes, tolerance, temperature coefficient, and non-inductive loads | B-004-006 |
| 14 | [Diodes and LEDs](/electronics/diodes_and_leds/) | reverse-polarity protection on a radio's power lead, rectification, Zeners, and detection | B-004-002 |
| 15 | [Transistors](/electronics/transistors/) | bipolar and field-effect transistors as switches and amplifiers: gain, distortion, and oscillation | B-004-001, B-004-003, B-004-004 |
| 16 | [Vacuum Tubes](/electronics/vacuum_tubes/) | cathode, grid, and plate; why a triode resembles a FET, and why high-power amplifiers still use tubes | B-004-005 |
| 17 | [Cells and Batteries](/electronics/batteries/) | powering a handheld or a portable station, and battery safety | B-003-016 |
| 18 | [Voltage Regulators](/electronics/voltage_regulators/) | the four stages of a linear power supply, why the regulator needs a heat sink, and linear versus switching supplies (and their noise) | B-003-008, B-003-017 |

Two more are useful whenever you're ready: [How to Read a Schematic](/electronics/reading_schematics/), since radio circuits are drawn the same way, and [Resistor Colour Codes](/electronics/resistor_color_codes/), for the exam's colour-band questions (also B-004-006); in the Electronics section it comes just before Resistor Types.

If you'd rather see the whole picture on one page before diving in, [What Is Electricity?](/electronics/what_is_electricity/) is a short overview of the first six.

## What Comes Next, and What's Still Being Written

After the last stop on the map, the radio line takes over at **[Radio Fundamentals](/radio/radio_fundamentals/)**. Its first article, **[What Is a Radio Wave?](/radio/what_is_a_radio_wave/)**, picks up where AC vs DC leaves off, with wavelength, the radio spectrum, phase, and harmonics (B-005-007). From there the topics above run in order.

Two more pages are worth knowing about from the start:

- **[The Amateur's Code](/radio/amateurs_code/):** the two short codes of conduct every operator is expected to follow.
- **[The ISED Basic Qualification Anki deck](/radio/tools/ised_basic_anki_deck/):** all 984 exam questions as flashcards, organized by syllabus section. Drill each section's cards after reading its articles, not before.

The last topic, **Digital Modes & SDR**, starts on the exam with [Digital Modes](/radio/digital_modes/) and goes past it with [Software-Defined Radio](/radio/software_defined_radio/).

## Further Reading

- [RIC-3: Information on the Amateur Radio Service — ISED](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/licences-and-certificates/radiocom-information-circulars-ric/ric-3-information-amateur-radio-service) — the Basic Qualification syllabus and how the exam is built
- [Electronics](/electronics/) — the whole section, including microcontroller projects beyond what radio needs
