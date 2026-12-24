---
title: What Is Electricity? Voltage, Current, and Resistance
source: src/content/electronics/what_is_electricity.md
---

Flux and Filament. Electronics, Circuit Foundations. Article two: What Is Electricity? Voltage, Current, and Resistance.

[pause 1]

This is the big picture of Circuit Foundations, on one page. Each section is a short summary of an idea that has a full article of its own.

Pick up any U S B charger, and read the label. It says something like "five volts, two amps." Two numbers, and between them they describe almost everything electricity does. The five volts is how hard the charger pushes, and the two amps is how much charge it can deliver. Add the third idea, resistance, what stands in the way, and you have the whole foundation of electronics.

Every circuit is a loop. A source pushes, resistance limits, the load, the lamp, motor, or other part the circuit exists for, does the work, and the current returns.

## Voltage: the force.

The five volts on the charger is there whether anything is plugged in or not. It's the push, waiting to drive charge around a circuit.

Voltage is the energy given to each unit of charge, measured between two points. One volt is one joule of energy per coulomb of charge. A joule is the standard unit of energy, about what it takes to lift an apple one metre. And a coulomb is a fixed, very large count of electrons: about six point two four times ten to the eighteenth. The unit is the volt.

Voltage also goes by potential difference; by electromotive force, E M F, for the voltage a source produces; and, informally, by electrical pressure. Two ideas matter most. Voltage is energy per charge, so a one and a half volt cell gives each bit of charge the same push, whether it's a tiny triple A or a big D cell. And voltage only exists between two points. Every circuit picks a reference, called ground, at zero volts, and measures everything else from it. A double A cell is one and a half volts, U S B is five, a car battery about twelve point six, and a Canadian wall outlet a hundred and twenty.

The full Voltage article explains why a bird on a power line is safe, what's inside a battery's voltage, and how to measure it.

## Current: what actually flows.

Plug something into the charger, and current flows. The two amps on the label is the most the charger can supply. A phone takes only what it needs: perhaps one and a half amps when it's flat, and a few hundred milliamps when it's nearly full.

Current is the rate at which charge flows past a point. One ampere is one coulomb per second. The unit is the ampere, or the milliampere for small currents. An L E D typically draws about twenty milliamps.

Current is never used up: the same current flows all the way around a loop. What the components take from it is energy, which is the job voltage describes.

The full Current article shows why two meters on either side of an L E D read the same, which way current really flows, and why current is what hurts.

## Resistance: what limits the flow.

So what decides how much current actually flows? The resistance of whatever is connected.

Resistance is how strongly something opposes current. One ohm lets one volt push one amp. The unit is the ohm.

Resistance comes from electrons colliding with the atoms in a material, and it depends on the material, its length, its thickness, and its temperature. A copper wire is close to zero ohms; hobby resistors run from about a hundred ohms to ten kilohms; and an open circuit, a break in the path, is effectively infinite. The flip side, conductance, measures how easily current flows instead.

Conductors, Insulators, and Semiconductors explains why copper conducts at all, and Resistance and Conductance covers wire gauges, tolerance, and why a long extension cord gets warm.

## Ohm's Law: how they connect.

Voltage, current, and resistance are locked together by one equation. Voltage, V, equals current, I, times resistance, R. The I comes from the French, intensité du courant.

Know any two, and the third follows. A nine volt battery across a four hundred and seventy ohm resistor drives nine divided by four seventy: about nineteen milliamps. It also explains the charger label. The two amps is a ceiling, and the device's own resistance decides how much of it actually flows.

Ohm's Law and Power works through all three forms, sizes an L E D resistor properly, and shows where the law stops holding. A cold light bulb reads ten ohms on a meter, but a hundred and forty-four ohms when lit.

## Power: the rate of energy delivery.

Voltage, current, and resistance describe the state of a circuit. Power describes what it's doing: how fast it turns electrical energy into heat, light, or motion.

Power is the rate of energy delivery. One watt is one joule per second. For any part, power is voltage times current. The unit is the watt.

The charger: five volts times two amps is ten watts, which is what "ten watt charger" means on the box. Energy that isn't doing useful work becomes heat, which is why every component carries a power rating, and why exceeding it burns parts.

Ohm's Law and Power covers power ratings, why power lines run at seven hundred and thirty-five thousand volts, and the kilowatt-hour.

## Safety: where the numbers matter.

The same three quantities explain how electricity injures people. Voltage pushes, but current is what does the damage, and how much current a given voltage can push through someone depends on the resistance of their skin.

Mains voltage is lethal. A Canadian wall outlet supplies a hundred and twenty volts AC, alternating current, which reverses direction sixty times a second, and some appliances use two hundred and forty. The US National Institute for Occupational Safety and Health notes that about twenty milliamps through the body can paralyze the breathing muscles, which is fatal if the current isn't stopped. Circuit breakers protect the wiring, not people. They don't trip until far more current flows than it takes to stop a heart. Never connect mains voltage to a breadboard. Use batteries, U S B, or a bench power supply for all prototyping.

Body resistance is the key variable. The same institute puts dry skin at around a hundred thousand ohms, and wet skin as low as a thousand. Run both through Ohm's Law at a hundred and twenty volts. Dry: a hundred and twenty divided by a hundred thousand is one point two milliamps, barely perceptible. Wet: a hundred and twenty divided by a thousand is a hundred and twenty milliamps, above the hundred milliamp threshold for heart fibrillation.

Same wire, same voltage, a hundred times the current. The path matters too. Current across the chest is what stops a heart, which is why electricians keep one hand away from live work. The three point three, five, and nine volts used throughout this section can't push a dangerous current through skin. The habits that matter are checking wiring before powering up, and leaving mains strictly alone.

## Practice.

Two quick questions. Try each one before the answer.

Question one. A laptop charger is labelled: output, twenty volts, three point two five amps. What's the most power it can deliver, and what does each number mean?

[pause 5]

Power is voltage times current: twenty times three point two five is sixty-five watts. The twenty volts is the push the charger supplies; the three point two five amps is the most current it can deliver. The laptop draws what it needs up to that limit, and together they give the "sixty-five watts" printed on the box.

Question two. A lithium cell, the kind in a phone or power bank, is three point seven volts. Shorted through a wire of zero point oh five ohms, roughly how much current flows? And why is that so much more dangerous than shorting an alkaline double A cell?

[pause 6]

Ignoring the cell's own internal resistance, which in a lithium cell is very small, the current is three point seven divided by zero point oh five: seventy-four amps. An alkaline double A's own internal resistance, a hundred and fifty to three hundred milliohms, from Energizer's datasheet, limits its short to roughly five to ten amps. A lithium cell can deliver many times that, and all of that energy becomes heat inside the cell in seconds, enough to start the reaction that makes lithium cells vent flame. That's why shorted or punctured lithium batteries catch fire, and why Cells and Batteries treats them with extra care.

Each of the full articles ends with its own set of practice problems.

## Quick recap.

V, voltage: the push. Energy per coulomb, in volts. Always measured between two points.

I, current: the flow. Coulombs per second, in amperes. Never used up around a loop.

R, resistance: what limits the flow, in ohms. Set by material, length, thickness, and temperature.

And P, power: the rate of energy delivery, in watts. Power is voltage times current, and voltage equals current times resistance ties the rest together.

[pause 1]

The deep dives start with the units themselves. Next comes Metric Prefixes and Units, which makes milliamps, kilohms, and megahertz second nature, and then Voltage begins the full Circuit Foundations path.

That's the end of What Is Electricity?
