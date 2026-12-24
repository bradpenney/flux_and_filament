---
title: "Voltage: Energy per Charge, Between Two Points"
source: src/content/electronics/voltage.md
---

Flux and Filament. Electronics, Circuit Foundations. Article four: Voltage. Energy per Charge, Between Two Points.

[pause 1]

Birds perch on power lines carrying thousands of volts, and fly away unharmed. A nine volt battery touched to the tongue gives a sharp tingle. Thousands of volts do nothing to the bird, and nine volts is enough to feel.

The puzzle dissolves once voltage is understood as two ideas working together.

First, voltage is energy per unit of charge. It says how hard each bit of charge is pushed, not how much charge there is.

Second, voltage only exists between two points. There's no such thing as the voltage of a wire: only the voltage of one point compared with another.

The bird has both feet on the same wire, so between its feet there's no difference at all. The tongue bridges the two terminals of the battery, a nine volt difference, with nothing but wet skin in between. This article builds both ideas from the ground up, then puts them to work on batteries, sources, the scale of real-world voltages, and how to measure one.

## Charge: what voltage pushes on.

Voltage is a push, so the first question is what it pushes on.

A metal is full of free electrons, each carrying a tiny negative electric charge. A single electron's charge is far too small to count with, so charge is measured in coulombs. One coulomb is the charge of about six point two four billion billion electrons: six point two four times ten to the eighteenth.

Charge is the stuff that flows in a circuit; voltage is how hard it gets pushed. Keeping those two apart is most of the work of understanding electricity.

## Idea one: energy per charge.

With charge measured in coulombs, voltage gets a precise meaning: it's the energy each coulomb gains or loses between two points. One volt means one joule of energy per coulomb of charge. A nine volt battery gives every coulomb that passes through it nine joules of energy, which the coulomb then gives up as it travels around the circuit.

Height is the best physical picture of this. Lift a ball onto a shelf, and it gains energy. Let it roll down a ramp, and it gives that energy back, spinning a paddle wheel, or warming the ramp on the way. A battery works as a lift for charge. Each coulomb that goes through it rises to a "height" of nine joules, then rolls down through the circuit, handing that energy to whatever it passes through. An L E D turns it into light, a resistor into heat, a motor into motion. The battery lifts; the circuit lets each coulomb back down. The height of the drop is the voltage.

## Voltage is not energy stored.

The height picture also shows what voltage is not. A shelf's height says how much energy each ball gains, not how many balls are waiting to be lifted. In the same way, a battery's voltage says how much energy each coulomb gets, not how much charge the battery can deliver before it's flat. That second number is the battery's capacity, usually printed in milliamp-hours.

An alkaline double A cell shows the difference with real numbers. Energizer's datasheet for its E ninety-one double A lists a nominal one and a half volts, and about two thousand five hundred milliamp-hours at a moderate hundred milliamp drain.

The charge delivered: two thousand five hundred milliamp-hours is two point five amp-hours, and an amp-hour is three thousand six hundred coulombs, so the cell delivers about nine thousand coulombs.

The energy per coulomb: the voltage sags from about one and a half volts toward the zero point eight volt cutoff as the cell drains, averaging roughly one point two five volts. So each coulomb carries about one point two five joules.

And the total energy: nine thousand coulombs times one point two five joules is about eleven thousand joules. That's enough to lift a one kilogram bag of sugar more than a kilometre straight up.

Voltage and capacity answer different questions: how hard each coulomb is pushed, and how many coulombs there are to push.

## Cells in series add their voltages.

A single chemical cell produces a voltage fixed by its chemistry: about one and a half volts for an alkaline cell, about two point one for a lead-acid cell. Higher voltages come from stacking cells end to end, in series, so each coulomb is lifted by one cell after another, and the lifts add up.

A nine volt battery is exactly this. Its standard designation from the International Electrotechnical Commission, six L R sixty-one, means six alkaline cells stacked inside one case: six times one and a half is nine volts. A car battery is the same idea with six lead-acid cells: about twelve point six volts when fully charged. Each cell adds its own lift.

## Idea two: always between two points.

Energy per coulomb only means something once two places are named: where the coulomb starts, and where it ends. That's the second idea, and it's the one that explains the bird.

A voltmeter always has two probes for this reason. Touch both to the same wire, and it reads zero, even if that wire is live, because there's no difference in energy per coulomb between two points on one wire. Touch one probe to the wire, and the other to ground, the earth connection that a building's wiring treats as zero volts, and the full difference appears: a hundred and twenty volts, on a household line.

That's the opening puzzle solved. The bird's two feet sit at the same voltage, so no current flows through it, however high the line's voltage is above the ground. A person on a ladder who touches the same wire is a different story. One hand on the wire, feet connected to the earth, and the full difference is across their body.

## Ground: a chosen zero.

Every voltage needs a reference point, and in a circuit, that point is called ground. Ground is defined as zero volts, and every other voltage in the circuit is measured from it. When a datasheet says a pin sits at five volts, it means five volts above that circuit's ground.

Altitude works the same way. A hilltop might be three hundred metres above sea level, and a valley a hundred metres above sea level. Measure from the valley floor instead, and the hilltop is at two hundred metres, and the valley at zero. The numbers change with the reference; the two hundred metre difference between them never does. Choose a different zero, and every number changes, but the differences don't. Ground is the zero a circuit chooses.

## Every component takes its share.

Back to the coulomb rolling down from the battery. If it starts nine joules up, and ends at zero, then the energy it gives up along the way has to total exactly nine joules, split between everything it passes through. Each component's share is its voltage drop, and the drops around a loop always add up to the source voltage. Series and Parallel Circuits puts numbers on how that split works.

## Other names for voltage.

Voltage goes by several names, and each emphasizes a different side of the same quantity.

Potential difference is the formal name, and the most literal: a difference in electrical potential, energy per coulomb, between two points. Every voltage is a potential difference, including the drop across each component.

Electromotive force, E M F, is the voltage a source produces by separating charge: a battery, a generator, a solar cell. A battery's E M F is what it produces with nothing connected; Cells and Batteries shows how its voltage sags once current flows. Despite the name, E M F isn't a force in the physics sense. It's a voltage, measured in volts, and the name is a leftover from the eighteen hundreds. Older textbooks, and the Canadian amateur radio exam, write it with the letter E, which is why Ohm's Law also appears as E equals I times R.

And electrical pressure is an informal analogy, rather than a technical term. Water pressure pushes water through a pipe, and voltage pushes charge through a circuit. Like voltage, what moves the water is a difference in pressure between two points: water flows from high pressure to low. The analogy has limits, but it's a good first picture.

## Where voltage comes from.

So far, a battery has done all the lifting. Any process that pushes charges apart, piling up extra electrons in one place and leaving a shortage in another, creates a voltage between the two places. The common sources differ only in what does the pushing. Six ways to separate charge, and all of them make the same kind of voltage.

Chemistry, in batteries. A chemical reaction moves electrons from one material to another. The voltage per cell is set by which chemicals are used, which is why every alkaline cell is about one and a half volts, regardless of its size.

Light, in solar cells. Light knocks electrons free in a silicon junction, which sweeps them to one side. A single silicon cell gives about zero point six volts, so a solar panel strings dozens of them in series.

Magnetism, in generators. Moving a magnet past a coil of wire pushes the coil's electrons along. Spin it faster, or add more turns, and the voltage rises. Most of the electricity in the grid comes from this.

Heat, in thermocouples. Joining two different metals and heating the junction produces a small voltage, a few thousandths of a volt, that rises with temperature.

Pressure, or piezoelectricity. Squeezing certain crystals, such as quartz and some ceramics, pushes their charge toward opposite faces. A barbecue lighter's click snaps a hammer onto a crystal, and gets a spark of thousands of volts. The same effect, run backwards, makes a piezo buzzer beep.

And friction, or static. Rubbing two materials together scrapes electrons off one and onto the other. The voltage can reach thousands of volts, but the amount of charge is tiny.

## From fractions of a volt to lightning.

With the sources in mind, the voltages in everyday life span an enormous range, from a fraction of a volt to hundreds of millions.

A silicon solar cell: about zero point six volts per cell.

An alkaline double A cell: one and a half volts, set by its chemistry.

A U S B port, and Arduino logic: five volts. The three point three volt rail on many boards is the other common level.

A nine volt battery: nine volts, from six cells.

A car battery: about twelve point six volts, from six lead-acid cells, fully charged.

A Canadian wall outlet: a hundred and twenty volts, alternating current, and lethal.

A Hydro-Québec transmission line: seven hundred and thirty-five thousand volts. The world's first seven hundred and thirty-five kilovolt line opened in Québec in nineteen sixty-five.

And lightning: about three hundred million volts, the US National Oceanic and Atmospheric Administration's figure for a typical bolt.

Hobby circuits live at the very bottom of that range.

## Measuring voltage.

Every number above was, at some point, read off a meter. Measuring voltage is the most common thing a multimeter does, and both ideas from this article explain how it's done.

Because voltage is a difference between two points, the meter's two probes go on the two points being compared. To measure the voltage across a component, the probes touch either side of that component, with the meter sitting alongside it, in parallel, not inserted into the circuit's path. A multimeter set to measure voltage has a very high internal resistance, typically around ten megohms, so almost no current flows through it, and it barely disturbs the circuit it's measuring.

Take a nine volt battery, a three hundred and thirty ohm resistor, and an L E D, in a loop, with the voltmeter across the resistor. The meter reads about seven volts, not nine. A red L E D takes about two volts of the battery's nine, and the resistor takes the rest. The voltage drops around the loop add up to the source, exactly as the rolling-coulomb picture predicts.

Measuring voltage is one of the safe operations at hobby voltages.

Safe: measuring voltage across a component or a battery, with the meter set to D C volts. The meter's high resistance means nothing in the circuit changes.

Caution, because it can damage the meter: measuring with the red lead still in the current jack. Whatever the dial says, the meter is then close to a short circuit. Always check where the leads are plugged in before the probes touch anything.

And danger: measuring mains voltage. That needs a meter and leads rated for it, measurement category two or higher, and training. Leave it alone.

## Safety: voltage pushes, current hurts.

The two ideas also explain how electricity injures people. Voltage is the push; what does the damage is current, the charge actually forced through the body.

A static shock off a doorknob can be thousands of volts. A spark that jumps a few millimetres of air needs several thousand, since dry air breaks down at about three thousand volts per millimetre. Yet it's harmless. There's so little charge behind it that the current lasts a tiny fraction of a second. A wall outlet is only a hundred and twenty volts, but it's backed by the grid. It can keep pushing current through skin for as long as the contact lasts, which is what stops hearts.

Mains voltage can kill. A Canadian outlet supplies a hundred and twenty volts AC, and some appliances use two hundred and forty. Both can drive a lethal current through the body. Never open mains-powered equipment, never connect mains to a breadboard, and never assume a wire is dead because a switch is off. Every project in this section runs at low voltage, from batteries, U S B, or a bench power supply.

Low voltage is not the same as harmless, either. A twelve volt car battery can't push a dangerous current through dry skin, but it can deliver hundreds of amps through a dropped wrench that bridges its terminals. That gets the wrench red-hot in seconds, and can make the battery explode.

## Practice.

Six quick questions. Try each one before the answer.

Question one. A twelve volt battery pushes three coulombs of charge through a lamp. How much energy does the lamp receive?

[pause 4]

Each coulomb gives up twelve joules, since twelve volts means twelve joules per coulomb. Three coulombs times twelve volts is thirty-six joules.

Question two. A double A cell and a much larger D cell are both one and a half volt alkaline cells. What's the same about them, and what's different?

[pause 5]

The voltage is the same, because it's set by the chemistry: every coulomb gets one and a half joules from either cell. The capacity is different. The D cell holds far more chemical material, so it can push many more coulombs before it's flat. Same push, more charge to push.

Question three. How many one and a half volt cells in series make a six volt battery? And how many lead-acid cells, at about two point one volts each, make a twenty-four volt truck battery system?

[pause 6]

Six divided by one and a half is four alkaline cells. For lead-acid, twenty-four divided by two point one is about eleven point four, so the nearest whole number is twelve cells, which gives about twenty-five volts fully charged. That's how the twenty-four volt systems in buses and military vehicles are built: two twelve volt batteries in series.

Question four. A circuit has points at nine volts, five volts, and zero volts, ground. If you measured everything from the five volt point instead, what would each point read? And what's the voltage between the nine volt point and ground in both cases?

[pause 7]

Measured from the five volt point: the nine volt point reads plus four, the five volt point reads zero, and ground reads minus five. The difference between the top point and ground is nine volts either way: four, minus minus five, is nine. Changing the reference changes every reading, never the differences.

Question five. Lineworkers sometimes work on live high-voltage lines from insulated buckets, wearing special suits that put their whole body at the line's voltage. Using this article's second idea, explain why that can be safe.

[pause 6]

Voltage only drives current between two points at different voltages. If the worker's whole body is at the same voltage as the line, there's no difference across them, so no current flows through them: the same reason the bird is safe. The danger would come from touching something at a different voltage at the same time, such as a grounded pole, which is what the insulated bucket prevents.

Question six. A nine volt battery drives a resistor and an L E D, with seven volts across the resistor and two across the L E D. Which of these three voltages is an E M F?

[pause 5]

Only the battery's nine volts: it's the voltage the source produces by separating charge. The seven volts and two volts are potential differences, the shares of that energy each coulomb gives up in the resistor and the L E D. All three are measured in volts, and all three are potential differences; only the source's is also an E M F.

## Quick recap.

Voltage is energy per charge. One volt is one joule per coulomb. It says how hard each coulomb is pushed, not how many there are.

It's always between two points. A single point has no voltage on its own, and ground is the chosen zero every other voltage is measured from.

Voltage is not capacity. Capacity, in milliamp-hours, is how much charge a battery can deliver. Same voltage, different capacity: a double A and a D cell.

Cells in series add. A nine volt battery is six one and a half volt cells; a car battery is six two point one volt cells.

There are many ways to separate charge: chemistry, light, magnetism, heat, pressure, and friction all make a voltage.

And measure it in parallel, with the probes on either side of the component. The meter barely disturbs the circuit.

[pause 1]

Voltage is the push; what moves when it pushes is current. Next comes Current, which counts that charge per second, shows why it's never used up, and explains why it, not voltage, is what hurts.

That's the end of Voltage.
