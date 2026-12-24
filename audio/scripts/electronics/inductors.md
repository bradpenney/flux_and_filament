---
title: "Inductors: Coils That Resist Change"
source: src/content/electronics/inductors.md
---

Flux and Filament. Electronics, Circuit Foundations. Article fourteen: Inductors. Coils That Resist Change.

[pause 1]

A spark plug needs somewhere between fifteen thousand and forty thousand volts to fire, depending on the engine. The car has a twelve volt battery. Between the two sits an ignition coil, and the trick it plays depends on one moment: the instant the current through it is switched off.

Two ideas explain it.

First, an inductor resists any change in its current. A coil's magnetic field takes energy to build, and gives it back when it collapses, so the current through a coil can't jump: it can only ramp. How strongly a coil resists change is its inductance.

Second, the faster the change, the harder it pushes back. The voltage a coil produces is its inductance, times how fast the current is changing. Stop a current in a microsecond, and that voltage can be enormous.

The ignition coil uses the second idea deliberately; most other circuits spend a diode making sure it never happens.

## Inside an inductor.

An inductor is a coil of wire, sometimes wound on a core of iron, or ferrite, a magnetic ceramic. A coil carrying a current makes a magnetic field, every turn adding to it. And a changing field through a coil induces a voltage in that coil.

Put those two facts in the same coil, and something new appears. Change the current, and the field changes. The changing field induces a voltage in the very coil that made it, and that voltage always pushes against the change. Speed the current up, and the coil pushes back; slow it down, and the coil pushes forward to keep it going. This is self-induction, and the voltage it produces is often called back E M F.

A heavy flywheel, turned by water in a pipe, is the physical picture. It takes effort to spin up, so flow builds slowly when the pump starts. Once spinning, it keeps pushing, so if a valve slams shut, the flow can't stop quietly: the pressure surges. A capacitor resists changes in voltage; an inductor resists changes in current. The flywheel is current's inertia.

## Idea one: inductance resists change.

How hard a coil pushes back depends on the coil, and that property gets a unit.

Inductance is how much voltage a coil produces for a given rate of change of current through it. One henry produces one volt, when the current changes by one ampere per second. Practical inductors range from nanohenries to a few henries.

The voltage equals the inductance, L, times the change in current over the change in time. Steady current, however large, produces no voltage at all: the change is zero. That's why an inductor on D C is just a piece of wire, with the wire's own resistance. Only change matters.

## Filling takes time: L over R.

Connect a coil to a battery, and at the first instant, the current is zero: the coil pushes back with the full battery voltage. As the current builds, the push-back eases, and the current approaches the value the wire's resistance allows. The curve is the same shape as a capacitor's, with current in place of voltage. Every real coil has resistance in its winding.

For a coil with inductance L in henries and total resistance R in ohms, the time constant is L divided by R, in seconds. After one time constant, the current has reached sixty-three percent of its final value; after five, over ninety-nine percent.

A hundred millihenry coil with twenty ohms of winding, on twelve volts, settles at twelve over twenty: zero point six amps. Its time constant is zero point one over twenty, five milliseconds. Zero point three eight amps after five milliseconds, and essentially zero point six amps after twenty-five.

## Energy in the field.

Building that field took energy, and the coil holds it as long as the current flows. The energy is half L I squared. The hundred millihenry coil at zero point six amps stores half, times zero point one, times zero point six squared: eighteen millijoules. It's the same shape as a capacitor's half C V squared, with current where the capacitor has voltage. And it's where the trouble starts.

## Idea two: stopping a current bites.

Open the switch, and the current through the coil has to stop. The coil's field holds eighteen millijoules, and that energy has to go somewhere. The coil does exactly what self-induction says: it pushes forward to keep the current flowing, raising whatever voltage it takes.

If the switch opened in a microsecond, the formula would demand zero point one henries, times zero point six amps, divided by a millionth of a second: sixty thousand volts. It never gets there, because something gives first. The air across the opening switch contacts breaks down into an arc, pitting them a little every time. Or, if a transistor did the switching, the transistor breaks down, and dies.

That's why every relay, solenoid, and motor switched by a transistor has a flyback diode across it. When the switch opens, the diode gives the coil's current a loop to circulate in, and it dies away over a few time constants at barely a volt, instead of thousands.

## The spark plug, solved.

The ignition coil does on purpose what the flyback diode prevents. A few amps from the twelve volt battery build a field in the coil's primary winding, of relatively few turns. At the moment the spark is needed, the current is switched off abruptly, and the primary's self-induced voltage jumps far above twelve volts. The coil is also a transformer. Its secondary winding has thousands of turns on the same core, so the collapsing field induces a voltage many times higher again, and the plug fires at fifteen to forty kilovolts.

It's the mirror image of the camera flash. There, a capacitor filled slowly and emptied fast, to make a burst of current. Here, a coil fills slowly and is cut off fast, to make a burst of voltage.

## Inductors and AC.

The same push-back shapes how a coil treats AC. AC is a current that never stops changing, so the coil pushes back all the time. And the faster the AC alternates, the faster the current would have to change, and the harder the coil pushes back. An inductor's opposition to AC therefore rises with frequency, the opposite of a capacitor's, and it has its own name: inductive reactance. A coil passes D C freely and resists high frequencies, which is exactly what a choke is for. Paired with a capacitor, whose reactance falls with frequency, it forms a tuned circuit that responds strongly at just one frequency: the heart of every radio.

Side by side, the two parts mirror each other. A capacitor stores energy in an electric field, between plates; an inductor in a magnetic field, around a coil. A capacitor resists changes in voltage; an inductor, changes in current. Their energies are half C V squared, and half L I squared. Their time constants are R times C, and L over R. On steady D C, a charged capacitor blocks, while an inductor passes, being just wire. A capacitor's opposition to AC falls as frequency rises; an inductor's rises. And they combine in opposite ways: capacitors like resistors turned around, inductors exactly like resistors.

## What sets a coil's inductance.

For a coil of wire in air, three dimensions decide its inductance: the number of turns, the coil's diameter, and its length. Harold Wheeler published a formula in nineteen twenty-eight, for exactly the kind of single-layer coils radio builders wind, that gives the inductance from those three.

Turns: inductance goes with the square of the turns, because each turn both adds to the field, and sees all of it. Twice the turns in the same space gives four times the inductance.

Diameter: a wider coil encloses more field, so more inductance.

And length: spreading the same turns over a longer coil weakens the field each turn sees, so less inductance.

A twenty-turn coil, two and a half centimetres across and five long, comes to about four microhenries: a typical value for tuning circuits at shortwave radio frequencies. Twice the turns in the same space gives sixteen point one. Twice the diameter gives thirteen point six. And stretched to twice the length, two point two.

## Cores: concentrating the field.

Winding the coil on a magnetic core multiplies its inductance by concentrating the field: the same effect that made the nail a strong electromagnet. How much a material concentrates a field, compared with empty space, is its relative permeability. It's about five thousand for nearly pure iron; roughly ten to two thousand three hundred for nickel-zinc ferrites; and three hundred and fifty to twenty thousand for manganese-zinc ferrites. A core's shape, and any gap in it, reduce the effect in practice, but a cored coil can easily reach hundreds of times the inductance of the same coil in air.

Cores have limits. Iron wastes energy at high frequencies, so it's used at mains and audio frequencies, and ferrites take over at radio frequencies. And every core saturates. Push enough current through, and the core can't concentrate any more field: the inductance collapses, and the current shoots up. An inductor's datasheet gives its saturation current as carefully as its inductance.

## Inductors in series and parallel.

Inductors combine exactly like resistors, the reverse of capacitors. In series, they add: two twelve millihenry chokes in series make twenty-four. In parallel, they follow the resistor rule: two twenty millihenry inductors in parallel make ten.

Both rules hold only when each coil's field stays out of the other's. Mount two coils close together, side by side, and their fields couple: each induces a voltage in the other, and the totals change. Coupling is strongest when coils, or even two plain wires, are close and parallel. A transformer is coupling done deliberately; two wires running side by side in a cable, picking up each other's signals, is coupling done by accident.

## Kinds of inductors.

Inductors range from a few turns of bare wire to heavy iron-cored blocks, and the core decides most of the differences.

Air core. No core losses, and no saturation, but low inductance: nanohenries to tens of microhenries. For tuning circuits at radio frequencies, often wound by hand.

Ferrite rod and toroid. Ferrite concentrates the field with little loss at radio frequencies. A toroid, a ring core, keeps its field inside the ring, so it neither radiates nor picks up much from its neighbours. Ferrite rods are used in AM broadcast receiving antennas; toroids in radio-frequency filters and transformers.

Iron-core choke. Laminated iron, for big inductance at low frequencies: millihenries to henries. For smoothing power supplies, and filtering mains interference.

Moulded and chip inductors. Small fixed values on circuit boards. Moulded ones often carry colour bands, read like a resistor's, in microhenries. For filters, radio-frequency chokes, and switching power supplies.

Ferrite beads. A ferrite sleeve on a cable or a lead: a single "turn" through a lossy core. For soaking up radio-frequency noise on cables, while passing D C and low frequencies untouched.

And variable inductors. Wikipedia's Inductor article calls a ferrite core that screws in or out of the coil "probably the most common type of variable inductor today." A roller coil is an air-core coil with a small wheel riding along its wire, so turning a shaft changes how many turns are in the circuit. Slug cores trim tuned circuits; roller coils tune transmitter circuits and antenna matching at high power.

## Where you'll find them.

Every use comes back to one of the two ideas: resisting change, or storing energy in a field and releasing it.

Chokes and filters. Because a coil resists changing current, it smooths current in a power supply, and blocks radio-frequency noise from travelling along a cable, while passing D C.

Switching power supplies. Modern chargers and regulators switch a coil on and off tens of thousands of times a second, storing a little energy in its field each cycle, and releasing it at a different voltage. The camera flash's charger works this way.

Tuned circuits. A coil and a capacitor together pick one frequency out of many, from a radio's dial to its transmitter.

Relays, solenoids, and motors. These are inductors that do mechanical work, and every D C coil switched by a transistor needs a flyback diode.

And transformers and ignition coils: two coupled coils, sharing a changing field.

## Measuring inductance.

Most multimeters can't measure inductance. On the ohms range, they read only the resistance of the winding, which says nothing about the inductance: the hundred millihenry coil above reads twenty ohms, the same as a twenty ohm resistor. Measuring inductance takes an L C R meter, for inductance, capacitance, and resistance, or one of the inexpensive component testers that identify a part and measure it automatically. A continuity test is still useful: a coil that reads open has a broken winding.

## Safety: respect the kick.

Most inductors on a hobby bench are harmless, but the voltage a coil produces when its current is interrupted doesn't depend on the supply voltage: only on how much current was flowing, and how fast it stopped.

Fit a flyback diode, and don't hold the leads. Interrupting the current through a relay, motor, or solenoid coil produces a spike that destroys transistors and microcontroller pins, so fit a flyback diode across every coil you switch. A large coil disconnected by hand can deliver a sharp shock, even from a low-voltage supply, if you're holding its leads when the circuit breaks. Large iron-cored chokes and transformers also run hot under load. Ignition systems are in another class entirely: never touch the leads of a running engine, where the coil produces fifteen to forty kilovolts.

## Practice.

Six quick questions. Try each one before the answer.

Question one. The current through a fifty millihenry coil rises steadily from zero to two amps in a tenth of a second. What voltage does the coil produce while it does?

[pause 5]

Zero point oh five henries, times two amps over zero point one seconds: one volt. A steady one volt, pushing against the rising current for as long as it rises.

Question two. A two hundred millihenry coil has forty ohms of winding resistance, and is connected to twelve volts. What's the final current, and roughly how long until it gets there?

[pause 6]

The final current is twelve over forty: zero point three amps. The time constant is zero point two over forty, five milliseconds, so it's effectively there after five time constants: about twenty-five milliseconds.

Question three. What's the total of two twelve millihenry chokes in series? Of two twenty millihenry inductors in parallel, assuming their fields don't couple?

[pause 4]

Series: twelve plus twelve, twenty-four millihenries. Parallel: two equal inductors give half of one, ten millihenries. Inductors combine like resistors.

Question four. An air-core coil is rewound with twice as many turns, keeping the same diameter and the same length. What happens to its inductance?

[pause 4]

It roughly quadruples: inductance goes with the square of the number of turns. By Wheeler's formula, the example coil's four microhenries becomes sixteen point one.

Question five. A transistor switches a twelve volt relay coil, and works for a few minutes before failing. The circuit has no diode across the coil. What happened?

[pause 5]

Each time the transistor switched off, the coil's collapsing field produced a voltage spike far above twelve volts across the transistor, which exceeded its rating until it failed. A flyback diode across the coil, cathode to the positive supply, gives the current a safe path. The coil's reverse voltage is then held to one diode drop, under a volt, so the transistor sees only the supply plus that drop, about twelve point seven volts, instead of a spike of hundreds.

Question six. You want to stop radio-frequency noise travelling along a D C power lead to a radio, without blocking the D C. Should the part in series with the lead be an inductor or a capacitor?

[pause 5]

An inductor: a choke, or a ferrite bead. It passes D C with only its winding resistance, and its opposition rises with frequency, so it resists the noise. A capacitor in series would block the D C. Capacitors belong across the supply, from the lead to ground, where they short the noise away.

## Quick recap.

A coil resists change. Self-induction: a changing current makes a changing field, which pushes back on the current.

The voltage is L times the rate of change of current. One henry gives one volt at one amp per second, and steady current gives no voltage.

The time constant is L over R. Current builds to sixty-three percent in one time constant, and is effectively full in five.

The energy is half L I squared, stored in the field, and released when the current stops.

Stopping bites. A sudden stop makes a huge voltage. Fit a flyback diode; the ignition coil uses it on purpose.

What sets the inductance: turns, squared, diameter, and length. A magnetic core multiplies it, until it saturates.

Series adds, and parallel halves. Inductors combine like resistors, as long as their fields don't couple.

And opposition rises with frequency. A coil passes D C, and resists AC more as the frequency rises: a choke. With a capacitor, a tuned circuit.

[pause 1]

That completes Circuit Foundations. Capacitors, inductors, transformers, meters, and fuses each have their own symbols, and real circuits combine them all. Next comes How to Read a Schematic, which brings them together, and shows how to trace a complete circuit from the drawing.

That's the end of Inductors.
