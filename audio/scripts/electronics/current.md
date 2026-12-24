---
title: "Current: Charge per Second, Never Used Up"
source: src/content/electronics/current.md
---

Flux and Filament. Electronics, Circuit Foundations. Article five: Current. Charge per Second, Never Used Up.

[pause 1]

Put a meter in the wire just before an L E D, and another just after it, and the two readings match to the last digit: twenty-one point two milliamps going in, twenty-one point two milliamps coming out. Yet the L E D is glowing, and the battery feeding it is slowly going flat. Something is being used up, and it isn't current.

Two ideas explain what's going on.

First, current is a rate. It counts how much charge passes one point each second, the way a turnstile counts people.

Second, current is never used up. Every bit of charge that leaves the battery comes back to it. What the L E D takes is energy, which is the job voltage describes.

This article builds both ideas, then uses them on junctions, direction, real-world currents, measuring current, and why current is what does the damage in a shock.

## Idea one: current is a rate.

Voltage measured charge in coulombs, and called voltage the push on it. Current asks a different question: how much of that charge is moving past a given point?

Picture standing beside a wire, and counting the charge that passes one spot, like a turnstile counting people into a stadium. Count for one second, and the total is the current.

One ampere, or amp, is a current of one coulomb of charge passing a point every second. A milliamp is a thousandth of that, zero point oh oh one amps: the unit most hobby circuits work in.

In formulas, current is written I, a letter that comes from the French, intensité du courant, "current intensity". André-Marie Ampère, the physicist the unit is named after, used it in eighteen twenty, and it stuck. So in V equals I times R, the I is the current.

A single L E D drawing twenty milliamps has zero point oh two oh coulombs passing through it every second. Since one coulomb is about six point two four times ten to the eighteenth electrons, that's about a hundred and twenty-five thousand million million electrons per second, through a component smaller than a fingernail.

A rate this high doesn't mean the electrons are fast. Each one drifts along at a fraction of a millimetre per second. The enormous count comes from how many of them there are, side by side across the wire.

## Capacity is current times time.

Because current is charge per second, a current running for a while adds up to a total amount of charge. That total is what a battery's capacity rating measures. "Milliamp-hours" means milliamps multiplied by hours.

The Energizer double A cell from Voltage is rated at about two thousand five hundred milliamp-hours when drained at a hundred milliamps, so it should last about twenty-five hours at that current: two thousand five hundred, divided by a hundred.

The datasheet's own hundred milliamp "digital audio" test comes out close: about twenty-seven hours. It runs the cell one hour a day instead of continuously, and an alkaline cell recovers a little during each rest, so it gives slightly more than the continuous-drain figure. Drain the same cell five times harder, at five hundred milliamps, and it doesn't simply last a fifth as long. The datasheet's capacity chart shows only about one thousand five hundred milliamp-hours available at that current: about three hours. Batteries deliver less of their charge when drained fast, which is why a toy that works its batteries hard gets less out of them than a clock does.

## Idea two: current is never used up.

With current pinned down as a count, the opening puzzle can be answered. Count the charge at any point in a single loop, and the answer is always the same, because charge has nowhere else to go. It can't pile up inside a resistor, or vanish into an L E D. Every coulomb that enters a component leaves it, so the count going in equals the count coming out.

What the charge loses along the way is energy. Each coulomb leaves the battery carrying nine joules, and gives some up in the resistor, as heat, and the rest in the L E D, as light, arriving back at the battery with none left. The number of coulombs passing per second never changes; the energy each one carries drops at every component. Same number of balls passing every point: that's current. Less energy in each one after every component: that's voltage.

A hot-water heating system works the same way. A pump pushes water around a closed loop of pipe, through radiators. The same amount of water flows past every point in the loop each second; none of it is used up. What the radiators take is heat, and the water returns to the boiler cooler than it left. The water is the charge, its flow rate is the current, and its heat is the energy that voltage measures.

That's the opening puzzle solved. The two meters agree because no charge is consumed. The L E D glows because each coulomb hands it some energy on the way through, and the battery drains because its chemistry is what tops that energy back up.

## Junctions: current splits and rejoins.

Charge that can't be used up also can't be lost at a fork in the wire. When a wire splits into two branches, the current divides between them, and when the branches meet again, the currents add back up to the original. Whatever flows into a junction must flow out of it. This rule is called Kirchhoff's current law, after the physicist who stated it in eighteen forty-five.

Thirty milliamps in; twenty and ten through the two branches; thirty milliamps out. Nothing is gained or lost at a junction. How a current decides to split between branches depends on the resistance of each, which Series and Parallel Circuits works through with real components.

## Which way does current flow?

Current has a direction as well as a size, and the direction comes with a historical quirk.

When scientists in the seventeen hundreds named the two kinds of charge "positive" and "negative", nobody knew what actually moved in a wire. They assumed positive charge flowed out of the positive terminal, and around to the negative one. Every rule and formula since has been written in that direction. In eighteen ninety-seven, the electron was discovered, and it turned out to carry negative charge. That means the electrons in a wire actually drift the other way: from negative to positive.

Both descriptions give the same answers, because negative charge moving one way has exactly the same effect as positive charge moving the other. Electronics keeps the original convention, called conventional current: from plus to minus. Every schematic, formula, and datasheet in this section uses it, and so do the symbols themselves. The arrow in an L E D's symbol points the way conventional current flows through it.

## One way, or back and forth.

Current from a battery flows steadily in one direction. That's direct current, or D C. The current from a wall outlet reverses direction many times a second: in Canada, it completes sixty back-and-forth cycles every second. That's alternating current, or AC. Everything in this article applies to both, moment by moment, and AC versus D C covers how and why AC alternates.

## Currents you'll meet.

With the unit and the direction settled, real currents span an even wider range than voltages do, and the human body sits uncomfortably in the middle of it. The body figures come from the US National Institute for Occupational Safety and Health.

One milliamp: barely felt by the body.

Twenty milliamps: a typical indicator L E D.

Forty milliamps: the absolute maximum from one Arduino Uno pin, from the chip's datasheet.

Two hundred milliamps: the absolute maximum through the whole Uno chip.

Five hundred milliamps: what a U S B two point oh port supplies.

Fifteen amps: a typical household circuit breaker.

And thirty thousand amps: a typical lightning bolt, according to the US National Oceanic and Atmospheric Administration.

The gap between "an L E D" and "barely felt" is only twenty times. That's why the body's thresholds matter even at hobby scale, covered in the safety section below.

## Measuring current.

Measuring current uses the same multimeter as measuring voltage, but connected in a completely different way, and getting that difference wrong is the most common way people break their meters.

Voltage is a difference between two points, so a voltmeter sits across a component. Current is a count of charge passing through one point, so the meter has to be that point: all the current must flow through it. That means breaking the circuit, and letting the meter close the gap, in series. The meter's red lead also moves to its separate current jack, marked milliamps, or amps.

So: for voltage, the probes go across a part, with the circuit intact. For current, the circuit is broken, and the meter sits in the path.

An ammeter is built the opposite way to a voltmeter. A voltmeter has a very high resistance, so it barely disturbs the circuit. An ammeter has a very low resistance, close to a plain wire, so inserting it into the loop barely changes the current it's measuring. That low resistance is exactly what makes the classic mistake so destructive.

Safe: measuring current with the meter in series in a battery-powered circuit, after checking that the expected current is within the meter's range.

Caution, because it can damage the meter: leaving the leads in the current jack, and then touching the probes across a battery or a power supply, the way a voltmeter is used. The meter becomes a near-short across the source, a large current rushes through it, and it blows its internal fuse, or worse, if it has none. After measuring current, move the red lead back to the voltage jack straight away.

And danger: measuring current in mains circuits. Leave it alone.

## Safety: current is what hurts.

Voltage pushes, and current hurts. The body's thresholds put numbers on how little current that takes. The US National Institute for Occupational Safety and Health gives these estimates, for sixty hertz alternating current through the body.

One milliamp: barely perceptible.

Sixteen milliamps: the most an average man can grip, and still let go.

Twenty milliamps: paralysis of the breathing muscles.

A hundred milliamps: the ventricular fibrillation threshold, where the heart's rhythm breaks down.

And two amps: cardiac standstill, where the heart stops beating altogether, and internal organ damage.

Above about sixteen milliamps, the current itself clamps the hand shut on whatever it's holding, so the victim can't let go while the current keeps flowing. How much current a given voltage can push through skin depends on the body's resistance, which What Is Electricity works through for dry and wet skin.

Twenty milliamps can kill. At about twenty milliamps, that table puts paralysis of the breathing muscles, fatal if the current isn't stopped, and that's the same current as a single indicator L E D. A hundred and twenty volt outlet can easily push far more than that through the body. Never work on anything connected to mains power.

The same limits apply to the parts in a circuit, just with less drama. Components are rated for the current they can carry, and exceeding it destroys them. An Arduino Uno pin is rated at forty milliamps absolute maximum, and the whole chip at two hundred. Drawing more, by connecting a motor or a long L E D strip directly to a pin, destroys the pin or the chip. Digital Pins covers how to drive bigger loads safely.

## Practice.

Five quick questions. Try each one before the answer.

Question one. A motor draws two amps for one minute. How many coulombs of charge pass through it?

[pause 4]

Two amps means two coulombs per second, and a minute is sixty seconds. Two times sixty is a hundred and twenty coulombs.

Question two. A small project draws a steady fifty milliamps from a battery rated at one thousand two hundred milliamp-hours. Roughly how long will the battery last? And why might the real answer be a little different?

[pause 6]

One thousand two hundred, divided by fifty, is twenty-four hours. Real batteries deliver less of their rated capacity at higher currents and in the cold, and the capacity rating is measured under specific test conditions in the datasheet. A light, steady load like this one will come close; a heavy one won't.

Question three. In a single loop, a meter before a resistor reads fifteen milliamps. What does a meter right after the resistor read, and what has the resistor taken from the charge passing through it?

[pause 5]

It reads fifteen milliamps. Charge isn't used up, so the same current flows everywhere in a single loop. What the resistor takes is energy. Each coulomb leaves the resistor with less energy than it entered with, and the difference has become heat. That loss shows up as a voltage drop across the resistor, not a drop in current.

Question four. A wire carrying sixty milliamps splits into three branches. Two of them carry twenty-five and ten milliamps. What does the third carry?

[pause 4]

Everything flowing into a junction must flow out. Sixty, minus twenty-five, minus ten: twenty-five milliamps in the third branch.

Question five. Someone measures a circuit's current, then, without touching the leads, puts the probes across a nine volt battery to check its voltage. The meter goes dead. What happened?

[pause 5]

The red lead was still in the current jack, where the meter has almost no resistance. Across the battery, the meter acted like a short circuit, a large current flowed through it, and its internal fuse blew. Current is measured with the meter in the path, voltage with the meter across it, and the lead has to move between the two jacks.

## Quick recap.

Current is a rate. One amp is one coulomb per second past a point, and hobby circuits work in milliamps.

It's never used up. The same current flows everywhere in a single loop, and what components take is energy, not charge.

Junctions add up. Current in equals current out: branches split it, and rejoining adds it back.

The conventional direction is from plus to minus, a seventeen hundreds convention. Electrons actually drift from minus to plus, but every schematic uses the convention.

Measure it in series. Break the circuit, and let the meter close the gap. Move the red lead to the current jack, then back.

And current is what hurts. One milliamp is barely felt; about twenty can paralyze breathing; a hundred can stop the heart's rhythm. Respect component limits too.

[pause 1]

Voltage pushes, and current flows; the question is what decides how much flows for a given push. Next comes Resistance and Conductance: what sets a wire's resistance, why conductance is the same idea flipped, and what a resistor's tolerance promises.

That's the end of Current.
