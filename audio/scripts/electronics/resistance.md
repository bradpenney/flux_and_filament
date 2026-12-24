---
title: "Resistance and Conductance: What Limits a Current"
source: src/content/electronics/resistance.md
---

Flux and Filament. Electronics, Circuit Foundations. Article six: Resistance and Conductance. What Limits a Current.

[pause 1]

Copper's resistance is so low that most circuit diagrams treat a wire as having none at all. Yet plug a one thousand five hundred watt space heater into a long, thin extension cord, and the cord gets warm along its entire length, and the heater at the far end runs measurably weaker than it would plugged into the wall. A wire with "no" resistance is somehow turning power into heat.

Two ideas explain it.

First, resistance depends on more than the material. Length, thickness, and temperature matter just as much, and a long, thin wire can add up to a real resistance, even when it's copper.

Second, conductance is the same property, seen from the other side. Where resistance asks how hard current has to work to get through, conductance asks how easily it flows. And some problems, especially side-by-side paths, are far simpler from that side.

By the end, the extension cord will have a number on it, and so will the heat it makes. Along the way: wire gauges, the siemens, what a resistor's tolerance really promises, and how to measure resistance without fooling the meter.

## Resistance, defined.

Current counted charge flowing; voltage measured the push on it. Resistance connects the two: for a given push, how much flow do you get?

Resistance is how strongly something opposes current. A component has a resistance of one ohm when a push of one volt drives a current of one amp through it. Twice the resistance means half the current, for the same voltage.

Resistance comes from free electrons colliding with vibrating atoms and impurities, losing the progress the voltage gave them. Every collision turns a little of the charge's energy into heat. Resistance is the total of all those collisions along the path, which is why it depends on the path as much as on the material.

## Idea one: four things set a wire's resistance.

A wire's resistance comes from four things: what it's made of, how long it is, how thick it is, and how hot it is. Each one changes the number of collisions a coulomb has to get through. Four separate levers, and a wire's resistance is all four multiplied together.

Material. Every material has a resistivity, written with the Greek letter rho: the resistance of a standard one metre cube of it. Copper's is one point six eight times ten to the minus eighth ohm metres. Nichrome, the alloy in toaster elements, is about sixty-five times higher, which is exactly why toasters use it: its resistance turns current into heat.

Length. A longer wire is more collisions in a row. Double the length, and every coulomb has twice as far to fight through: double the resistance.

Thickness. A thicker wire is more lanes side by side. Double the cross-sectional area, and twice as many electrons can move at once, each one meeting the same number of collisions as before: half the resistance.

And temperature. Hotter atoms vibrate harder, and collide more often. Copper gains about zero point three nine percent resistance for every degree Celsius, so at seventy degrees it's about nineteen percent above its twenty degree value. Cooling goes the other way, and some materials go all the way. Below a critical temperature, a superconductor has no resistance at all. Heike Kamerlingh Onnes discovered it in nineteen eleven, when mercury's resistance vanished at four point two kelvin, about minus two hundred and sixty-nine degrees Celsius. The strong magnets in hospital M R I scanners are superconducting coils.

The first three combine into one formula. Resistance is resistivity times length, divided by cross-sectional area. Temperature then adjusts the resistivity itself. One metre of one square millimetre copper, at twenty degrees, works out to zero point oh one six eight ohms: sixteen point eight milliohms, about as close to zero as anything in a hobby circuit gets.

## Wire gauge: thickness in practice.

Thickness is the lever people actually choose when they buy wire. In North America, wire thickness is given as an American Wire Gauge number. The scale runs backwards, a smaller number meaning a thicker wire, because it began as the number of times the wire had been drawn through a die, a hardened plate with a tapering hole. More draws, thinner wire.

Every three gauge numbers roughly doubles the cross-sectional area, and so halves the resistance per metre. Twenty-two gauge hookup wire, about a third of a square millimetre, has about five ohms per hundred metres. Eighteen gauge lamp cord has about two. Fourteen gauge house wiring, for a fifteen amp circuit, about zero point eight. And ten gauge, for a thirty amp dryer circuit, about zero point three.

The twenty-two gauge hookup wire on a breadboard is fine for the milliamps of a hobby circuit. A household fifteen amp circuit uses fourteen gauge, and a thirty amp dryer circuit needs ten gauge, because a wire has to be thick enough that its resistance doesn't turn the current into dangerous heat.

## The extension cord, solved.

Every piece needed for the opening puzzle is now on the table. A typical light-duty extension cord uses sixteen gauge wire: one point three one square millimetres. A thirty metre cord has thirty metres of copper going out to the heater, and thirty coming back: sixty metres in all. Copper's resistivity, times sixty metres, divided by that cross-section, comes to about zero point seven seven ohms.

A one thousand five hundred watt heater on a hundred and twenty volt outlet draws twelve and a half amps. Pushing twelve and a half amps through the cord's zero point seven seven ohms takes about nine point six volts, so the heater gets roughly a hundred and ten volts instead of a hundred and twenty. And the cord itself turns about a hundred and twenty watts into heat, spread along its whole length: as much as an old-style light bulb.

That's the opening puzzle solved. "Zero" resistance, sixty metres of it: the cord is a zero point seven seven ohm resistor that happens to be long and flexible. Copper's resistance is tiny per metre, but never zero, and a long, thin cord multiplies it until it matters. A twelve gauge cord of the same length would be only zero point three one ohms, and would warm by only about forty-eight watts.

## Idea two: conductance, the same property flipped.

Resistance measures how hard it is for current to get through. Turn the question around, and ask how easily current gets through, and you have conductance.

Conductance, written G, is the reciprocal of resistance: one divided by R. It's measured in siemens, named after the engineer Werner von Siemens. A hundred ohm resistor has a conductance of one hundredth of a siemens: zero point oh one siemens, or ten millisiemens. The older name for the unit is the mho, "ohm" spelled backwards, written as an upside-down omega.

Conductance carries no new physics. It's the same property with the number flipped. Its value is that some problems become far simpler when you think about how well things conduct, instead of how badly.

Side-by-side paths are the clearest example. When current has two paths to choose from, it gets through more easily than through either path alone, so the conductances simply add.

A hundred ohm and a two hundred and twenty ohm resistor side by side conduct ten millisiemens plus four point five: fourteen point five millisiemens together. Flip that back to resistance, and the pair behaves like a single sixty-eight point eight ohm resistor: lower than either one. Add another path, and current flows more easily. In conductance, that's just addition. Series and Parallel Circuits writes the same rule with resistances, as a sum of one over R terms. That sum is the conductances adding; the conductance view just says why.

The same idea applies to materials. Conductors, Insulators, and Semiconductors compared metals by their conductivity, measured in siemens per metre: resistivity flipped, exactly as conductance is resistance flipped.

## Tolerance: how close is close enough?

A resistor marked two hundred and twenty ohms is almost never exactly two hundred and twenty ohms. Manufacturing can only get so close, so every resistor carries a tolerance: a promise that its real value lies within a stated percentage of the marking. Resistor Colour Codes shows how to read it from the fourth band.

A two hundred and twenty ohm resistor at plus or minus five percent can be anywhere from two hundred and nine to two hundred and thirty-one ohms, and still be perfect. Whether that matters depends on the job.

Usually it doesn't. In the L E D circuit from Voltage and Current, a three hundred and thirty ohm resistor at five percent could be anywhere from about three fourteen to three forty-seven ohms. The L E D current would land somewhere between about twenty and twenty-two milliamps: a difference no eye can see.

Sometimes it does. Circuits that compare or divide voltages precisely, like the sensor readings in Reading an Analog Sensor, get more accurate with tighter parts. Metal-film resistors at one percent cost only slightly more, and are the sensible default for anything that measures.

## Why only certain values exist.

Tolerance also explains the odd-looking list of values resistors come in. An International Electrotechnical Commission standard defines preferred number series, called E-series, spaced so that each value's tolerance band reaches roughly to the next one. The E twelve series, for ten percent parts, has twelve values per decade, each factor of ten: ten, twelve, fifteen, eighteen, twenty-two, twenty-seven, thirty-three, thirty-nine, forty-seven, fifty-six, sixty-eight, eighty-two; then a hundred, a hundred and twenty, and so on.

The spacing is geometric. Each value is about one point two one times the one before, the twelfth root of ten, so with ten percent tolerance, the bands almost meet. "Almost" is the honest word. The values were rounded to two digits generations ago, and checking the arithmetic shows two hairline gaps per decade. Nothing at ten percent covers thirteen point two to thirteen point five ohms, or twenty-four point two to twenty-four point three. The E twenty-four series, for five percent parts, doubles the number of values to twenty-four per decade, and the E ninety-six series, for one percent parts, has ninety-six.

## Resistances you'll meet.

From fractions of an ohm in a wire, to millions of ohms inside a meter, real resistances span as wide a range as voltages and currents do. One metre of fourteen gauge copper: about eight milliohms. A thirty metre extension cord: zero point seven seven ohms. An L E D resistor: three hundred and thirty ohms. Wet skin: about one kilohm. Dry skin: about a hundred kilohms. And a multimeter's input: ten megohms. Eleven orders of magnitude, from a milliohm to a hundred megohms.

The body's resistance sits in the middle of that range, and it changes a hundredfold between wet and dry skin. What Is Electricity works through what that does to the current a given voltage can push through someone.

## Measuring resistance.

A multimeter on its resistance setting, marked with an omega, works differently from the voltage and current settings. It supplies its own small, known current, measures the voltage that produces across the part, and reports the ratio. That has two consequences.

First, the part must be unpowered. The meter's tiny test current can't be read reliably on top of a circuit's own current, and applying a powered circuit to the meter's resistance input can damage it.

Second, the part should be out of the circuit, or at least have one end disconnected. Any other path between the two probes conducts the meter's test current too. Side-by-side conductances add, so a second path always makes the reading lower than the part's real resistance.

Safe: measuring a loose resistor, a length of wire, or a switch's continuity, with the circuit unpowered.

Caution, because the reading misleads, or the meter is damaged: measuring a resistor still soldered into a board, which reads low because of parallel paths; or measuring anything that's powered. Disconnect power, and lift one leg of the part if a reading looks low.

And danger: probing mains wiring on any setting. Leave it alone.

## Safety: wire must match the current.

The extension cord shows the safety side of resistance. A wire's resistance turns some of its current into heat, and heat raises the resistance, which makes more heat.

A wire that's too thin for its current runs hot along its whole length. Use extension cords rated for the appliance's current. Never chain them together, since each one adds its resistance. And fully uncoil a cord carrying a heavy load: a coiled cord can't shed its heat. In a project, check that hookup wire and connectors are rated for the current a motor or heater will draw, not just for the voltage.

## Practice.

Five quick questions. Try each one before the answer.

Question one. A wire has a resistance of two ohms. You replace it with a wire of the same material that's twice as long, and half the cross-sectional area. What's the new resistance?

[pause 5]

Doubling the length doubles the resistance; halving the area doubles it again. Two, times two, times two: eight ohms.

Question two. Twenty-two gauge copper has about five point one six ohms per hundred metres. What's the resistance of a fifty centimetre jumper wire? And does it matter in a twenty milliamp L E D circuit?

[pause 7]

Fifty centimetres is half a metre, so the resistance is five point one six times zero point five, divided by a hundred: about zero point oh two six ohms. At twenty milliamps, that takes about half a millivolt. It doesn't matter at all, which is why circuit diagrams treat wires as zero resistance.

Question three. Three one kilohm resistors are connected side by side. Using conductance, find their combined resistance.

[pause 5]

Each conducts one millisiemens. Side by side, conductances add: three millisiemens. Flip it back: one divided by zero point oh oh three siemens is about three hundred and thirty-three ohms.

Question four. A resistor marked one kilohm, plus or minus five percent, measures one thousand and forty-two ohms. Is it faulty?

[pause 4]

Five percent of a thousand ohms is fifty ohms, so anything from nine hundred and fifty to one thousand and fifty meets the marking. At one thousand and forty-two, it's within tolerance, and working exactly as promised.

Question five. A resistor marked two hundred and twenty ohms is still soldered into a board, and the meter reads about a hundred and fifty. On the board, a four hundred and seventy ohm resistor connects across the same two points. Explain the reading.

[pause 6]

The meter's test current flows through both paths, and their conductances add. One over two twenty is about four point five five millisiemens; one over four seventy is about two point one three. Together, six point six eight millisiemens, which is about a hundred and fifty ohms. The two hundred and twenty ohm resistor is probably fine. Lift one of its legs, and measure again.

## Quick recap.

The ohm: one ohm lets one volt push one amp. Resistance is the total of the collisions along a path.

Four levers set it: material, length, thickness, and temperature. Resistance is resistivity times length, over area, with resistivity rising as it heats.

Gauge: a smaller gauge number means a thicker wire, and every three gauges halves the resistance per metre.

Conductance is one over R, in siemens. Side-by-side paths add their conductances.

Tolerance is the marked value, plus or minus a percentage. E-series values are spaced to nearly cover every decade.

And measuring: unpowered, and out of the circuit. Parallel paths always read low.

[pause 1]

Voltage, current, and resistance are now each defined on their own. Next comes Ohm's Law and Power, which ties all three together, finds where the rule breaks, and follows the current into power and heat.

That's the end of Resistance and Conductance.
