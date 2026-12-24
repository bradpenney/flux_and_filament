---
title: "Power Budgets: Adding Up What a Project Draws"
source: src/content/electronics/power_budgets.md
---

Flux and Filament. Electronics, Power. Article three: Power Budgets. Adding Up What a Project Draws.

[pause 1]

A project that works on the bench for ten minutes can still be underpowered. The board resets when a relay clicks, the regulator is too hot to touch, or a battery meant for a month is flat in a week. Each of these is a sum that nobody did: add up what every part draws, then check the total against each thing the current passes through on its way.

That sum is a power budget, and it has three steps.

First, list every load and its current, from the datasheet or from a meter, for each supply rail.

Second, check every limit on the path. A U S B port, a fuse, a regulator's heat, and the chip itself each have a ceiling, and the lowest one wins.

And third, turn the average into run time: a battery's capacity divided by the average current, where the time spent asleep often matters more than the time awake.

The limits come from Arduino's Uno documentation, the chips' datasheets, and the U S B two point oh power rules.

## Idea one: list every load.

Start with a list of everything that draws current, and where its current comes from. A rail is one supply voltage shared by several parts, such as the Uno's five volt pin. Each rail gets its own column of numbers.

For each part, find two currents.

The typical current: what it draws doing its job. An L E D's current is set by its resistor: fourteen milliamps for a red L E D through two hundred and twenty ohms on a five volt pin.

And the peak current: the most it can draw. For most parts, it's near the typical figure. For motors, it isn't: a motor draws its stall current at start-up, and whenever it jams, many times its running current.

Datasheets give a part's own current. A whole board, with its power L E D, its U S B chip, and its regulator, rarely has a published figure, so measure it, with a meter in series with the supply. Then add.

Here's an example: an Uno on U S B, lighting four red L E Ds and switching one relay module. The board itself, an example meter reading: fifty milliamps, from the five volt rail. Four red L E Ds at fourteen milliamps each: fifty-six milliamps, from four pins, so through the chip. And a relay coil: seventy-one point four milliamps, from the five volt rail, through a transistor. The total on the rail: a hundred and seventy-seven point four milliamps.

The relay coil shows why the budget is split. Its current flows from the five volt rail through a transistor, so it counts against the rail, but never passes through the chip; the pin only supplies the transistor's small base current. The L E Ds are fed by pins, so they count against both. The same project, budgeted twice: fifty-six milliamps through the chip, against its two hundred milliamp maximum, twenty-eight percent; and a hundred and seventy-seven point four from the rail, against the five hundred of a U S B port, thirty-five percent.

A motor gets its own rail. A twelve volt motor with a four ohm winding stalls at three amps, six times everything a U S B port may supply. Its supply is sized for that peak, and only its driver's logic side joins the five volt budget.

## Idea two: check every limit on the path.

Current reaches a part through a chain, and each link has its own ceiling. On an Uno R three, the published ones are these.

A U S B two point oh port: a hundred milliamps until the device is configured, then up to five hundred.

The Uno's U S B polyfuse: it breaks the connection above five hundred milliamps.

One ATmega328P pin: twenty milliamps recommended, forty absolute maximum.

All of the ATmega328P: two hundred milliamps through its supply and ground pins, absolute maximum.

The Uno's three volt three pin: fifty milliamps.

And the Uno's five volt regulator: eight hundred milliamps, if it stays cool enough.

A polyfuse is a resettable fuse. It heats up and turns high-resistance when too much current flows, then recovers once the overload is gone. Arduino fitted this one to protect the computer's U S B port, and it's why an overloaded Uno on U S B goes dark, and then comes back.

## The regulator's limit is heat.

Powered from the barrel jack, or the V in pin, the Uno's five volts comes from an S P X eleven seventeen linear regulator. Its datasheet rates it for eight hundred milliamps, but a linear regulator turns every volt it removes into heat: the input voltage minus five, times the current. Its junction must stay at or below a hundred and twenty-five degrees, so in a twenty-five degree room, it can shed a hundred degrees divided by its junction-to-air thermal resistance.

That figure depends on the copper around the part. The datasheet measured forty-six degrees per watt on a board with plenty of copper on each side, and seventy-two with less. An Uno's regulator sits somewhere in that range, so the honest answer is a band. The higher the input voltage, the less current the regulator can give before it overheats.

At nine volts in, the regulator drops four volts. That allows about five hundred and forty-three milliamps at best, and three hundred and forty-eight at worst. At twelve volts, it drops seven: a hundred and ninety-nine to three hundred and ten milliamps. That's why Arduino recommends seven to twelve volts, and warns that above twelve, the regulator may overheat, and why a twelve volt adapter can't run much from the five volt pin. For more current at five volts, feed the loads from a separate five volt supply, or use a switching regulator, which wastes far less.

The Uno budget passes every check: fifty-six milliamps through the chip, against two hundred; and a hundred and seventy-seven point four on the rail, against the five hundred from U S B. The same project on a twelve volt adapter would be close to the regulator's lower edge, and in a closed box, above it.

## Idea three: average current sets battery life.

A battery's run time is its capacity divided by the average current. A project that wakes, measures, and sleeps doesn't draw one steady current, so the average comes from weighting each current by the time spent at it: the awake current times the awake time, plus the asleep current times the asleep time, all divided by the total time.

Take a logger that wakes for one second each minute at twenty milliamps, and compare two sleep currents. These are illustrative numbers.

Asleep at a tenth of a milliamp, the average is about zero point four three milliamps. A two thousand milliamp-hour battery lasts about four thousand six hundred and thirty hours: roughly a hundred and ninety-three days.

Asleep at ten milliamps, the average is about ten point two milliamps. The same battery lasts about a hundred and ninety-seven hours: roughly eight days.

The awake second is the same in both. The difference is what the circuit draws the other fifty-nine seconds, and on an Uno, that floor isn't set by the ATmega328P. Its datasheet gives a typical zero point one microamps in its deepest sleep at three volts, but the board's power L E D, U S B chip, and regulator are still powered while it sleeps. Measure the whole board asleep before trusting a battery estimate.

Treat the result as an upper bound. A cell's usable capacity falls as the current rises, and a regulator stops working when the battery sags below its dropout, well before the capacity is used up.

## Where you might have seen this.

The U S B socket on a phone's wall adapter is usually a dedicated charging port: a U S B port with no data, defined by the U S B Battery Charging specification. That specification lets a charging port supply up to one and a half amps, three times the five hundred milliamps of a configured U S B two point oh port on a computer. And a bench supply's current limit is a budget enforced by the supply itself.

## Safety: size for the peak, fuse the battery.

A budget built on typical currents can still be overloaded by a peak. Size wires, connectors, and supplies for the worst case: a motor's stall current, every L E D lit at once. A part run over its limit gets hot before it fails, and a linear regulator near its limit can be hot enough to burn a finger.

A battery has no current limit of its own beyond its internal resistance, so a short across a large one can melt wire. Put the fuse as close to the source as possible, in the positive lead, rated so the normal current is no more than about seventy-five percent of its rating; the budget gives that current. And treat lithium cells with the care Cells and Batteries describes.

## Practice.

Four questions on budgets, limits, and run time. Try each one before the answer.

Question one. An Uno on U S B measures forty-five milliamps on its own. It drives two relay modules, with seventy-one point four milliamp coils, through transistors, and six red L E Ds at fourteen milliamps each, from pins. What does the five volt rail supply, and what passes through the chip?

[pause 7]

The rail: forty-five, plus two times seventy-one point four, plus six times fourteen. That's forty-five plus a hundred and forty-two point eight plus eighty-four: two hundred and seventy-one point eight milliamps, inside U S B's five hundred. Through the chip: only the L E Ds, eighty-four milliamps, inside its two hundred milliamp maximum, and fourteen per pin is inside the twenty milliamp recommendation.

Question two. A sensor module needs three point three volts, and draws eighty milliamps while it transmits. Can it run from the Uno's three volt three pin?

[pause 4]

No. Arduino rates that pin for fifty milliamps, and eighty is over it. Give the module its own three point three volt regulator, fed from the five volt rail, and add its current to the five volt budget.

Question three. A project needs three hundred and fifty milliamps at five volts. Can the Uno's regulator supply it from a twelve volt adapter? From nine volts?

[pause 6]

At twelve volts: seven times zero point three five, two point four five watts, over even the best case of two point one seven, so no. At nine volts: four times zero point three five, one point four watts, a hair over the one point three nine watts of the little-copper case, and well under the best case. It's marginal, and in a warm enclosure, it fails. Use a separate five volt supply for the loads.

Question four. A logger draws thirty milliamps for two seconds every five minutes, and half a milliamp the rest of the time. How long does a two thousand milliamp-hour battery last, at best?

[pause 7]

One cycle is three hundred seconds. Thirty times two, plus half a milliamp times two hundred and ninety-eight, is sixty plus a hundred and forty-nine; over three hundred, that's about zero point seven milliamps on average. Two thousand over zero point seven is about two thousand eight hundred and seventy hours: about a hundred and twenty days, as an upper bound. Most of the average is the sleep current: a hundred and forty-nine of the two hundred and nine milliamp-seconds in each cycle.

## Quick recap.

A power budget: every load's current, per rail, checked against every limit on its path. The lowest limit wins.

Typical and peak: budget the typical for heat and run time; size wires, supplies, and fuses for the peak, such as a motor's stall.

Chip versus rail: pin-fed loads count against the chip, forty milliamps a pin and two hundred in total. Transistor-fed loads count only against the rail.

U S B: a hundred milliamps until configured, then five hundred on U S B two point oh. The Uno's polyfuse breaks above five hundred.

The Uno's three volt three pin: fifty milliamps.

A linear regulator's heat is the input minus the output voltage, times the current. The Uno's regulator gives about two hundred to three hundred and ten milliamps at twelve volts in, and three hundred and fifty to five hundred and forty at nine, in a twenty-five degree room.

And run time: capacity over average current, an upper bound. In a mostly-sleeping project, the sleep current dominates.

[pause 1]

That completes Power, the last topic in Electronics. The section's tools shelf follows, starting with Breadboards: Prototype Circuits Without Soldering.

That's the end of Power Budgets.
