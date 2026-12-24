---
title: "Bench Power Supplies: Constant Voltage, Constant Current"
source: src/content/electronics/tools/bench_power_supply.md
---

Flux and Filament. Electronics, Practical Tools. Bench Power Supplies: Constant Voltage, Constant Current.

[pause 1]

A new circuit has a short circuit hidden in it: a stray wire across the supply rails. Power it from four double-A cells, and a few amps rush through the short, enough to heat a thin wire until its insulation smokes. Power the same circuit from a bench supply set to five volts, and nothing gets warm. The display shows zero point oh one volts and a hundred milliamps, and a small lamp marked C C lights up.

Two ideas explain the difference.

First, a bench supply is an adjustable regulator with a meter built in. Set a voltage, and it holds that voltage whatever the circuit draws, while its display shows exactly how much current that is.

Second, it also holds a current limit, and whichever limit is reached first takes over. Below the limit, it holds the voltage. At the limit, it holds the current instead, and lets the voltage fall to whatever pushes exactly that current through the circuit.

The short circuit hits the current limit, which is why it stays cool. The numbers are worked through in the second half.

## What's on the front.

Bench supplies vary in size and price, but the controls are nearly always the same few.

Voltage and current knobs set the output voltage and the current limit.

Two readbacks show what the output is actually doing: the voltage at the terminals, and the current flowing out.

C V and C C lamps show which setting is in control right now.

An output button switches the terminals on and off without changing the settings, so the circuit can be wired with the output off.

And the terminals: positive in red, negative in black, and often a third, green earth terminal, connected to the mains earth. The earth is not the negative output. They're separate terminals, and the manual says whether, and how, to link them.

## Idea one: an adjustable regulator with a meter.

Inside, a bench supply is the power supply chain with knobs: a transformer, rectifier, and filter feed a regulator whose output voltage you set. In constant voltage mode, C V, it behaves like the regulators in Voltage Regulators. Rigol's user guide puts it plainly: "in C V mode, the output voltage equals the voltage setting value, and the output current is determined by the load."

The readback is the part that makes it a bench instrument. With the output at five volts, the current display shows exactly what the circuit draws: a free ammeter on every project, with no meter to wire in.

That ammeter has limits, though. The Rigol D P eight thirty-two's datasheet specifies its current readback to plus or minus zero point one five percent, plus five milliamps. At one amp, that's good to about six and a half milliamps; at two milliamps, the reading could be off by more than the current itself. For small currents, such as an Arduino sleeping, or a single L E D, use a multimeter in series instead.

## Idea two: a limit that takes over.

The second knob sets a current limit. As long as the circuit draws less than it, the supply holds the voltage. When the circuit tries to draw more, the supply switches to constant current mode, C C. It holds the current at the limit, and lowers the voltage until Ohm's law gives exactly that current. In Rigol's words, "in C C mode, the output current equals the current setting value, and the output voltage is determined by the load." The switch is automatic, in both directions.

Drawn as voltage against current, the supply's output lives on an L-shaped boundary: a horizontal line at the set voltage, out to the current limit, then a vertical line down at the limit. Any load sits where its own Ohm's law line meets it.

With five volts and a hundred milliamp limit, the two limits meet at five volts over zero point one amps: fifty ohms, the crossover. A load above fifty ohms draws less than a hundred milliamps at five volts, so the supply stays in C V. A load below fifty ohms would draw more, so the supply drops into C C.

A hundred ohm load: five volts over a hundred ohms is fifty milliamps, under the limit. C V, five volts, fifty milliamps.

A twenty ohm load: five volts would push two hundred and fifty milliamps, over the limit. So C C: a hundred milliamps, and the voltage falls to zero point one amps times twenty ohms, two volts.

As the load resistance falls, the voltage holds at five volts while the current rises, until the load reaches fifty ohms. Below that, the current holds at a hundred milliamps, and the voltage falls. The current can never pass the limit, however low the load's resistance goes.

## The puzzle, solved.

A short circuit is just a very low resistance. A zero point one ohm short on the bench supply gets the limit, a hundred milliamps, at zero point oh one volts: exactly the reading in the opening, and one milliwatt of heat.

Four alkaline double-A cells have no limit but their own internal resistance, a hundred and fifty to three hundred milliohms each. So the same short gets six volts, over somewhere between zero point six and one point two ohms, plus the short's tenth of an ohm. That's four point six to eight point six amps, heating the short with two to seven watts. Same fault, a few thousand times less heat on the bench supply.

That's why a bench supply with a sensible current limit is the safest way to power a new circuit for the first time: a mistake shows up as a C C lamp, instead of smoke.

A definition. Constant voltage, C V: the supply holds the set voltage, and the load decides the current. Constant current, C C: the supply holds the set current limit, and the load decides the voltage. And the crossover: the load resistance where the two meet, the set voltage divided by the current limit.

## A safe first power-up.

The C V and C C behaviour turns into a routine worth following every time a new or modified circuit is powered. The current limit, not the circuit, decides the worst case.

One: set the voltage with the output off. Turn the output on with nothing connected, check the display, and switch it off again.

Two: set the current limit a little above what the circuit should draw. If an Arduino and a few L E Ds should take about sixty milliamps, a hundred milliamp limit leaves room for normal operation, but catches a fault quickly.

Three: connect the circuit, then switch the output on.

Four: look at the lamp before anything else. C V, and a current close to what you expected, means the circuit is behaving. C C straight away means it's trying to draw more than it should: switch off, and look for the fault.

And five: raise the limit only once the circuit is proven.

The limit also lets a supply drive an L E D with no resistor, in a pinch. Set the voltage a little above the L E D's forward voltage, and the limit to the L E D's current, and C C mode holds the current at exactly that. It's a useful test, but in a finished circuit, the L E D resistor stays, because a battery or adapter has no limit at all.

## Reading the spec sheet.

A bench supply's datasheet answers a handful of questions. The Rigol D P eight thirty-two is a common example.

Channels and range set what it can power. The D P eight thirty-two has two thirty volt, three amp channels, and one five volt, three amp channel, up to a hundred and ninety-five watts in total.

Ripple and noise: the small leftover wobble riding on the D C output. Sensitive analog and radio circuits hear it. The D P eight thirty-two, a linear supply, specifies under three hundred and fifty microvolts R M S, and two millivolts peak to peak.

Readback accuracy decides whether to trust the display: plus or minus zero point oh five percent plus ten millivolts for voltage, and zero point one five percent plus five milliamps for current.

Protection: over-voltage protection and over-current protection switch the output off if a setting is exceeded, guarding against a knob turned too far.

Sense terminals measure the voltage at the circuit, not at the supply, so the supply can make up the drop in the leads.

And linear or switching. Linear supplies are quieter, but heavy; the D P eight thirty-two eh weighs ten and a half kilograms. Switching ones are lighter and cheaper, but noisier.

## Sense terminals and lead drop.

At small currents, the leads don't matter. At a few amps, they do: every lead has resistance, and the circuit gets the supply's voltage, minus the drop in both leads.

Take a supply set to five volts, driving two amps through one metre leads each way. With twenty-two gauge hookup wire, the leads total about a hundred and three milliohms, and the circuit gets four point seven nine volts. With eighteen gauge lamp cord, they're forty-one milliohms, and it gets four point nine two. Thicker, shorter leads lose less.

Supplies with sense terminals run a second, thin pair of wires to the circuit. In Rigol's words, they "detect the actual voltage at the load terminal, so as to compensate for the voltage drop caused by the load lead": the supply raises its own output until the circuit sees the set voltage, five point oh oh volts. Without them, use short, thick leads, and measure the voltage at the circuit with a multimeter when it matters.

## Without a bench supply.

Batteries, U S B ports, and wall adapters all power circuits in this section perfectly well, but none has an adjustable current limit. When powering something new from one of them, a fuse, or a series resistor sized for the expected current, does a cruder version of the same job.

## Safety.

A bench supply is a mains-powered instrument whose output is usually safe to touch, but not always.

Higher-voltage supplies, and mains. Supplies that reach tens of volts, especially with channels connected in series, can produce voltages that push a dangerous current through the body. Keep outputs at the voltage the project needs. The supply itself plugs into the mains: never open its case, and keep its earth connection intact.

And batteries, coils, and capacitors. Don't charge lithium cells from a bench supply unless you know the exact charging voltage and current for that cell, and stay with it: the wrong voltage or current can damage a lithium cell, or start a fire. Coils, such as relays and motors, kick back a voltage spike when switched off. And large capacitors on a circuit can hold charge after the supply's output is off.

## Practice.

Six quick questions. Try each one before the answer.

Question one. A supply is set to twelve volts, with a two hundred milliamp limit. Which mode is it in, and what are the voltage and current, for a hundred ohm load? For a thirty ohm load?

[pause 6]

The crossover is twelve volts over zero point two amps: sixty ohms. A hundred ohms is above it: C V, twelve volts, and twelve over a hundred, a hundred and twenty milliamps. Thirty ohms is below it: C C, two hundred milliamps, at zero point two times thirty, six volts.

Question two. A new circuit should draw about forty milliamps at five volts. The supply, with a hundred milliamp limit, shows C C, one point two volts, and a hundred milliamps the moment the output turns on. What's going on, and what's the circuit's resistance?

[pause 6]

The circuit draws more than the limit, even at a low voltage: a fault, most likely a short, or a reversed part. Its resistance is one point two volts over zero point one amps: twelve ohms, far below the hundred and twenty-five ohms a healthy circuit would show. Switch off, and find it.

Question three. A D P eight thirty-two reads three milliamps on its current display. With a current readback accuracy of plus or minus zero point one five percent, plus five milliamps, what could the real current be?

[pause 5]

About plus or minus five milliamps, so anything from minus two to about eight milliamps on paper. The supply is only sourcing current, so the negative end means nothing: the real range is zero to about eight milliamps. At this level, the display is little more than a hint; measure with a multimeter in series.

Question four. A supply set to twelve volts drives three amps through leads with a total resistance of zero point one ohms. What does the circuit get, and how much power is wasted in the leads?

[pause 5]

The drop is three amps times zero point one ohms: zero point three volts, so the circuit gets eleven point seven volts. The leads dissipate three squared times zero point one: zero point nine watts. Sense leads, or shorter and thicker leads, would fix both.

Question five. You're about to power an untested Arduino project, expected to draw a hundred and fifty milliamps at nine volts. What would you set, and what would you watch for?

[pause 5]

Nine volts, and a limit a little above a hundred and fifty milliamps, perhaps two hundred. Connect with the output off, switch on, and check the lamp. C V at about a hundred and fifty milliamps means it's healthy; C C immediately means a fault.

Question six. Explain in a sentence why a bench supply is safer than a battery pack for the first power-up of a new circuit.

[pause 4]

A battery's current is limited only by its internal resistance, so a short can draw amps and heat wires; a bench supply's current limit caps a fault at whatever you set, often a few thousand times less power.

## Quick recap.

An adjustable regulator: set a voltage, and the supply holds it, in C V, whatever the load draws.

A built-in ammeter: the current readback shows what the circuit draws, within its stated accuracy.

A limit that takes over: at the limit, the supply holds the current, in C C, and lets the voltage fall.

The crossover: the set voltage over the current limit. Loads above it get C V; loads below it get C C.

Faults show up as C C. A short at a hundred milliamp limit gets a hundred milliamps, not amps. The lamp, not smoke, tells you.

A first power-up routine: set the voltage, set a tight limit, connect with the output off, switch on, and read the lamp.

Read the spec sheet: channels, ripple, readback accuracy, protection, sense terminals, and linear or switching.

And leads have resistance. At amps, use short, thick leads, or sense terminals.

[pause 1]

Next on the tools shelf comes Soldering: Making Joints That Last.

That's the end of Bench Power Supplies.
