---
title: Open Circuits, Short Circuits, and Fuses
source: src/content/electronics/open_short_fuses.md
---

Flux and Filament. Electronics, Circuit Foundations. Article eight: Open Circuits, Short Circuits, and Fuses.

[pause 1]

Two small glass fuses sit side by side. They're the same size, both rated for two amps, and to the eye they're identical: a thin wire inside a glass tube. But one is stamped thirty-two volts, and the other two hundred and fifty, and swapping one for the other is a real safety mistake. A strip of wire that melts when the current is too high shouldn't care about voltage at all.

Two ideas explain why it does.

First, current needs a complete loop. Break the loop anywhere, and nothing flows: an open circuit. A circuit with an unbroken path has continuity.

Second, a short circuit is a path that skips the load, and only the circuit's own small resistances limit the current through it. A fuse is a deliberate weak link, that opens the loop before that current can burn the wiring. And opening the loop safely is where voltage comes in.

The two fuses get explained in the second half, once it's clear what a fuse actually has to do.

## Idea one: a circuit must be a complete loop.

Charge isn't used up: every coulomb that leaves the battery has to come back. That only works if there's a complete path, out from one terminal, through the load, and back to the other. That path is a closed circuit.

Break it anywhere, and the current stops everywhere at once, because a loop with a gap in it isn't a loop. That's an open circuit. Sometimes the break is deliberate: a switch is a device for opening a circuit on purpose. Sometimes it's a fault, like a wire broken inside its insulation, or a corroded battery contact.

Picture three battery-and-lamp circuits. Closed: a complete loop, and the lamp is lit. Open: a break in the wire, and the lamp is dark. Short: a wire connects across the lamp, so current bypasses it. The lamp is dark, while the short wire glows hot. Only the first one does what was intended.

## Continuity: testing for a complete path.

A path with no breaks in it has continuity. Checking for it is one of the most useful things a multimeter does. Is this wire intact? Is this switch actually closing? Is this fuse blown?

On its continuity setting, marked with a sound-wave symbol, a multimeter sends a small current through whatever its probes touch, and beeps if the resistance is very low. A good wire reads a fraction of an ohm, and beeps. A broken one reads O L, "over limit": the resistance is too high to measure, which is the meter's way of saying open circuit.

Like a resistance measurement, a continuity test only works on unpowered circuits.

Safe: testing wires, switches, and fuses for continuity with the power off. A fuse that reads O L is blown.

Caution, because it can damage the meter: testing continuity on a powered circuit. The meter's resistance input isn't built for an outside voltage. Disconnect power first.

## Idea two: short circuits, and the fuses that stop them.

An open circuit is a failure of too little current. The opposite failure, far more dangerous, is too much.

## What a short circuit really is.

A short circuit is an unintended path with very low resistance, between two points that shouldn't be connected: typically straight from one side of the supply to the other, skipping the load. It's a parallel path, and side-by-side conductances add. A short's conductance is so large that it takes nearly all the current, and the lamp it bypasses goes dark.

Ohm's Law says the current through it is the voltage divided by the resistance, and a short's own resistance is close to zero. What limits the current isn't the short; it's everything else in the loop: the wires, and above all, the source's own internal resistance. Every real battery behaves like a perfect voltage source, with a small resistor hidden inside it.

Energizer's datasheet gives a fresh double A cell a hundred and fifty to three hundred milliohms of internal resistance. Short it with a wire, and the current is roughly one and a half volts over zero point three ohms, five amps, to one and a half volts over zero point one five ohms, ten amps. That's hundreds of times what a typical circuit draws: enough to make the wire and the cell hot within seconds. Batteries with lower internal resistance deliver far more. A car battery can push hundreds of amps through a dropped wrench, and a shorted lithium cell can start a fire.

## The fuse: a planned weak link.

The answer to a short is to make sure the circuit opens itself before the wiring overheats. A fuse is a short strip of metal designed to be the weakest part of the circuit. Enough current heats it to melting, the strip breaks, and the circuit becomes an open circuit, on purpose.

Fuses go as close to the source as possible, so that everything downstream is protected, and in the positive lead. In a D C circuit whose negative side is grounded, a fuse in the negative lead would leave every wire still connected to the positive terminal when it blew. And a short from the positive wire straight to a grounded chassis would never pass through it at all. In a schematic, a fuse is drawn as a small rectangle, or a wavy line, in series with the circuit, first in line, right at the battery, so every wire after it is protected.

Every fuse carries three ratings, and each one answers a different question.

The current rating: the current it's designed to carry continuously without melting. Littelfuse's design guide recommends running a fuse at no more than about seventy-five percent of its rating, so a ten amp fuse shouldn't normally carry more than seven and a half amps. Ratings are set at twenty-five degrees Celsius; in a hot enclosure, a fuse melts sooner.

The voltage rating: the subject of the opening puzzle, coming up next.

And speed: how fast it reacts to an overload. Fuses come as very fast-acting, fast-acting, and slow-blow, or time-lag. A slow-blow fuse has extra thermal mass, so it can ride through a brief start-up surge, like the inrush current of a cold filament, while still blowing on a sustained fault.

## The voltage rating, solved.

When a fuse element melts, the circuit doesn't open instantly. As the gap first appears, the voltage across it can be high enough to keep current jumping across as an arc: a spark that ionizes the air or metal vapour into a conductor, exactly the breakdown described in Conductors, Insulators, and Semiconductors. A fuse blows in four stages: normal, with a cool element; overload, with the element glowing; melting, where a gap opens, and an arc jumps across it; and open, where the arc has died, and the circuit is broken. The arc in the third stage is what the voltage rating is about.

The higher the circuit's voltage, the harder the arc is to put out. A fuse's voltage rating is the highest circuit voltage at which it's guaranteed to extinguish that arc, and safely interrupt its rated short-circuit current. The standard ratings for small fuses are thirty-two, sixty-three, a hundred and twenty-five, two hundred and fifty, and six hundred volts.

That's the opening puzzle solved. The two fuses carry current identically; the difference only appears in the moment they blow. The thirty-two volt fuse is built for a car's twelve volt system, and may not reliably break a hundred and twenty volt mains fault: the arc could keep burning inside it. A two hundred and fifty volt fuse can stand in for a thirty-two volt one of the same current, speed, and size, but never the other way round.

## Fuses and circuit breakers.

A circuit breaker does the same job as a fuse, but resets instead of melting. An overload trips a switch, which can be closed again once the fault is fixed. Household circuits use breakers, typically rated at fifteen or twenty amps. Both protect the wiring from overheating. Neither trips fast enough, or at a low enough current, to protect a person touching a live wire.

## Safety: respect the fuse.

A blown fuse is the circuit telling you something went wrong. Treat it as a symptom, not the problem.

Never up-rate or bypass a fuse. Replace a blown fuse only with the same current rating, the same or higher voltage rating, and the same speed. A fuse with a higher current rating lets a fault draw enough current to overheat the wiring and start a fire before it blows. A strip of foil or wire in place of a fuse removes the protection entirely. If a new fuse blows straight away, there's a short circuit to find before anything else.

Fuses inside mains-powered equipment add a second hazard. The equipment can still hold dangerous voltages, and capacitors inside can stay charged after it's unplugged. Disconnect mains-powered equipment from the outlet before opening it to replace a fuse, and leave the inside of anything that runs on mains to someone trained for it. Every project in this section runs at low voltage, from batteries, U S B, or a bench power supply.

## Practice.

Six quick questions. Try each one before the answer.

Question one. A radio is connected to a power supply. The moment the supply is switched on, its fuse blows. What kind of fault does that point to?

[pause 4]

A short circuit. A fuse that blows immediately is seeing a very large current, which means a very low-resistance path somewhere across the supply: a pinched lead, reversed or crossed wires, or a failed part inside the radio. Find it before fitting another fuse. One exception to rule out first: inrush. Equipment with large filter capacitors draws a brief surge as they charge, and a fast-acting fuse can blow on that surge with nothing wrong. If the radio measures no short, and its manual specifies a slow-blow fuse, the wrong fuse type is the fault.

Question two. A circuit specifies a five amp fuse. Why is fitting a ten amp fuse dangerous?

[pause 4]

The fuse is chosen to blow before the wiring overheats. With a ten amp fuse, a fault can draw up to ten amps, far more than the circuit was designed for, without the fuse opening. The wiring or a component can overheat and start a fire before the fuse protects anything.

Question three. Why does a fuse carry a voltage rating at all?

[pause 4]

When the element melts, an arc can form across the gap. The voltage rating is the highest circuit voltage at which the fuse is guaranteed to put that arc out, and break the circuit safely. Above it, the arc may keep conducting.

Question four. A three amp fuse protects a project in a room-temperature enclosure. Using Littelfuse's seventy-five percent guideline, what's the most current the project should normally draw?

[pause 4]

Three amps times zero point seven five: two point two five amps. If the project normally draws more than that, it needs a larger fuse, and wiring rated to match, not a fuse that's being run close to its limit.

Question five. A multimeter on its continuity setting reads O L across a fuse. What does that mean?

[pause 3]

O L means the resistance is too high to measure. There's no continuity, so the fuse is an open circuit: it's blown.

Question six. A small battery is nine volts, with an internal resistance of one and a half ohms. Roughly how much current flows if its terminals are shorted?

[pause 4]

Only the internal resistance limits it: nine divided by one and a half is six amps. That's far more than the battery is designed to deliver, which is why shorted batteries get hot.

## Quick recap.

Closed and open: current needs a complete loop, and a break anywhere stops it everywhere.

Continuity is an unbroken path. The meter beeps on a good path, and reads O L on an open one.

A short circuit is a low-resistance path that skips the load. Only the wires and the source's internal resistance limit it.

A fuse's current rating: carry no more than about seventy-five percent of it, and never fit a higher rating.

Its voltage rating is the highest voltage at which the fuse can safely put out the arc. Equal or higher is fine; lower is not.

And its speed: fast-acting for sensitive parts, slow-blow to ride through switch-on surges.

[pause 1]

Every circuit so far has run on steady current from a battery. Next comes AC versus D C, which covers the other kind: the current that reverses sixty times a second in every wall outlet.

That's the end of Open Circuits, Short Circuits, and Fuses.
