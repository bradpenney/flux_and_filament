---
title: Series and Parallel Circuits
source: src/content/electronics/series_and_parallel.md
---

Flux and Filament. Electronics, Circuit Foundations. Article eleven: Series and Parallel Circuits.

[pause 1]

An old string of Christmas lights goes completely dark when one bulb dies. The lamps in a house don't: one burns out, and every other one stays lit. The first is a series circuit, the second a parallel one.

Two patterns, and almost every circuit you'll build uses one, the other, or a combination of both. A few, like bridge networks, need the more general tools that come later. This article covers what's physically different between them, and how to predict what voltage, current, and resistance do in each.

## The fundamental difference.

In a series circuit, current has exactly one path to follow. In a parallel circuit, current has multiple paths available. That single difference changes how voltage, current, and resistance behave across the entire circuit.

## Series.

In a series circuit, every component is connected end to end, in a single chain. Current must pass through each component in turn, with no alternative route.

Take two pushbutton switches, an L E D, and one current-limiting resistor, all in a single loop. For the L E D to light, both switches must be pressed at the same time. Either switch open breaks the path, and no current flows anywhere. Trace the loop: the supply pushes current through the resistor, through the first switch, through the second, through the L E D, and back. One path, no branches.

This is the essential nature of a series circuit: every component is a gatekeeper. All of them must allow current through, or none of it flows.

## Voltage divides.

The supply voltage doesn't stay the same throughout the circuit. Each component has a voltage drop across it, and those drops always add up to the total supply. This is called voltage division. The voltage is shared across the components in proportion to their resistance.

The reason follows directly from Ohm's Law. Because there's only one path, the same current flows through every component. Since V equals I times R, a component with higher resistance drops more voltage for the same current: the bigger the resistance, the larger its share of the supply.

A worked example. A nine volt supply drives a three hundred ohm and a six hundred ohm resistor in series. The total resistance is nine hundred ohms. The current, the same through both, is nine volts over nine hundred ohms: ten milliamps. The voltage across the first is zero point oh one amps times three hundred ohms: three volts. Across the second, zero point oh one times six hundred: six volts. Three plus six is nine. The larger resistor takes the larger share. Tapping the point between the two resistors gives a fixed fraction of the supply, here six volts from nine: the voltage divider, one of the most useful sub-circuits in electronics.

The general rules for series: the total resistance is the sum of the resistances, and the current, the same through every component, is the supply voltage over that total.

## When one series component fails.

If any component in a series circuit breaks open, a burned-out bulb, a broken wire, a switch left open, the path is severed, and no current flows anywhere.

That's the old Christmas lights: one bad bulb, whole string out. Modern mini-light strings are still wired in series, but each bulb has a tiny shunt wire that closes when its filament burns out, so current bypasses the dead bulb, and the rest stay lit.

This circuit takes less than five minutes to build on a breadboard: two pushbutton switches, one L E D, and a two hundred and twenty ohm resistor. The L E D has polarity. The longer leg, the anode, goes toward positive, and if it doesn't light, flip it around.

## Parallel.

In a parallel circuit, two or more branches share the same two connection points: the supply, and the return to ground, the supply's zero volt side. Current can flow through any branch independently of the others.

Rewire the same parts so the two switches are parallel branches. A single resistor before both switches, shared by both paths, limits the current through the L E D. After the resistor, the wire splits: one switch rides the top branch, the other the bottom, and both rejoin before the L E D. Press either switch, and current flows through that branch. Press both, and current flows through both branches at once.

This is the essential nature of a parallel circuit: multiple paths mean multiple opportunities for current to flow. Any one path completing is enough.

## Voltage stays the same.

Every branch in a parallel circuit sees the full supply voltage. Whether one switch is pressed or both, the L E D sees the same voltage. This is a fundamental rule: voltage is the same across every parallel branch.

You might wonder: if both switches are pressed, and current flows through two paths, does the resistor drop more voltage, and leave less for the L E D? In practice, no. Each switch has near-zero resistance when closed, so the parallel combination is near zero, whether one or two paths are active. The resistor and L E D divide the supply voltage the same way regardless.

## Current divides.

When multiple parallel branches are active at once, the total current drawn from the supply is the sum of the current in each branch.

Each branch responds only to the voltage across it. A branch with resistance R draws V over R, whatever the other branches are doing, so the lowest-resistance branch carries the most current, and the supply delivers the sum.

And total resistance in a parallel circuit decreases as you add branches. One over the total is the sum of one over each resistance.

A worked example. Two two hundred and twenty ohm resistors in parallel, across a five volt supply. Each sees the full five volts, and draws five over two twenty: twenty-two point seven milliamps. The total current from the supply is forty-five point five milliamps. And by the parallel formula, one over the total is two over two twenty, so the total is a hundred and ten ohms. Two two hundred and twenty ohm resistors in parallel behave as a single hundred and ten ohm resistor. Adding more paths makes it easier for current to flow, so total resistance falls, always below the smallest branch.

Two shortcuts save the reciprocal arithmetic. For identical resistors, n equal resistors in parallel give R divided by n, so four hundred ohm resistors make twenty-five ohms. For exactly two resistors, the total is their product over their sum, so three hundred and six hundred ohms in parallel give a hundred and eighty thousand over nine hundred: two hundred ohms. Thinking in conductance makes the rule obvious: in parallel, conductances simply add.

## When one parallel branch fails.

If one branch fails, current stops flowing in that branch only. Every other branch continues, completely unaffected. That's how a house is wired: one lamp failing doesn't affect the others on the same circuit.

Build the parallel version alongside the series circuit, and compare them directly: the difference is immediately obvious.

## Series versus parallel, at a glance.

Side by side, the two patterns differ in every quantity.

Paths for current: series has one; parallel has several.

To complete the circuit: in series, every component must allow current; in parallel, any one path completing is enough.

Current: in series, the same through every component; in parallel, it splits, and each branch carries its own.

Voltage: in series, it divides across the components; in parallel, it's the same across every branch.

Total resistance: in series, it increases with each component added; in parallel, it decreases.

One component failing: in series, the entire circuit stops; in parallel, only that branch is affected.

And common uses: series for voltage dividers, switch logic, and current limiting; parallel for house wiring, L E D arrays, and battery banks.

## Real circuits use both.

Most practical circuits combine the two. Consider a row of indicator L E Ds. Each needs its own current-limiting resistor in series, the same resistor every L E D driven by a microcontroller pin needs. But they should all run independently, at full brightness, from the same supply: in parallel. Any time you have multiple independent loads from the same supply, this pattern applies.

Each resistor is in series with its L E D, and limits that L E D's current. The resistor and L E D pairs are in parallel with each other, so each gets the full supply voltage independently. Recognizing these nested patterns is what lets you look at a circuit, and immediately understand what each part is doing.

## Reducing a network step by step.

When every part is a resistor, nested series and parallel groups can be collapsed into a single equivalent resistance, one group at a time, working from the inside out. Take a nine volt battery feeding a hundred ohm resistor, R one, in series with a three hundred and a six hundred ohm resistor, R two and R three, in parallel with each other. R one carries all the current; R two and R three split it.

First, the parallel pair: three hundred times six hundred, over three hundred plus six hundred, is two hundred ohms.

Second, add the series part: a hundred plus two hundred is three hundred ohms in total, so the battery supplies nine volts over three hundred ohms: thirty milliamps.

Third, work back out. All thirty milliamps flows through R one, which takes zero point oh three amps times a hundred ohms: three volts. That leaves six volts across the parallel pair, so R two carries six over three hundred, twenty milliamps, and R three carries six over six hundred, ten milliamps.

The check closes the loop. Three volts plus six volts is nine, around the circuit; and twenty milliamps plus ten is thirty, into the junction where the branches meet. When a hand calculation passes both checks, it's at least consistent: an arithmetic slip almost always shows up as a mismatch.

## Sharing the heat: power ratings in combination.

Combining resistors changes more than the resistance. Each one in a group dissipates its own power, and each has its own power rating, so a combination can handle more heat than any single part in it, or fail at a fraction of what you'd expect.

## Identical resistors share equally.

When the resistors are identical, each takes an equal share of the heat, in series or in parallel. Two five hundred ohm, one watt resistors in series make one kilohm, which can dissipate two watts. The same two in parallel make two hundred and fifty ohms, which can also dissipate two watts. Either way, n identical resistors can handle n times the power of one.

That gives a useful trick. To get a resistance in a higher power rating than you have in stock, build it from several. Two hundred ohm resistors in parallel are fifty ohms, the same as one fifty ohm resistor, with twice the power rating. Radio transmitters are tested into a fifty ohm load that has to absorb the full output power, and four two hundred ohm, two watt resistors in parallel make one that can take eight watts. With five watts in total, each carries one and a quarter watts: sixty-two percent of its rating. Four parts, one resistance, four times the heat capacity.

## Unequal resistors: check each one.

When the values differ, the heat doesn't split evenly, and which resistor runs hottest depends on how they're connected.

In series, every resistor carries the same current, so by I squared R, the largest resistance dissipates the most.

In parallel, every resistor sees the same voltage, so by V squared over R, the smallest resistance dissipates the most.

Take a hundred ohm and a one kilohm quarter watt resistor, on twelve volts. In series, they dissipate twelve and a hundred and nineteen milliwatts: the bigger resistor runs hotter, and both are safe. In parallel, across the same twelve volts, they dissipate one point four four watts and a hundred and forty-four milliwatts. The hundred ohm resistor is at five hundred and seventy-six percent of its rating, and burns.

The rule is to calculate each resistor's power on its own, and compare it with that resistor's rating. The first one to reach its limit sets the limit for the whole group, however much headroom the others have.

## Bigger bodies, bigger ratings.

A resistor's power rating is set by how much heat it can shed without damage, and that depends mostly on its surface area. That's why resistors of the same value come in different sizes. A quarter watt through-hole resistor is a few millimetres long, and a ten watt one is a ceramic block several centimetres long. When a circuit needs to dissipate more heat at the same resistance, the answer is a physically larger resistor, or several smaller ones sharing the load, and the half-rating rule of thumb still applies to each part.

## Safety.

Parallel wiring is where currents quietly add up, and where the most dangerous wiring mistake hides.

More parallel branches means more total current. Every additional parallel branch draws its own current from the supply. A single L E D at twenty milliamps is well within the limits of a U S B supply. But motors, heating elements, or high-power L E Ds, multiplied across many parallel branches, add up quickly. Always calculate the total current before adding parallel loads, and verify your power source can deliver it.

Any wire that lands across the supply by mistake is itself a parallel branch, and the worst kind. A short circuit, a path with near-zero resistance placed in parallel with your circuit, gives current an almost-free route around everything else. All the current the source can deliver rushes through it. Wires heat rapidly, components are destroyed, and lithium batteries can ignite. Fuses and circuit breakers are deliberate weak points, that fail safely before the wiring does.

## Practice.

Seven quick questions. Try each one before the answer.

Question one. You wire two switches and an L E D so that pressing either switch lights the L E D, and pressing both also lights it. Is this series or parallel? And what changes if you rewire it so both switches must be pressed at once?

[pause 5]

Either switch lighting the L E D is parallel: each switch provides its own path, and any complete path is enough. Both switches required is series: there's one path, and both must be closed for current to flow through it. One switch open breaks the only path.

Question two. A nine volt battery powers three resistors in series: a hundred, two hundred, and four hundred ohms. What current flows, and what voltage appears across each?

[pause 8]

The total is seven hundred ohms, so the current is nine over seven hundred: twelve point nine milliamps. Across the hundred ohm resistor, one point two nine volts; across the two hundred, two point five seven; across the four hundred, five point one four. They add to nine volts, and the largest resistor takes the largest share.

Question three. Three identical four hundred and seventy ohm resistors are connected in parallel across a five volt supply. What current flows through each, and what's the total current?

[pause 6]

Each sees the full five volts, so each draws five over four seventy: ten point six milliamps. The total is thirty-one point nine milliamps. Cross-check: four seventy divided by three is a hundred and fifty-six point seven ohms, and five volts over that is the same thirty-one point nine milliamps.

Question four. A house has several outlets on the same circuit. Plugging in a lamp doesn't affect the others, but plugging in too many high-draw appliances trips the breaker. Which topology is this, and why does the breaker trip?

[pause 5]

Parallel. Each outlet connects independently to the same supply voltage, which is why one appliance switching off doesn't affect any other. The breaker trips because of the parallel current rule: each additional load draws its own current, and the branch currents add up at the supply. With enough appliances running at once, the total exceeds the breaker's rating, typically fifteen or twenty amps in a home, and the breaker opens the circuit before the wiring overheats.

Question five. A twelve volt battery feeds a one kilohm resistor in series with a one kilohm and a one point five kilohm resistor in parallel. What's the total resistance, and how much current flows?

[pause 7]

The parallel pair first: one times one point five, over one plus one point five, is zero point six kilohms, six hundred ohms. Add the series resistor: one thousand six hundred ohms. The current is twelve volts over one thousand six hundred ohms: seven and a half milliamps.

Question six. Two five hundred ohm, one watt resistors are connected first in series, then in parallel. What's the most power each combination can safely dissipate?

[pause 4]

Two watts in both cases. The resistors are identical, so they always share the heat equally, and two one watt parts can take two watts between them. Only the resistance changes: one kilohm in series, two hundred and fifty ohms in parallel.

Question seven. You need a fifty ohm resistor that can dissipate five watts, and you have two hundred ohm, two watt resistors. How many do you need, and how should they be connected?

[pause 5]

Four, in parallel. Four equal resistors in parallel give two hundred divided by four, fifty ohms, and four two watt parts can share eight watts. At five watts, each carries one and a quarter: about sixty-two percent of its rating, comfortably within limits.

## Quick recap.

Series: one path. All components must allow current, the same current flows everywhere, the voltage divides, total resistance adds up, and one failure stops everything.

Parallel: multiple paths. Any one path completing is enough, the same voltage is across every branch, the current divides, total resistance decreases, and one failure is isolated.

Reduce from the inside out. Collapse each nested series or parallel group into one resistance, then work back out to find each part's voltage and current.

And every resistor has its own rating. Identical resistors share heat equally; unequal ones don't. In series the largest runs hottest, in parallel the smallest. Check each against its rating.

[pause 1]

Two resistors in series, with a wire from the point between them, make the most useful sub-circuit in electronics. Next comes Voltage Dividers, which shows how they set any voltage you need, and why the output sags the moment something draws current from it.

That's the end of Series and Parallel Circuits.
