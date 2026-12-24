---
title: "Magnetism and Electromagnetism: Fields, Poles, and Coils"
source: src/content/electronics/magnetism.md
---

Flux and Filament. Electronics, Circuit Foundations. Article ten: Magnetism and Electromagnetism. Fields, Poles, and Coils.

[pause 1]

Wrap insulated wire around an ordinary steel nail, connect the two ends to a battery, and the nail picks up paper clips. Disconnect the battery, and the clips drop. There's no magnet anywhere in the setup: just a nail, some wire, and a battery.

Two ideas explain where the magnet came from.

First, magnets surround themselves with a field. It has a north pole and a south pole, it can be mapped with lines, and like poles repel, while unlike poles attract.

Second, electricity and magnetism are the same force. A current makes a magnetic field, and a changing magnetic field makes a voltage. Those two facts run electromagnets, motors, generators, transformers, and, in the end, radio.

## One of four forces.

Physics recognizes four fundamental forces: gravity; the strong and weak nuclear forces, which only act inside atoms; and electromagnetism. The attraction between electrons and the nucleus is electromagnetism, and so is the pull of a fridge magnet. They look like different forces, but they're two faces of one, and the second half of this article shows how they connect.

## Idea one: magnets and their fields.

The space around a magnet, where its force can be felt, is its magnetic field. The field can't be seen, but it can be mapped. Iron filings sprinkled around a magnet line up into curves, and a small compass placed anywhere in the field points along them. Those curves are drawn as field lines.

Field lines follow a few rules. They leave the north pole and enter the south pole, outside the magnet, and run on through the magnet to form closed loops. They never cross. And they crowd together where the field is strong, which is why a magnet is strongest at its poles.

Poles always come in pairs. Cut a bar magnet in half, and you don't get a separate north and south: you get two smaller magnets, each with both poles.

## Like poles repel, unlike poles attract.

Bring two magnets together, and their fields interact. A north pole facing a south pole pulls the magnets together; two of the same pole push them apart.

That rule hides a twist. A compass needle is a small magnet, and the end marked N points north. Since unlike poles attract, the pole of the Earth near the geographic North Pole must be a magnetic south pole. The names are older than the physics.

## Kinds of magnets.

Magnets come in three broad kinds, defined by whether their magnetism lasts.

Permanent magnets keep their magnetism for years in normal use, though heat and strong opposing fields can weaken them. Ferrite, or ceramic, magnets are cheap, and common in fridge magnets and loudspeakers. Alnico, made of aluminum, nickel, and cobalt, was common in older equipment. And neodymium magnets are the strongest ordinary magnets made. Magnetic materials divide into "soft" ones, like annealed iron, which can be magnetized but don't tend to stay magnetized, and "hard" ones, which do. Permanent magnets are made from the hard kind, which is why one is far more likely to be steel than brass, copper, or aluminum, none of which is magnetic at all.

Temporary magnets are materials like soft iron and steel, that become magnetic while they sit in a field, then mostly lose it when the field is taken away. A nail stuck to a magnet can pick up a paper clip of its own.

And electromagnets are coils of wire carrying current, usually around an iron core. Their strength can be turned up, down, or off with the current. The second half of this article explains them.

## How strong is a field?

Field strength is measured in tesla, a large unit. Everyday fields are usually given in millitesla, or microtesla. The Earth's field is thirty-one to fifty-eight microtesla. A fridge magnet, one to ten millitesla. A small neodymium magnet, near a tenth of a tesla. A loudspeaker's magnet gap, one to two point four tesla. And an M R I scanner, one and a half to seven tesla. From the Earth's gentle field to a hospital scanner, a range of about a hundred thousand times.

## Idea two: electricity and magnetism are one force.

The connection between electricity and magnetism was found by accident. In eighteen twenty, the Danish physicist Hans Christian Ørsted noticed that a compass needle swung when he switched on a current in a nearby wire. A current makes a magnetic field.

## A current makes a field.

The field around a straight wire forms rings, centred on the wire. Its direction follows the right-hand rule: point your right thumb along the conventional current, and your fingers curl the way the field circles.

One wire's field is weak, but winding the wire into a coil adds every turn's rings together, and the result is a field shaped exactly like a bar magnet's, with a north end and a south end. Put an iron core inside, and the iron's own magnetism lines up with the coil's field, and multiplies it many times over. That's an electromagnet, and it's the nail puzzle solved.

The magnet was the current all along. The coil of wire made a field the moment current flowed, the steel nail concentrated it, and opening the switch stopped the current and the field together. More turns, more current, or a better iron core all make an electromagnet stronger.

Electromagnets are everywhere a magnet needs to be switched.

Relays use a small current in a coil to pull a switch closed, so a small signal can control a large load.

Motors use electromagnets pushing against permanent magnets, or each other, to turn a shaft. A stepper motor switches its coils in sequence to turn in small, fixed steps, so a C N C router's controller can track each axis by counting them.

And loudspeakers push a coil back and forth against a permanent magnet, in time with the audio signal.

## A changing field makes a voltage.

In eighteen thirty-one, Michael Faraday found the reverse. A magnetic field can push a current, but only when it's changing. Move a magnet into a coil, and a meter connected to the coil swings. Hold the magnet still, and the meter reads zero. Pull it out, and the meter swings the other way. This is electromagnetic induction. Change, not presence: only a changing field induces a voltage.

Induction is what makes a generator work. A loop turning between magnet poles sees the field through it keep changing as it turns, so a voltage keeps being induced, first one way, and then the other. That's alternating current.

## Transformers.

Induction also lets two coils share energy without touching. Wind two coils on one iron core, and feed AC into the first, the primary. Its constantly changing field circulates through the core, and induces a voltage in the second coil, the secondary.

Every turn of each coil sees the same changing field, so the voltages are in the same ratio as the number of turns. The voltage ratio follows the turns ratio.

A transformer with ten times as many turns on its primary steps a hundred and twenty volts down to twelve. Turn it around, and it steps voltage up instead, which is how the grid reaches the high voltages needed for long lines. A steady D C current makes a steady field, which induces nothing, which is why transformers only work on AC.

In a schematic, a transformer is two coils, with two straight lines between them for the iron core.

## Current and power.

A transformer can't create energy, so stepping the voltage down must step the current up. In an ideal transformer, the power in equals the power out, and the currents go the opposite way to the voltages.

Take a ten to one transformer. It delivers twelve volts at five amps to its load, sixty watts, while drawing only half an amp at a hundred and twenty volts from the wall: also sixty watts. Same sixty watts on both sides; voltage and current trade places. That's why a transformer's size is set by the power it handles, and why its rating is given in volt-amperes, the product of its voltage and current.

The same trade changes how a load looks from the other side. The two point four ohm load on the secondary draws half an amp at a hundred and twenty volts from the primary, so the wall sees two hundred and forty ohms: a hundred times more, the turns ratio squared. That apparent resistance of a load seen through a transformer, or of anything carrying AC, is called its impedance. The load referred to the primary is the turns ratio squared, times the secondary load. Transformers use this to make a load look like the resistance a source wants to drive, which is how audio amplifiers drive loudspeakers, and how radio antennas are matched to their cables.

## Where the losses go.

Real transformers lose a little energy on the way through, as heat, in four ways. Every loss ends as heat, which is why a working transformer is warm.

Copper loss: the windings are wire, and wire has resistance, so current through them makes heat that grows with the current squared.

Eddy currents: the iron core is a conductor too, and the changing field induces loops of current inside it. Building the core from thin, insulated sheets, called laminations, breaks those loops up. Thinner laminations reduce losses, but are more laborious and expensive to construct.

Hysteresis: the core's magnetism reverses every half-cycle, and each time the field is reversed, a small amount of energy is lost.

And leakage flux: some of the field misses the second winding, and does no useful work.

None of these is large in a well-made transformer. Typical distribution transformers are ninety-eight to ninety-nine percent efficient.

## Kinds of transformer.

The same two-winding idea comes in a few arrangements worth recognizing. Two separate windings isolate; one shared winding doesn't.

An isolation transformer is a one to one transformer used for safety. The output has the same voltage as the input, but there's no conductive path between source and load, so touching one side of the output while standing on the ground doesn't complete a path back through the mains.

A centre-tapped secondary has a connection halfway along it, giving two equal voltages either side of the tap, which some full-wave rectifiers use.

Multiple windings: one primary can feed several secondaries at different voltages, each isolated from the others.

An autotransformer is a transformer with only one winding, with the output taken from a tap partway along. It's smaller and cheaper, but it gives no isolation at all.

A variac is a variable autotransformer, whose sliding contact runs along the winding, giving a smoothly adjustable AC voltage. It's a repair-shop tool, for testing equipment at different voltages, and being an autotransformer, it doesn't isolate either.

And a toroidal transformer is wound on a ring-shaped core, which keeps nearly all its field inside the ring, so it leaks less field, and less interference, into the circuits around it.

An autotransformer or variac is not isolated. Because input and output share one winding, an autotransformer's output is connected to the mains, and a failure in one can apply the full input voltage to the output. Never treat a variac's output as safer than the wall outlet it plugs into.

## From fields to radio.

A current makes a magnetic field; a changing magnetic field makes a voltage. In eighteen sixty-five, James Clerk Maxwell worked out that changing electric and magnetic fields can keep generating each other, and travel through space on their own, at the speed of light. In eighteen eighty-seven, Heinrich Hertz, the man the unit of frequency is named after, made and detected those waves in his laboratory. They're radio waves: electromagnetism set loose from the wire. The Radio section picks up the story from there.

## Safety: strong magnets.

Small, powerful magnets, like the neodymium magnets used in craft projects and magnet sets, are a real hazard around children.

Swallowed magnets are a medical emergency. Health Canada warns that swallowing small, powerful magnets can cause severe injury or death, with children under ten most at risk. Two or more swallowed magnets can attract each other through the walls of the intestines, and tear them. Keep loose small magnets away from children, and get medical help immediately if one may have been swallowed.

Larger neodymium magnets carry their own risks. Strong magnets snap together hard enough to pinch skin painfully, and can shatter into sharp shards when they collide. Magnet suppliers also warn to keep them away from pacemakers and other implanted medical devices, and from the magnetic stripes on cards.

## Practice.

Nine quick questions. Try each one before the answer.

Question one. A magnet's north pole is brought near another magnet's north pole. What happens?

[pause 3]

They repel. Like poles push apart; only unlike poles, north and south, attract.

Question two. A bar magnet is cut in half across its middle. How many poles does each half have?

[pause 3]

Two. Each half is a complete magnet, with its own north and south pole. Poles always come in pairs.

Question three. Name three ways to make the nail electromagnet stronger.

[pause 4]

Use more turns of wire; more current, within what the wire and battery can safely handle; and a better iron core. Each one increases the field.

Question four. A strong magnet sits motionless inside a coil connected to a meter. What does the meter read, and why?

[pause 4]

Zero. Induction needs a changing field. A stationary magnet makes a steady field, which induces no voltage.

Question five. A transformer has six hundred turns on its primary, and thirty on its secondary. With a hundred and twenty volts AC on the primary, what's the secondary voltage?

[pause 5]

A hundred and twenty, times thirty over six hundred: six volts AC. The ratio is twenty to one, so the voltage steps down twenty times.

Question six. Why won't a transformer step down the twelve volts D C from a car battery?

[pause 4]

Steady D C makes a steady magnetic field in the core, and a steady field induces no voltage in the secondary. A transformer needs a changing current, which is why it works on AC.

Question seven. A transformer steps a hundred and twenty volts down to twelve, and draws half an amp from the wall. Ignoring losses, how much current can its secondary deliver?

[pause 5]

Power in equals power out. A hundred and twenty volts times half an amp is sixty watts, so the secondary delivers sixty watts divided by twelve volts: five amps. The voltage went down ten times, so the current went up ten times.

Question eight. A transformer with a one to five turns ratio steps a voltage up, and delivers fifty milliamps to its load. Ignoring losses, what current does its primary draw?

[pause 5]

The voltage goes up five times, so the current on the primary side is five times the secondary current: five times fifty milliamps, two hundred and fifty milliamps.

Question nine. A variac and a one to one isolation transformer both deliver a hundred and twenty volts AC. Which one isolates its output from the mains, and why?

[pause 4]

The isolation transformer. Its two windings share only the magnetic field, with no conductive path between them. A variac is an autotransformer: one winding, with input and output connected through it.

## Quick recap.

Fields and poles: field lines leave north and enter south, never cross, and crowd where the field is strong.

Attract and repel: unlike poles attract, and like poles repel. Poles always come in pairs.

Kinds of magnets: permanent, like ferrite, alnico, and neodymium; temporary, like soft iron; and electromagnets.

A current makes a field: Ørsted, eighteen twenty. A coil with an iron core is an electromagnet.

A changing field makes a voltage: Faraday, eighteen thirty-one. Induction runs generators and transformers.

And transformers: the voltage ratio equals the turns ratio, the current ratio is the inverse, and power in equals power out. AC only.

[pause 1]

With electricity and magnetism joined, Series and Parallel Circuits returns to building real circuits from several components.

That's the end of Magnetism and Electromagnetism.
