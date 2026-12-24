---
title: "How to Read a Schematic: Symbols and Circuit Diagrams"
source: src/content/electronics/reading_schematics.md
---

Flux and Filament. Electronics, Reading Circuits. Article one: How to Read a Schematic. Symbols and Circuit Diagrams.

[pause 1]

To a newcomer, a schematic in a datasheet or project tutorial looks like hieroglyphics: a tangle of zig-zags, lines, triangles, and arrows. It's tempting to skip it, and copy the photo of someone's breadboard instead.

That photo shows where the parts happen to sit. A schematic is a map of the circuit. Like a subway map, it throws away the physical layout, which wire runs where, how long each leg is, and keeps only what matters: what connects to what. Once you can read it, a schematic tells you more about a circuit, faster, than any photograph, and it's the same language in every textbook, datasheet, and tutorial in the world.

This article teaches that language: the handful of symbols you'll meet first, the one rule about wires that trips up every beginner, and how to trace current through a complete circuit. It's a visual subject, so the article's two symbol charts are worth having open while you listen.

## Why schematics exist.

Picture a photograph of a finished breadboard: a dozen jumper wires crossing each other, components at odd angles, half of them hidden behind the others. Now try to answer a simple question from it. Is this resistor connected to the positive rail, or the negative one? A rail is a supply line that many parts connect to. It means squinting, and tracing wires with a finger, and still possibly getting it wrong.

A schematic removes all of that. It uses a fixed symbol for each component, and clean straight lines for the connections between them. The layout on the page has nothing to do with the layout on the bench: a resistor drawn on the left might sit on the right of the breadboard. What the schematic promises is only this: if two things are joined by a line, they are electrically connected. That single guarantee is what makes a circuit readable.

## The symbols you'll meet first.

Electronics has hundreds of symbols, but a dozen cover almost any beginner circuit, so knowing these twelve on sight means most schematics read at a glance, instead of with a lookup chart. It helps to group them by what they do.

First, the passive components, which shape current and voltage without needing power of their own.

The resistor is the zig-zag. It limits current.

The capacitor is two parallel lines. It stores charge, and a curved line means it's polarized.

The potentiometer is a resistor with an arrow pointing at it: an adjustable resistor, the part behind most volume knobs.

And the inductor is a coil. It stores energy in a magnetic field.

Second, power and connections, which define where energy enters, and how the circuit is switched.

The battery is a set of alternating long and short lines: the voltage source. The longer line is positive.

Ground is a stack of shrinking lines: the zero volt reference every voltage is measured against.

The switch is a line that lifts away to break the circuit. It opens and closes the path.

And the pushbutton is a switch that only closes while you hold it down.

Third, the semiconductors, which steer current in ways the passives can't.

The diode is a triangle pointing into a bar. Current flows one way only, in the triangle-to-bar direction.

The L E D is a diode that emits light, shown by two small arrows.

And the transistor is the symbol with three legs: an electronic switch or amplifier. For now, just recognize it.

Polarity symbols point somewhere for a reason. Some symbols have a built-in direction: the L E D's arrows, the diode's bar, the battery's long line, the polarized capacitor's curved plate. Installing a polarized component backwards means, at best, the circuit doesn't work, and at worst, the part is destroyed, or, with electrolytic capacitors, vents or bursts. When a symbol shows an orientation, the real component has one too. Always match them.

## More symbols you'll meet.

The Circuit Foundations articles add a second set: meters, an AC source, protection, and the transformer.

A circle with a letter in it is a meter: V for a voltmeter, A for an ammeter, and the Greek omega for an ohmmeter. A circle with a wave in it is an AC source. A circle with a loop inside is a lamp. A fuse is a small rectangle, or a wavy line, in series with the circuit. A single cell is one long and one short line. A variable resistor has an arrow drawn through it. And an iron-core transformer is two coils, with parallel lines between them for the core.

One more is worth knowing early. Drawings made to the international standard from the International Electrotechnical Commission, common in Europe and in plenty of Canadian and textbook material, draw a resistor as a plain rectangle, instead of a zig-zag. Both mean exactly the same thing.

## Wires: connected, or just crossing?

This is the rule that trips up every beginner.

On a busy schematic, lines have to cross each other. Two crossing lines might be joined into one connection, or they might be two separate wires passing over each other, like a highway overpass. How do you tell them apart? A dot.

A filled dot at a junction means the wires are electrically joined, so current can move between them. No dot means the wires merely cross on the page. Miss the distinction, and you'll read a circuit completely wrong, imagining connections that aren't there, or missing ones that are.

When in doubt, look for the dot. If a schematic seems to make no sense, check every crossing. Reading a dotless crossing as connected is one of the most common beginner mistakes. Careful drafters avoid the ambiguity entirely: they never join four wires at one point, and stagger junctions into T-shapes instead.

## Reading a complete circuit.

Put the symbols and the wire rule together, and you can read a whole circuit. Here's one of the simplest there is: a single L E D lit from a battery. A five volt battery on the left, a three hundred and thirty ohm resistor along the top wire, and an L E D on the right, all joined in a single loop.

Read it the way current flows. Start at the battery's positive terminal, the longer line, and follow the wire.

Current leaves the positive terminal, and travels along the top wire.

It reaches the three hundred and thirty ohm resistor, which limits how much current can flow, and protects the L E D from the full force of the supply.

It continues down through the L E D, which lights up as current passes through it in its forward direction, anode to cathode.

And it returns along the bottom wire to the battery's negative terminal, completing the loop.

That's the whole skill. Every circuit, no matter how dense, is read the same way: find the source, follow the connections, and name each symbol as you pass through it. A complicated schematic is just many small loops like this one, sharing the same source and ground.

This is a series circuit, one single path, and the schematic makes that obvious at a glance: there's only one loop to follow. You'll trace this very resistor-and-L E D loop again, when a microcontroller pin drives an L E D in Digital Pins.

## A schematic is not a map of your breadboard.

One more thing to keep straight. A schematic shows the electrical connections, what joins to what, and says nothing about where components physically go on a breadboard. The resistor drawn along the top of the diagram doesn't belong at the "top" of anything. It just has to sit electrically between the battery and the L E D.

Turning a schematic into a built circuit is a separate skill: deciding which holes and rails each leg goes into. That's what a breadboard is for, and it's covered in Breadboards, among the practical tools. Read the schematic to understand the circuit; use the breadboard to build it.

## Practice.

Three quick questions. Try each one before the answer.

Question one. Two wires cross in the middle of a schematic. There's no dot where they meet. Are they electrically connected?

[pause 3]

No. With no dot at the crossing, the wires simply pass over each other: two separate wires. A dot would be required to join them.

Question two. You see a triangle pointing into a flat bar, with two small arrows pointing away from the triangle. What is it, and does its orientation matter?

[pause 4]

It's an L E D, a light-emitting diode: the arrows show it gives off light. And yes, orientation matters. Like any diode, it conducts in one direction only, triangle to bar. Installed backwards, it won't light.

Question three. In the L E D circuit, starting from the battery's positive terminal, list the components current passes through, in order, before returning.

[pause 4]

Positive terminal, then the three hundred and thirty ohm resistor, then the L E D, then back to the negative terminal. One single loop, so it's a series circuit: the same current flows through every component.

## Quick recap.

A component symbol is a fixed shape, a zig-zag, a coil, a triangle, and it tells you which component sits at that point.

A line is a wire between symbols. Those points are electrically connected.

A dot at a crossing means the crossing wires are joined. No dot means they're not connected.

Polarity marks, the L E D's arrows, the diode's bar, the battery's long line, mean the component has a required orientation.

And the whole diagram, loops from source back to source, shows the electrical structure, not the physical layout.

[pause 1]

You can now read the language every circuit is documented in. From here on, every new component comes with a symbol, and each new schematic will read a little faster than the last. The section continues with Components, starting with Resistor Colour Codes.

That's the end of How to Read a Schematic.
