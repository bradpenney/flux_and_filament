---
title: "Cells and Batteries: Chemistry, Capacity, and Care"
source: src/content/electronics/batteries.md
---

Flux and Filament. Electronics, Power. Article one: Cells and Batteries. Chemistry, Capacity, and Care.

[pause 1]

A digital camera with a hungry flash gets more shots from a set of rechargeable nickel-metal hydride double-A cells than from fresh alkalines, even though the nickel-metal hydride cells are marked one point two volts, and the alkalines one point five. The cells with the lower voltage do the better job.

Two ideas explain it.

First, a cell is a chemical pump with three numbers. Its chemistry fixes its voltage, its size fixes how much charge it holds, and every cell hides a small internal resistance that steals voltage when current flows. Cells combine into batteries in series, where voltages add, or in parallel, where capacities add.

Second, every chemistry is a trade-off. Single-use or rechargeable, energy per kilogram, internal resistance, shelf life, cold tolerance, and safety all pull in different directions, and the right cell depends on the job.

The camera puzzle comes down to the third of those numbers, internal resistance, and it gets solved in the second half.

## Cells, batteries, and E M F.

A cell is a single electrochemical unit: two different materials and an electrolyte, arranged so a chemical reaction pushes electrons through any circuit connected across it. A battery, strictly, is several cells connected together, though everyday speech calls a double-A cell a battery too.

The voltage a cell produces with nothing connected is called its electromotive force, or E M F: its open-circuit voltage. It's chemistry doing the pushing. Once current flows, the voltage at the terminals, the terminal voltage, drops a little below the E M F. Why it drops is the key to the camera puzzle.

## Idea one: three numbers that describe a cell.

Three numbers on a datasheet describe any cell: its voltage, its capacity, and its internal resistance.

## Voltage: set by the chemistry.

Inside an alkaline double-A, zinc gives up electrons, and manganese dioxide takes them, with a separator between them that lets ions through, but not electrons. The only way for the electrons to get from one material to the other is the long way: out of the cell, and through whatever is connected to it.

How hard the reaction pushes depends only on the pair of materials, which is why every alkaline cell is about one and a half volts, whether it's a tiny triple-A or a large D. A bigger cell holds more material, which changes how long it lasts, not how hard it pushes.

Cells come in two families.

Primary cells are single-use. Once their reaction has run its course, it can't be reversed by charging. Zinc-carbon, alkaline, and lithium primary cells are primary.

Secondary cells are rechargeable: pushing current back through them reverses the reaction. They're also called storage batteries, the older name. Lead-acid, nickel-cadmium, nickel-metal hydride, and lithium-ion are secondary.

## Capacity: how much charge, and how fast.

Capacity is rated in milliamp-hours, or amp-hours: current multiplied by time. A two thousand five hundred milliamp-hour cell can, in principle, supply two hundred and fifty milliamps for ten hours, or twenty-five milliamps for a hundred hours.

In practice, the rating depends on how fast the cell is drained. Energizer's datasheet for its alkaline double-A shows the usable capacity falling as the current rises: about three thousand milliamp-hours at twenty-five milliamps, two thousand five hundred at a hundred, two thousand at two hundred and fifty, and fifteen hundred at five hundred. Twenty times the current gets roughly half the total charge out of the same cell.

Draw more than a battery's rated current, and it discharges faster than its rating suggests, for two reasons: the obvious one, more charge per second, and the hidden one, less total charge available.

## Internal resistance: where voltage goes missing.

Every real cell behaves like a perfect E M F with a small resistor hidden inside it. In a short, that resistance limits the current. Under a normal load, it does something quieter: it takes a share of the voltage before the load gets any. By Ohm's Law, the share is the current times the internal resistance, so the harder the cell works, the more voltage it loses inside itself. The terminal voltage is the E M F, minus the current times the internal resistance.

Take two double-A cells under a one amp load. An alkaline cell with a hundred and fifty to three hundred milliohms of internal resistance loses zero point one five to zero point three volts inside itself, leaving one point two to one point three five volts. A charged nickel-metal hydride cell, with thirty milliohms, loses only zero point oh three volts, leaving one point one seven. At a camera-flash current, the alkaline cell's head start mostly disappears inside it.

Internal resistance isn't fixed, either. Energizer's guide notes that it generally rises as a cell discharges, and its active materials are used up, and rises again in the cold, as the chemistry slows. That's why a tired battery can still read close to its full voltage on a meter, which draws almost no current, then sag badly the moment a real load is connected. A meter reading with no load says little about how much a cell has left.

## Series and parallel: building batteries.

A single cell is rarely the right voltage or capacity for the job, so cells are combined.

In series, positive of one to negative of the next, the voltages add, and the capacity stays the same. A nine volt battery is six one and a half volt cells in series.

In parallel, positive to positive and negative to negative, the voltage stays the same, and the capacities add, along with the current the battery can comfortably supply.

Two twelve volt, twenty amp-hour batteries in series make twenty-four volts at twenty amp-hours. In parallel, they make twelve volts at forty amp-hours. Series adds push; parallel adds charge.

Only combine identical cells, at the same state of charge. Mixing a fresh cell with a tired one, or two different chemistries, makes the stronger cell force current into the weaker one, which wastes energy, and, with rechargeable cells, can damage them.

## Idea two: every chemistry is a trade-off.

With the three numbers in hand, the differences between chemistries become easy to read. Energy per kilogram, in watt-hours, runs roughly like this: zinc-carbon about thirty-six; alkaline eighty-five to a hundred and ninety; mercury about a hundred to a hundred and twenty-three; lithium primary about three hundred; nickel-cadmium thirty; lead-acid thirty to fifty; nickel-metal hydride about a hundred; and lithium-ion about a hundred and ninety-five.

Our own datasheet numbers sit inside those ranges. Energizer's alkaline double-A stores about three point one watt-hours in twenty-three grams, about a hundred and thirty-six watt-hours per kilogram, and its nickel-metal hydride double-A about two point eight watt-hours in twenty-eight grams, about ninety-nine.

Zinc-carbon, at one and a half volts, primary. The cheapest cell, and the original "dry cell". Its trade-off: low capacity, high internal resistance, and prone to leaking. Fine for a clock; poor for anything hungry.

Alkaline, at one and a half volts, primary. The everyday default, with a ten-year shelf life. Its trade-off: a hundred and fifty to three hundred milliohms of internal resistance, and capacity that falls at high current.

Mercury, at one point three five volts, primary. It held its voltage almost flat until empty, which once made it a reference cell in test equipment. But mercury is toxic, and these cells have largely disappeared from sale.

Lithium primary: one and a half volts in double-A size, and three volts in coin cells. Energizer's lithium double-A is rated from minus forty to sixty degrees, weighs fifteen grams against an alkaline's twenty-three, and has a twenty-five year shelf life. It costs more. Coin cells, such as the three volt C R twenty thirty-two, power memory backup and small devices.

Nickel-cadmium, at one point two volts, rechargeable. Very low internal resistance, and rugged: once the standard in handheld radios. But cadmium is toxic, energy per kilogram is low, and cells can develop a "memory" under some charging patterns. It's largely been replaced by nickel-metal hydride.

Lead-acid, at two point one volts per cell, rechargeable. It delivers huge surge currents cheaply: a car battery is six cells, about twelve point six volts when full. But it's heavy, contains corrosive sulphuric acid, and gives off hydrogen gas while charging. Charge it only where the gas can disperse.

Nickel-metal hydride, at one point two volts, rechargeable. Reusable hundreds of times, with very low internal resistance, about thirty milliohms when charged. Its trade-off: standard cells lose charge sitting on a shelf faster than alkalines. Charge only with a charger designed for them.

And lithium-ion, at three point six to three point seven volts, rechargeable. The most energy per kilogram of any common rechargeable, inside every phone and laptop. It needs a matched charger and built-in protection circuitry, and fails dangerously if damaged, overcharged, or shorted.

## The camera puzzle, solved.

A camera's flash charges in bursts of heavy current. Energizer's own digital-camera test pulses one and a half watts from each cell, roughly an amp at these voltages. At that current, an alkaline cell's internal resistance throws away zero point one five to zero point three volts inside itself, leaving the camera one point two to one point three five volts, and the alkaline's usable capacity shrinks under the heavy load as well. The nickel-metal hydride cell's thirty milliohms loses only zero point oh three volts, so it delivers a steady one point one seven volts, and keeps most of its capacity.

Fresh, the alkaline still looks ahead, so the shot count is decided later in the discharge. The camera shuts down when the cell voltage under load falls below a cutoff; Energizer's digital-camera test stops at one point oh five volts per cell. The alkaline's resistance rises during discharge, so its loss under each flash pulse grows as it drains, and it reaches the cutoff with much of its charge still inside. The nickel-metal hydride cell sits near one point two volts under load for most of its two thousand three hundred milliamp-hours, so it stays above the cutoff far longer. The one and a half volt label describes the cell at rest; the camera only ever sees the cell at work.

That's also why nickel-metal hydride cells are the usual choice over alkalines for heavy, repeated use: they can be recharged hundreds of times, and they hold up better under load.

## Energy per kilogram: why portable gear went lithium.

For anything carried, weight matters as much as capacity. Lead-acid stores roughly thirty to fifty watt-hours per kilogram; lithium-ion stores around a hundred and ninety-five. For the same weight, a lithium-ion pack holds roughly four to six times the energy of a lead-acid one. That's why portable radios, tools, and laptops moved to lithium, while cars, which need cheap surge current more than light weight, kept lead-acid for starting.

## Charging, storage, and care.

Rechargeable cells reward a little care, and punish the wrong charger.

Match the charger to the chemistry. Nickel-metal hydride, lead-acid, and lithium-ion chargers end the charge in different ways, and the wrong one can overcharge a cell.

Never mix cells: same chemistry, same capacity, same age, and same state of charge, especially in series.

Buy lithium packs from known sources. Health Canada warns that after-market batteries from unknown sources may not meet safety standards. A cheap no-name pack may also leave out the protection circuit that stops a lithium cell from overcharging or shorting, and its capacity label is only as trustworthy as its seller.

Take cells out of stored equipment. A cell left for years in a device in a drawer can leak corrosive electrolyte onto the contacts.

Mind the cold. Most chemistries deliver less in the cold. Lithium primary cells are the exception, which makes them the choice for winter outdoor gear.

And recycle them. Batteries contain metals that don't belong in landfill. In Canada, Call two Recycle runs more than fifteen thousand free drop-off sites for household batteries. Taping the terminals of lithium cells before dropping them off keeps them from shorting against each other in the bin.

## Safety: lithium-ion needs respect.

Every cell can be dangerous when shorted, and a shorted lithium-ion cell is the most dangerous of all. It can go into thermal runaway, where heat inside the cell drives a reaction that produces more heat, until it vents flame. Health Canada warns of burn, chemical, fire, and explosion hazards, and asks people to charge and store lithium-ion batteries away from anything that can catch fire, such as beds and couches, and to stop charging once they're full.

The warning signs of a failing lithium-ion battery, from the Canadian Forces Fire Marshal's guidance: it smells strange, feels hot, swells or bulges, or pops or hisses.

Never short, puncture, or overcharge a lithium-ion battery. A shorted, crushed, punctured, or overcharged one can burst into flame within seconds, and the fire is hard to put out. Use only the charger made for the battery, don't charge damaged or swollen packs, and never short the terminals. If a battery shows any of the warning signs, move it away from anything that can burn, and call the fire department. If it's already burning, get everyone out, close the door behind you, and call nine one one.

Lead-acid batteries carry their own hazards. A lead-acid battery contains sulphuric acid, which burns skin and eyes, and gives off hydrogen while charging, which can explode with a spark. Charge in a ventilated space, connect and disconnect the charger with it switched off, and wear eye protection when working near one.

## Practice.

Six quick questions. Try each one before the answer.

Question one. What voltage and capacity do you get from two twelve volt, twenty amp-hour batteries connected in series? In parallel?

[pause 5]

In series, the voltages add and the capacity stays the same: twenty-four volts, twenty amp-hours. In parallel, the voltage stays the same and the capacities add: twelve volts, forty amp-hours.

Question two. A handheld radio draws an average of four hundred milliamps from a two thousand milliamp-hour battery. Roughly how long will it run? Why might it run for less?

[pause 5]

Two thousand over four hundred: five hours. It may run for less, because capacity shrinks at higher currents, the radio draws much more when transmitting than when listening, and cold weather reduces capacity.

Question three. A cell has an E M F of one and a half volts, and an internal resistance of zero point two ohms. What's its terminal voltage while supplying half an amp?

[pause 5]

One and a half, minus half an amp times zero point two ohms: one point four volts. The missing zero point one volts is dropped across the cell's own internal resistance, as heat.

Question four. Winter Field Day is an annual event where amateur radio operators set up battery-powered stations outdoors in January. You're running one at minus twenty-five degrees. Which double-A chemistry is the best choice, and why?

[pause 4]

Lithium primary: lithium iron disulfide. Energizer rates its lithium double-A for use down to minus forty degrees, while alkaline and nickel-metal hydride cells lose much of their capacity in the cold. It's also lighter.

Question five. What is a "storage battery", and is a zinc-carbon cell one?

[pause 4]

A storage battery is a secondary, rechargeable battery: one whose reaction can be reversed by charging, like lead-acid or nickel-metal hydride. A zinc-carbon cell is a primary cell: single-use, not a storage battery.

Question six. What's the main advantage of lithium-based batteries over lead-acid for portable operation?

[pause 4]

Much more energy per kilogram: roughly a hundred and ninety-five watt-hours per kilogram, against thirty to fifty for lead-acid, so the same weight carries four to six times the energy.

## Quick recap.

Cell and battery: a cell is one electrochemical unit; a battery is several connected together.

E M F and terminal voltage: the E M F is the open-circuit voltage. Under load, the terminal voltage drops by the current times the internal resistance.

Primary and secondary: primary cells are single-use; secondary, or storage, cells recharge.

Series and parallel: series adds voltage; parallel adds capacity. Combine only identical cells.

Chemistry trade-offs: voltage, energy per kilogram, internal resistance, shelf life, cold tolerance, and safety.

And lithium-ion safety: the right charger, never short or puncture, and watch for heat, swelling, smell, or hissing.

[pause 1]

A battery's voltage still sags as it runs down. Next comes Voltage Regulators, which shows how a circuit gets a voltage that doesn't, from a battery, or from the wall.

That's the end of Cells and Batteries.
