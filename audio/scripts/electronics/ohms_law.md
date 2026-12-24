---
title: "Ohm's Law and Power: Where It Holds, Where It Doesn't"
source: src/content/electronics/ohms_law.md
---

Flux and Filament. Electronics, Circuit Foundations. Article seven: Ohm's Law and Power. Where It Holds, Where It Doesn't.

[pause 1]

A hundred watt incandescent bulb is rated for a hundred and twenty volts. Working back from those two numbers gives the filament's resistance: a hundred and forty-four ohms. Yet put a multimeter across the same bulb, cold on the bench, and it reads about ten ohms: nearly fifteen times less. The meter isn't broken, and neither is the bulb.

Two ideas sort it out.

First, Ohm's Law says current follows voltage in a straight line, but only for parts whose resistance stays constant. A glowing filament isn't one of them, and neither is an L E D.

Second, power is voltage times current. It's the rate at which energy is delivered, and combined with Ohm's Law, it says how hot a resistor runs, why wires are sized the way they are, and why power lines run at hundreds of thousands of volts.

The bulb gets solved in the first half, and its numbers come back in the second.

## Idea one: current in proportion to voltage.

In eighteen twenty-seven, the German physicist Georg Ohm published the result of careful experiments on wires. Double the voltage across a wire, and the current through it doubles; triple it, and the current triples. The current is proportional to the voltage, and the constant linking them is the wire's resistance. The English scientist Henry Cavendish had found the same relationship in seventeen eighty-one, but never published it. His notes only came out in eighteen seventy-nine, edited by James Clerk Maxwell, by which time the law carried Ohm's name.

Ohm's Law: for a part with a constant resistance, the voltage across it equals the current through it, times its resistance. V equals I times R. Any one of the three can be found from the other two.

Older textbooks, and the Canadian amateur radio Basic exam, write voltage as E, for electromotive force, so the same law appears there as E equals I times R, and R equals E divided by I.

The ohm was defined as the resistance that lets one volt push one amp. Ohm's Law is that definition put to work: once a part's resistance is known, it predicts the current for any voltage.

## Three ways to read it.

The single equation answers three different questions, depending on which quantity is unknown. There's a memory aid: a triangle, with V on top, and I and R side by side underneath. Cover the unknown, and what's left shows how to get it. Side by side means multiply; one over the other means divide.

The L E D loop from Voltage and Current shows all three at work. That loop has a nine volt battery, a three hundred and thirty ohm resistor, and a red L E D that takes about two volts.

Find the current: I equals V divided by R. The resistor has nine minus two, seven volts, across it, so the current is seven divided by three thirty: twenty-one point two milliamps. That's the current every meter in Current read, now predicted instead of measured.

Find the voltage: V equals I times R. To run the same resistor at fifteen milliamps instead, it needs zero point oh one five amps, times three thirty: about five volts across it.

Find the resistance: R equals V divided by I. To run that L E D at twenty milliamps from a five volt supply, the resistor gets the three volts the L E D doesn't take, so it needs three divided by zero point oh two: a hundred and fifty ohms. Forgetting the L E D's own two volts, and dividing the full five instead, gives two hundred and fifty ohms, and a dimmer L E D than planned.

## Where Ohm's Law stops.

Ohm's experiments were on metal wires at a steady temperature, and that's where the straight line holds. A part that obeys it is called ohmic. Plot the current through it against the voltage across it, and the result is a straight line through zero. Its slope is the conductance.

Plenty of parts don't draw a straight line, and two of the most common ones bend it in opposite ways.

A lamp's curve bends over. More voltage drives more current, which heats the filament, which raises its resistance. Each extra volt buys less extra current than the one before.

An L E D's curve is a wall. Below about one point eight volts, almost nothing flows. Just above it, a tiny increase in voltage lets the current shoot up, far past what the L E D can survive. That's why an L E D always needs a resistor in series. The resistor's straight line turns the L E D's wall into a slope that can be controlled. Diodes and L E Ds explains where the wall comes from, and how to size the resistor.

V equals I times R still applies to a non-ohmic part at any single moment. Divide the voltage by the current, and you get its resistance right then. What fails is the assumption that the number stays put when the voltage changes.

## The bulb, solved.

That's exactly what happens to the bulb. A tungsten filament glows at about two thousand eight hundred kelvin. Measurements compiled by Desai and colleagues show tungsten's resistivity rising from five point six five micro-ohm centimetres at room temperature, to eighty-four point seven at two thousand eight hundred kelvin: fifteen times higher. The rating describes the hot filament; the multimeter measures the cold one. A hundred and forty-four ohms, divided by fifteen, is about nine point six ohms cold.

That's the opening puzzle solved, and it has a consequence anyone who's replaced bulbs has noticed: they tend to fail at the moment they're switched on. For a split second, the cold filament's nine point six ohms lets a hundred and twenty volts push about twelve and a half amps: fifteen times the zero point eight three amps it draws once it's glowing. That surge is called inrush current, and it's the harshest moment of a bulb's life.

## Idea two: power.

Ohm's Law says how much current flows. The next question is what that current does, and how fast.

A volt is a joule of energy per coulomb, and an amp is a coulomb per second. Multiply them, and the coulombs cancel, leaving joules per second: the rate at which energy is delivered. That rate is power.

Power is the rate at which energy is delivered or converted. One watt is one joule per second. For any part, power equals voltage times current.

In the L E D loop, the battery delivers nine volts times twenty-one point two milliamps: about zero point one nine watts. The two components split it exactly in line with the energy-per-coulomb picture. The resistor takes seven volts times twenty-one point two milliamps, about a hundred and forty-eight milliwatts, all of it as heat. The L E D takes two volts times twenty-one point two milliamps, about forty-two milliwatts, partly as light. A hundred and forty-eight, plus forty-two, is a hundred and ninety milliwatts: every bit of power the battery delivers is accounted for.

## Two more forms.

Substituting Ohm's Law into power equals voltage times current gives two more versions, each handy when one of the quantities isn't known. Power equals I squared R. And power equals V squared, over R.

Use I squared R when you know the current. The extension cord from Resistance and Conductance carried twelve and a half amps through zero point seven seven ohms: twelve and a half squared, times zero point seven seven, is about a hundred and twenty watts of heat in the cord.

Use V squared over R when you know the voltage. It's how the bulb's hundred and forty-four ohms came from its rating: a hundred and twenty squared, divided by a hundred.

The squares are where the surprises are. Double the voltage across a resistor, and the current doubles too, so the power goes up four times.

## Why power lines run at such high voltages.

The I squared in I squared R explains one of the biggest design decisions in the electrical grid. A transmission line has resistance, so it wastes I squared R as heat along its length. The power it delivers is V times I, so the same power can be sent as a large current at a low voltage, or a small current at a high voltage.

Take a line with ten ohms of resistance, delivering a million watts: one megawatt. At ten thousand volts, it needs a hundred amps, and loses a hundred thousand watts in the line: ten percent. At a hundred thousand volts, it needs only ten amps, and loses a thousand watts: a tenth of a percent.

Ten times the voltage means a tenth of the current, and a hundredth of the loss. That's why Hydro-Québec's lines from the northern dams to Montréal run at seven hundred and thirty-five thousand volts. At that voltage, the current is low enough that hundreds of kilometres of wire waste only a small share of the power.

## Power ratings.

Power is also the number that decides whether a part survives. Every resistor has a power rating: the most heat it can shed continuously without damage. The common through-hole resistors in this section are rated at a quarter watt.

Take the same three hundred and thirty ohm, quarter watt resistor, in three jobs. In a five volt L E D circuit, it dissipates twenty-seven milliwatts: eleven percent of its rating. In the nine volt L E D circuit, a hundred and forty-eight milliwatts: fifty-nine percent. And wired straight across nine volts, two hundred and forty-five milliwatts: ninety-eight percent.

A common rule of thumb is to keep a resistor at or below about half its rating. Near a hundred percent, it runs hot enough to burn a fingertip, and drifts from its marked value; past a hundred percent, it scorches, and eventually fails. The resistor in the nine volt L E D loop sits at fifty-nine percent, a little over that line, so a half watt part would be the more comfortable choice there.

## Energy: power over time.

Power is a rate, so running something for a while adds up to an amount of energy. Electricity bills count it in kilowatt-hours: a kilowatt for an hour, which is three point six million joules.

The fifteen hundred watt space heater, running for two hours, uses one point five kilowatts times two hours: three kilowatt-hours.

And the whole Energizer double A cell from Voltage, about eleven thousand joules, is roughly zero point oh oh three kilowatt-hours. The heater burns through that much energy in about seven seconds.

## Power you'll meet.

Real devices span a huge range of power, from the milliwatts of a single L E D to the kilowatts of anything that makes heat. An L E D at forty-two milliwatts; its resistor at a hundred and forty-eight; a ten watt phone charger; a sixty-five watt laptop charger; an old hundred watt bulb; and a fifteen hundred watt space heater. Anything whose job is heat sits at the top.

## Measuring power.

A multimeter has no power setting, because power isn't a single reading: it's a voltage and a current multiplied together. To find the power in a part, measure both, and multiply.

In the L E D loop, put an ammeter in series, and a voltmeter across the L E D. The ammeter reads about twenty-one point two milliamps, and the voltmeter about two volts, so the L E D is taking about forty-two milliwatts. Move the voltmeter across the resistor, and it reads about seven volts, for a hundred and forty-eight milliwatts. Both measurements together confirm Ohm's Law in the same breath: seven volts divided by twenty-one point two milliamps is about three hundred and thirty ohms.

## Safety: power becomes heat.

Every watt a resistor or a wire dissipates turns into heat, and the squared forms of the power law mean that heat climbs fast.

Resistors get hot. A resistor working near its rating can burn skin. Before touching parts in a running circuit, calculate how much they're dissipating, or carefully feel near them, not on them, and choose resistors with comfortable headroom. A resistor that has discoloured, or smells scorched, has been run past its rating, and should be replaced.

The same squares make mains voltage brutal on small resistances. By V squared over R, a ten ohm resistor connected across a hundred and twenty volt outlet would try to turn one thousand four hundred and forty watts into heat, as much as a space heater, inside a part the size of a grain of rice.

Never connect components to mains. Parts sized for a five or nine volt circuit can dissipate hundreds of times their rating on a hundred and twenty volt outlet, and fail violently. Every project in this section runs at low voltage, from batteries, U S B, or a bench power supply.

## Practice.

Five quick questions. Try each one before the answer.

Question one. A twelve volt supply is connected across a forty-eight ohm resistor. What current flows, and how much power does the resistor dissipate?

[pause 6]

Twelve divided by forty-eight is zero point two five amps. Power is twelve times zero point two five: three watts. That's far beyond a quarter watt resistor. By the half-rating rule of thumb, it needs a rating of at least six watts, so in practice, a ten watt power resistor.

Question two. A red L E D, at about two volts, should run at fifteen milliamps from a five volt supply. What resistor does it need, which standard E twelve value would you choose, and is a quarter watt resistor enough?

[pause 8]

The resistor takes five minus two, three volts, so it needs three divided by zero point oh one five: two hundred ohms. The nearest E twelve values are a hundred and eighty and two hundred and twenty. Choosing two twenty keeps the current a little under target, at about thirteen point six milliamps. The resistor dissipates three squared over two twenty, about forty-one milliwatts: about sixteen percent of a quarter watt. Plenty of headroom.

Question three. A sixty watt bulb is rated for a hundred and twenty volts. What's its hot resistance? Using the same fifteen times ratio for tungsten, roughly what will a multimeter read cold, and what's the inrush current?

[pause 8]

Hot: a hundred and twenty squared, over sixty, is two hundred and forty ohms. Cold: about two forty divided by fifteen, roughly sixteen ohms. Inrush: a hundred and twenty volts over sixteen ohms, about seven and a half amps, compared with half an amp once it's glowing.

Question four. A resistor dissipates fifty milliwatts at three volts. What does it dissipate at six volts?

[pause 4]

Power goes with the square of the voltage, so doubling the voltage multiplies the power by four: two hundred milliwatts. A quarter watt resistor that was cruising at twenty percent of its rating is now at eighty.

Question five. Using I squared R, explain why a utility would rather send power over a long line at a hundred thousand volts than at a thousand.

[pause 6]

For the same delivered power, a hundred times the voltage needs a hundredth of the current. The line's heat loss is I squared R, so a hundredth of the current means a ten-thousandth of the loss. At low voltage, most of the power would heat the wires, instead of reaching the customer.

## Quick recap.

Ohm's Law: V equals I times R. For an ohmic part, current is proportional to voltage: a straight line.

Not everything is ohmic. A lamp's resistance climbs as it heats, and an L E D is a wall. V divided by I gives the resistance only at that moment.

Power is V times I: joules per coulomb, times coulombs per second. It's measured in watts.

The squared forms: I squared R, and V squared over R. Double the voltage across a resistor, and its power quadruples.

Ratings: keep resistors at or below about half their power rating, and size wire for the current.

And energy is power times time. A kilowatt-hour is three point six million joules; a whole double A cell is about zero point oh oh three kilowatt-hours.

[pause 1]

With Ohm's Law and power in hand, Open Circuits, Short Circuits, and Fuses looks at what happens when a circuit goes wrong, and how a fuse stops a fault from becoming a fire.

That's the end of Ohm's Law and Power.
