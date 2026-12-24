---
title: "Voltage Regulators: Linear, Switching, and Power Supplies"
source: src/content/electronics/voltage_regulators.md
---

Flux and Filament. Electronics, Power. Article two: Voltage Regulators. Linear, Switching, and Power Supplies.

[pause 1]

Two parts can each turn a twelve volt supply into a steady five volts, for a load that draws three amps. One of them, a linear regulator, takes thirty-six watts from the supply to do it, and turns twenty-one watts of that into heat. The other, a switching regulator, takes under nineteen watts, and wastes less than four. Both deliver exactly the same fifteen watts to the load.

Two ideas explain the difference.

First, a linear regulator is a transistor that soaks up the difference. It sits between the supply and the load, constantly adjusting itself so the load sees exactly the right voltage, and every volt it removes becomes heat. Its input current always equals its output current.

Second, a switching regulator chops the supply on and off, and smooths the result. A switch that's fully on or fully off wastes almost nothing, so the energy goes to the load instead of into heat, and the input current can be smaller than the output current.

The numbers in the opening come out of those two ideas, with real datasheets, in the second half.

## Why regulate at all?

Batteries sag as they discharge, rectified A C arrives in humps, and every supply's voltage dips when the load draws more. Many circuits don't tolerate that. A microcontroller wants five volts, or three point three, within a few percent, and analog readings are only as accurate as the voltage they're measured against.

A voltage regulator turns a varying, too-high input into a fixed output that stays put while the input and the load change. The simplest one is already in this section: a Zener diode holding five point one volts. It works, but only for light loads, and it wastes current even with no load at all. Real regulators build on the same idea.

## Idea one: a transistor that soaks up the difference.

A linear regulator puts a transistor, the pass transistor, in series between the input and the output. A small circuit inside compares the output with a fixed internal reference voltage, and adjusts the transistor continuously. If the output drifts high, it turns the transistor down; if it sags, it turns it up. The transistor behaves like a resistor that keeps resetting itself to whatever value leaves exactly five volts at the output. The feedback loop does the regulating; the pass transistor does the dropping, and pays for it in heat.

The classic part is the seventy-eight oh five, a three-terminal regulator, with input, ground, and output, that T I's datasheet rates for up to one and a half amps at five volts. It needs almost nothing around it: the datasheet's measurements use a zero point two two microfarad capacitor at the input, and zero point one microfarads at the output. Three pins and two small capacitors. The capacitors keep the regulator's feedback loop stable.

## Every volt removed becomes heat.

The pass transistor carries the full load current, and has the difference between input and output across it. By Ohm's Law and Power, the heat it dissipates is the input voltage minus the output voltage, times the current.

The input current is the same as the output current, plus a few milliamps the regulator uses itself, about six for the seventy-eight oh five. So the efficiency is simply the output voltage over the input voltage. From twelve volts to five, that's five twelfths: about forty-two percent. Whatever the load, more than half the energy becomes heat.

That heat has to go somewhere, and the datasheet says how fast it can. A seventy-eight oh five in the common T O two twenty package, standing free with no heat sink, has a junction-to-ambient thermal resistance of fifty-four degrees per watt: every watt raises the chip fifty-four degrees above the room. The datasheet's thermal table also lists a much lower figure, but that assumes the part is soldered to a standardized test circuit board that carries heat away. A regulator in a breadboard gets no such help, so fifty-four is the number to plan with. Its maximum operating temperature is a hundred and twenty-five degrees, and above a hundred and fifty, it shuts itself down to survive.

Dropping twelve volts to five with no heat sink: at a tenth of an amp, it dissipates zero point seven watts, and reaches sixty-three degrees. At two tenths, one point four watts and a hundred and one degrees. At three tenths, two point one watts and a hundred and thirty-eight degrees. Rated for one and a half amps, but on its own, from twelve volts, it reaches its limit at about a quarter of an amp.

The datasheet gives the limit as the maximum junction temperature, minus the room temperature, divided by the thermal resistance. In a twenty-five degree room, that's a hundred over fifty-four: about one point nine watts, or about zero point two six amps at a seven volt drop. Beyond that, the regulator needs a heat sink: a finned metal block bolted to the tab, that gives the heat a larger surface to leave through. For one amp, seven watts, the whole path from chip to air would need to be under about fourteen degrees per watt.

That's why, in a mains power supply, the regulator is the stage that usually wears a heat sink.

A definition. Thermal resistance is how many degrees a part's temperature rises above its surroundings for each watt it dissipates, in degrees per watt. Lower is better. A heat sink lowers it, by giving the heat more surface area to escape from.

## Dropout: the headroom a regulator needs.

A linear regulator can only remove voltage, and the pass transistor needs some voltage across it to work at all. The minimum is the dropout voltage: two volts at one amp for the seventy-eight oh five, so it needs at least seven volts in to deliver five. Below that, the output simply follows the input down. Above the knee, a regulator; below it, just a voltage drop.

A low-dropout regulator, or L D O, is built to need less. T I's L M eleven seventeen drops out at one point two volts at eight hundred milliamps. That's what lets a five volt U S B supply feed a three point three volt circuit through a linear regulator: one point seven volts of headroom, comfortably above one point two.

Dropout matters most on batteries: a regulator with a small dropout keeps working further into the battery's discharge. And a low input voltage is good for efficiency too, since less headroom means less heat.

## Adjustable regulators.

Fixed regulators come in common voltages; the seventy-eight family includes five, twelve, and fifteen volt parts. For anything else, an adjustable regulator, such as the L M three seventeen, sets its output with two resistors; the Voltage Divider article works through its formula. Its heat follows exactly the same rule as the seventy-eight oh five's.

## Idea two: switch it, then smooth it.

A transistor wastes almost no power in two states: fully off, when no current flows through it, and fully on, when almost no voltage is across it. The waste happens in between, and a linear regulator lives permanently in between. A switching regulator never does. It flicks a transistor fully on and fully off many thousands of times a second, and smooths the chopped result back into steady D C.

The step-down version is called a buck converter. Switched on forty-two percent of the time, twelve volts averages five. The voltage at the switch is a square wave between zero and twelve volts; after the inductor and capacitor, it's a steady five volts with a small ripple. The controller adjusts the on-time to hold the output at five volts as the input and load change.

The smoothing is done by an inductor and a capacitor, the two parts that store energy. The power path is just four parts: a switch from the input, then an inductor to the output, a capacitor across the output, and a diode from ground up to the junction between the switch and the inductor.

When the switch is on, current flows from the input through the inductor to the load, and builds up in the inductor's magnetic field.

When the switch is off, the inductor resists any change in its current, so the current keeps flowing, now drawn up through the diode from ground. The energy stored in the field feeds the load until the switch comes back on.

And the capacitor irons out what's left, so the load sees a steady five volts, with a small ripple.

## The opening, solved.

T I's L M twenty-five ninety-six is a common buck regulator chip, switching at a hundred and fifty kilohertz, and rated for three amps. Its datasheet gives the five volt version an efficiency of eighty percent, at twelve volts in and three amps out. Compare it with a linear regulator doing the same job.

Both deliver fifteen watts to the load. The linear regulator takes fifteen over zero point four two: thirty-six watts from the twelve volt supply, turning twenty-one into heat, and drawing the full three amps. The switcher takes fifteen over zero point eight: eighteen point seven five watts, wasting three point seven five as heat, and drawing only about one point five six amps.

A switcher's input current is smaller than its output current when stepping down, something no linear regulator can do: power in is roughly power out, so lower voltage at the output comes with higher current. In practice, the seventy-eight oh five couldn't do this job at all: its one and a half amp rating is half of the three amps needed.

## What switching costs.

Efficiency isn't free. A switching regulator needs more parts, and its fast edges make electrical noise: the switching and its harmonics can couple into nearby circuits, and leak onto the supply wires. A linear regulator makes essentially none. The seventy-eight oh five datasheet even specifies how well it removes ripple: sixty-eight to eighty decibels at a hundred and twenty hertz, which turns zero point six volts of ripple into a fraction of a millivolt.

Side by side. Efficiency: linear is the output over the input, poor for big drops; the L M twenty-five ninety-six's versions run seventy-three to ninety percent at full load. Heat: large for linear, small for switching. Size and weight: linear is larger, with heat sinks and big transformers; switching is smaller and lighter. Electrical noise: very low for linear; switching has noise to filter. Parts: three pins and two capacitors, against a controller, inductor, diode, and capacitors. And only a switcher can step voltage up.

So the choice follows the job. Battery-powered and portable equipment, phone chargers, and laptop supplies use switchers, for their efficiency, size, and weight. Sensitive analog circuits and radio receivers, where switching noise would be heard, are where linear supplies keep their place. Switchers can also step voltage up: a camera flash charges its three hundred volt capacitor from two double-A cells with a boost converter.

## Putting it together: a linear power supply.

A power supply that runs from the wall chains together parts from all over this section. Each stage hands the next a cleaner, steadier voltage: transformer, rectifier, filter, regulator, each stage fixing one problem the one before it left.

First, the transformer steps the hundred and twenty volt mains down to a lower A C voltage, and, because its two windings aren't connected, isolates everything after it from the mains.

Second, the rectifier turns that A C into one-way pulses. A bridge of four diodes gives about fifteen and a half volt peaks from twelve volts A C.

Third, the filter, a large capacitor, fills at each peak and feeds the load between them. Two thousand two hundred microfarads sags only about zero point six volts between peaks.

Fourth, the regulator removes what's left of the ripple, and holds the output constant as the load changes. A seventy-eight oh five here sees about fifteen and a half volts in, well above its seven volt minimum even at the bottom of the ripple. At a hundred and fifty milliamps, it dissipates about one point six watts. With no heat sink, that puts the chip at about a hundred and ten degrees: inside the limit in a cool room, but with too little margin for a warm enclosure, which is why this stage usually gets a small heat sink.

Bench and station supplies add protection after the regulator. An overvoltage circuit watches the regulator's output, where a failure would reach the equipment. If the voltage climbs too high, a crowbar circuit shorts the output deliberately, blowing the fuse or tripping the supply's current limit before the overvoltage can do damage.

## Safety.

The low-voltage side of a supply is safe to experiment with; the parts that make it are the dangerous ones.

Mains supplies hold lethal voltages. The primary side of any mains power supply is at mains voltage, and the filter capacitors on either side can stay charged after it's unplugged. Don't open a mains-powered supply unless you've been trained to. Build regulator circuits from batteries, a U S B supply, or a commercial low-voltage adapter, so the mains stays inside a sealed, certified box.

And regulators get hot. A linear regulator dropping a few volts at a few hundred milliamps is hot enough to burn a fingertip, and its tab is connected to one of its pins, so bolting two to the same heat sink without insulating washers can short them together. Check the datasheet's thermal numbers before building, not after something smells hot.

## Practice.

Six quick questions. Try each one before the answer.

Question one. A seventy-eight oh five supplies two hundred milliamps at five volts from a nine volt battery. How much power does it turn into heat, and what's its efficiency?

[pause 5]

Nine minus five is four volts, times zero point two amps: zero point eight watts. The efficiency is five ninths: about fifty-six percent. Lowering the input voltage, as long as it stays above the seven volt minimum, is the cheapest way to make a linear regulator run cooler.

Question two. A seventy-eight oh five with no heat sink, at fifty-four degrees per watt and a hundred and twenty-five degree maximum, drops twelve volts to five for a four hundred milliamp load in a thirty degree room. Is it within its limit without a heat sink?

[pause 7]

Power: seven volts times zero point four amps, two point eight watts. The temperature rise is two point eight times fifty-four, about a hundred and fifty-one degrees, so the chip would reach about a hundred and eighty-one. It never gets there: above a hundred and fifty, it shuts down, cools, restarts, and shuts down again, so the output keeps dropping out. It needs a heat sink. To stay at a hundred and twenty-five, the whole path from chip to air must be under about thirty-four degrees per watt; the datasheet's four degrees per watt from chip to tab leaves about thirty for the heat sink and its mounting.

Question three. A seventy-eight oh five, with two volts of dropout, is powered from four double-A cells in series, which start at about six volts. Will it hold five volts? What about an L D O with zero point three volts of dropout?

[pause 5]

The seventy-eight oh five won't. It needs at least seven volts, so from six, its output follows the input down, to about four volts. An L D O with zero point three volts of dropout needs only five point three, so it regulates until the cells sag below that.

Question four. A buck converter delivers five volts at two amps, with eighty-five percent efficiency, from a twelve volt supply. How much current does it draw? How much would a linear regulator draw?

[pause 6]

Output power is ten watts, so the input is ten over zero point eight five, about eleven point eight watts. Divided by twelve volts: about zero point nine eight amps. A linear regulator draws the full two amps, because its input current always equals its output current.

Question five. In a linear power supply, which stage converts A C to pulsating D C, which smooths it, which isolates the circuit from the mains, and which usually needs a heat sink?

[pause 5]

The rectifier converts A C to pulsating D C. The filter capacitor smooths it. The transformer isolates it from the mains, and sets the voltage. And the regulator usually needs the heat sink, because it turns the excess voltage times the load current into heat.

Question six. For each, which would you choose: a battery-powered sensor that must run for months; a supply for a sensitive radio receiver; and a five volt, three amp supply from twenty-four volts?

[pause 5]

Switching for the battery sensor, since efficiency is battery life. Linear for the receiver, since it makes no switching noise to be heard. And switching for twenty-four volts to five at three amps: a linear regulator would turn nineteen volts times three amps, fifty-seven watts, into heat.

## Quick recap.

A regulator holds the output: a fixed output from a varying input, steady as the load changes.

Linear: the transistor soaks up the difference. Heat is the input minus the output voltage, times the current. Input current equals output current, and efficiency is about the output voltage over the input.

Thermal resistance sets the limit, in degrees per watt. A T O two twenty seventy-eight oh five from twelve volts to five reaches its limit near a quarter of an amp without a heat sink.

Dropout is the minimum headroom: two volts for a seventy-eight oh five, about one point two for the L M eleven seventeen L D O. Below it, no regulation.

Switching: chop and smooth. A transistor fully on or fully off wastes little, and an inductor and capacitor smooth the result.

Switchers trade noise for efficiency: smaller, lighter, cooler, and able to step up, but they make switching noise. Linear supplies stay quiet.

The supply chain: transformer to step down and isolate, rectifier from A C to pulses, filter to smooth, and regulator to hold steady, on a heat sink.

And protection after the regulator: overvoltage is sensed at the regulator's output, and a crowbar shorts it and blows the fuse.

[pause 1]

How much current a regulator can give depends on its heat, and how much a project needs depends on every part in it. Next comes Power Budgets, which adds the two up.

That's the end of Voltage Regulators.
