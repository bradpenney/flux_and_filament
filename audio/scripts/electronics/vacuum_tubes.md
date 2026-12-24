---
title: "Vacuum Tubes: Electrons Across Empty Space"
source: src/content/electronics/vacuum_tubes.md
---

Flux and Filament. Electronics, Components. Article six: Vacuum Tubes. Electrons Across Empty Space.

[pause 1]

The twelve eh X seven is a small glass tube that R C A released in nineteen forty-seven, the same year the transistor was invented. It's still in production. Before it amplifies anything, its heater draws three hundred milliamps at six point three volts, nearly two watts spent just keeping it hot, and it wants up to three hundred volts on one of its electrodes. A transistor doing a similar job needs no heater, runs from a few volts, and costs a fraction as much. Yet new guitar amplifiers are still built around twelve eh X sevens, and high-power radio transmitters still use tubes.

Two ideas explain how a tube works, and why it has outlived its replacement in a few places.

First, heat boils electrons off a metal surface, and a positive electrode collects them across a vacuum. That alone makes a one-way valve for current: a diode, built from empty space instead of silicon.

Second, a wire mesh placed in the electrons' path controls the stream with voltage. A small voltage on the mesh, the grid, controls a much larger current, which makes the tube an amplifier, and one that behaves very like a field-effect transistor.

The second half explains why anyone still chooses one.

## Inside a tube.

A vacuum tube is a set of metal electrodes sealed inside a glass or metal shell, the envelope, with the air pumped out. The triode, named for its three electrodes, is the classic arrangement, nested like the layers of an onion. From the centre outward: heater, cathode, grid, plate, and the vacuum around them all.

The heater is a filament, like a light bulb's, that heats the cathode. In older tubes, and many power tubes, the filament is the cathode: a directly heated cathode. Most small tubes use a separate heater inside a cathode sleeve: indirectly heated.

The cathode is the electrode that emits electrons. Oxide-coated cathodes work at about seven hundred degrees Celsius: a dull red glow.

The grid is a fine wire mesh or helix between cathode and plate, close to the cathode. It's the control electrode.

The plate, also called the anode, surrounds the rest and collects the electrons. It runs at the highest positive voltage in the tube, typically hundreds of volts.

And the envelope holds a vacuum.

## Idea one: electrons boiled into empty space.

Metals are full of free electrons, but at room temperature, they can't escape the surface. Heat the metal enough, and the fastest ones do, the way the fastest water molecules escape a pot as steam. That's thermionic emission, and Thomas Edison noticed its effect in eighteen eighty-three, while experimenting with light bulbs: current could flow across the vacuum from a hot filament to a separate metal plate, but only one way.

Once electrons have left the cathode, what happens next depends on the plate's voltage.

With the plate positive, it attracts the electrons, and they cross the gap. Current flows.

With the plate negative, it repels them, and they hang in a cloud near the cathode. No current flows.

The cold plate can't emit electrons of its own, so nothing can ever flow the other way. A two-electrode tube is a diode, exactly the one-way valve from Diodes and L E Ds, with the same names for its ends: current enters at the anode, the plate, and the cathode is where electrons come from. John Ambrose Fleming built the first practical one in nineteen oh four, to detect radio signals, and called it a valve, which is still the British name for a tube.

A definition. Thermionic emission is the release of electrons from a surface heated enough that some of its electrons have the energy to escape. It's why a tube needs a heater, and why nothing happens until the cathode has warmed up.

## Why the vacuum.

The electrons have to cross the gap without hitting anything. Air in the way would scatter them, and at the voltages tubes use, collisions knock electrons off gas molecules, ionizing the gas. Early tubes with leftover gas showed a blue glow once the plate voltage passed about sixty volts. A hot filament in air also burns out, just as a light bulb's does. Pumping the envelope down to a hard vacuum solves both. That's what's inside: nothing.

## Idea two: a grid that controls the stream.

In nineteen oh six, Lee de Forest added a third electrode between cathode and plate, a bent wire he called a grid, and patented the result as the Audion, in January nineteen oh seven. Three electrodes, one grid: a triode.

The grid sits much closer to the cathode than the plate does, so its voltage has an outsized effect on the electrons just leaving the cathode. Held slightly negative relative to the cathode, it repels some of them, and lets the rest through its gaps to the plate. Make it more negative, and fewer get through. Make it negative enough, and none do: the tube is cut off. The grid doesn't supply the current; it only decides how much of the cathode's stream reaches the plate.

Two details make this an amplifier.

The output current flows between cathode and plate. The grid only steers it. Because the grid is kept negative, it repels electrons rather than collecting them, so it draws almost no current itself.

And a small grid voltage controls a large plate current. A tube's amplification factor, written with the Greek letter mu, says how much more effective the grid is than the plate: a change of one volt on the grid moves the plate current as much as a change of mu volts on the plate would. The twelve eh X seven's is about a hundred.

Wire the plate to the high-voltage supply through a resistor, and the changing plate current becomes a changing voltage across that resistor: a much bigger copy of the signal on the grid. In the schematic symbol, a triode is a circle containing a heater, a cathode, and a plate, with a dashed line for the grid between them. The high-voltage supply is still called B plus, from the days when it came from a "B" battery.

## More grids: tetrodes and pentodes.

The triode's plate and grid sit close enough to act as a small capacitor, which limits how well it works at high frequencies. Adding a second grid, the screen grid, makes a four-electrode tetrode. A third, the suppressor grid, makes a five-electrode pentode. Each name counts the electrodes: cathode, plate, and one, two, or three grids. They're refinements of the triode's idea, not different ones.

## The tube and the transistor.

Transistors do the same job as tubes, with no heater and no vacuum, and they replaced tubes almost everywhere within a couple of decades of nineteen forty-seven. But one family is a close cousin.

A bipolar transistor is controlled by a current into its base. A triode is controlled by a voltage on its grid, which draws almost no current, and that's how a field-effect transistor works too. The match is closest with the junction F E T. Its channel conducts with zero volts on the gate, and making the gate more negative pinches it off, exactly as a more negative grid cuts off a triode. Cathode, grid, and plate line up with source, gate, and drain. Same three roles, same control by voltage, very different power bills.

Both tubes and transistors can amplify, and both can switch. What separates them is everything around the job. A tube needs heater power and a warm-up, high voltages, and a glass envelope that can break, and it wears out as its cathode loses the ability to emit. In one summary's words, semiconductors are "smaller, safer, cooler, and more efficient, reliable, durable, and economical."

## Why tubes are still made.

So why is the twelve eh X seven still in production? Because there are jobs a tube still does better, or that people prefer it for.

High power at high frequency. A tube has no semiconductor junction to overheat or break down, and it handles high voltages and high power. Triodes are still used in high-power amplifiers for radio transmitters, and in industrial radio-frequency heating.

Guitar and hi-fi amplifiers. Musicians and audiophiles prize how tube amplifiers sound, especially pushed hard. The twelve eh X seven stays in production mainly for guitar amplifiers' preamp stages.

Microwave ovens. The magnetron that generates a microwave oven's power is a vacuum tube, one that turns a high voltage and a strong magnetic field into microwaves. There's one in nearly every kitchen.

And history, and old equipment. Radios, televisions, and amplifiers from before the nineteen sixties are tube equipment, and restoring them is a hobby of its own.

That's the opening puzzle solved. For small signals, a transistor wins on every count, but when the job is large power, or a particular sound, a tube can still be the right part.

The history in short: eighteen eighty-three, the Edison effect, current from a hot filament. Nineteen oh four, the Fleming valve, the vacuum diode. Nineteen oh seven, de Forest's Audion triode patent. And nineteen forty-seven, R C A releases the twelve eh X seven, and Bell Labs demonstrates the first transistor in December. Sixty-four years from Edison's curiosity to the transistor that replaced the tube.

## Safety: hundreds of volts, and heat.

Tube equipment is the most dangerous kind most hobbyists will ever open, because of the voltages it needs to work.

Tube equipment holds lethal voltages. The plate supply in tube equipment is typically hundreds of volts, generated from mains, and the filter capacitors that smooth it can stay charged long after the power is switched off. Never open a tube amplifier, radio, or television unless you've been trained to discharge and verify its supply safely. Unplugging it is not enough.

And tubes are hot. A working tube's glass gets hot enough to burn, and power tubes run hotter still. Let equipment cool before touching or removing tubes, and keep tubes clear of anything that can melt or catch fire.

## Practice.

Six quick questions. Try each one before the answer.

Question one. In a triode, which electrode emits electrons, which controls them, and which runs at the highest positive voltage?

[pause 4]

The cathode emits, once it's heated. The grid controls. The plate, the anode, is the most positive, so it attracts the electrons.

Question two. Which two electrodes of a triode carry its output current, and why doesn't the grid carry much of it?

[pause 4]

The cathode and the plate: electrons leave the cathode, and arrive at the plate. The grid is held negative relative to the cathode, so it repels electrons rather than collecting them, and draws almost no current. It controls the stream without being part of it.

Question three. What's inside a tube's envelope, and what would go wrong if it were filled with air?

[pause 4]

A vacuum. Air would scatter the electrons, the plate voltage would ionize the gas, and the hot filament would burn out, as a light bulb's does in air.

Question four. A tube has a cathode, one grid, and a plate. What's it called? What about one with three grids?

[pause 4]

A triode, for three electrodes. With three grids, it has five electrodes: a pentode. The names count the electrodes.

Question five. Which semiconductor device behaves most like a triode, and why?

[pause 4]

A field-effect transistor, especially a JFET. Both are controlled by a voltage on an electrode that draws almost no current, the grid or the gate, and in both, making that electrode more negative reduces the main current until it's cut off. A bipolar transistor, by contrast, is controlled by a current into its base.

Question six. Give one reason a designer might still choose a tube over a transistor, and two reasons not to.

[pause 5]

For: a tube can handle higher power and voltage, which is why the biggest radio transmitter amplifiers still use them; or, in audio, for its sound. Against: heater power wasted before any signal, nearly two watts for a twelve eh X seven; high supply voltages; warm-up time; fragility; and a limited life.

## Quick recap.

Thermionic emission: a heated cathode boils off electrons into the vacuum. That's why a tube needs a heater.

The diode: cathode and plate. Electrons cross only when the plate is positive. A one-way valve.

The grid controls. A slightly negative grid near the cathode sets how much of the stream reaches the plate. More negative, less current; far enough, cut off.

The output flows between cathode and plate. The grid draws almost no current, and a small grid voltage controls a large plate current.

Names count electrodes: diode two, triode three, tetrode four, pentode five.

Like a F E T: cathode, grid, and plate match source, gate, and drain. Both are voltage-controlled.

Why tubes survive: high power, high voltage, and a sound musicians like. Plus the magnetron in every microwave oven.

And lethal voltages: hundreds of volts, held by capacitors after switch-off. Don't open tube equipment untrained.

[pause 1]

Back to silicon. A transistor's junctions shift their voltage by a couple of millivolts per degree: a nuisance in an amplifier, and a gift for measuring heat. Next comes Temperature Sensors, which shows how an analog temperature chip turns exactly that behaviour into a clean ten millivolts per degree.

That's the end of Vacuum Tubes.
