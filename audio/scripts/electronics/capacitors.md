---
title: "Capacitors: Storing Charge, and Releasing It on Time"
source: src/content/electronics/capacitors.md
---

Flux and Filament. Electronics, Circuit Foundations. Article thirteen: Capacitors. Storing Charge, and Releasing It on Time.

[pause 1]

A camera flash runs on two double A cells. Those cells can comfortably supply a few watts, yet the flash tube fires at something like fifteen thousand watts, for about a thousandth of a second. Nothing about the batteries changes between shots. There's a few seconds' whine, then the flash is ready again.

The part that bridges the gap is a capacitor, and two ideas explain how it does it.

First, a capacitor stores charge in proportion to its voltage. Push charge onto its plates, and the voltage across it rises in step. How much charge it holds per volt is its capacitance.

Second, filling and emptying take time, and resistance sets the pace. Through a large resistance, a capacitor fills slowly; through a small one, it empties almost at once. The time scale is resistance times capacitance.

The flash fills its capacitor slowly and empties it fast, and the numbers come out in the second half.

## Inside a capacitor.

A capacitor is about the simplest component there is: two conducting plates facing each other, separated by an insulator called the dielectric.

Connect it to a battery, and the battery's push moves electrons off one plate, around the circuit, and onto the other. One plate ends up with a shortage of electrons, positive charge; the other with an equal surplus, negative charge. No charge ever crosses the dielectric: it's an insulator. What crosses is an electric field, and that field is where the capacitor's energy is stored. Disconnect the battery, and the charge stays parked, held in place by the attraction across the gap.

## Idea one: charge in proportion to voltage.

The more charge the battery pushes onto the plates, the stronger the field between them, and the harder it pushes back. Charging stops when the capacitor's voltage equals the battery's. For any given capacitor, the charge stored is simply proportional to the voltage across it.

Capacitance is the charge a capacitor stores per volt across it. One farad stores one coulomb at one volt. A farad is enormous, so real capacitors are measured in microfarads, nanofarads, and picofarads. The charge, Q, equals the capacitance, C, times the voltage, V.

A tank of water is the physical picture. The height of the water is the voltage, the width of the tank is the capacitance, and the water is the charge. Two tanks filled to the same height hold very different amounts, if one is ten times wider. A ten microfarad capacitor at nine volts holds ninety microcoulombs; a hundred microfarad capacitor at the same nine volts holds nine hundred.

The picture also shows the big difference from a battery. A battery's voltage is fixed by its chemistry, and stays roughly constant as it delivers charge. A capacitor's voltage is its charge, scaled: take half the charge out, and the voltage halves. And the amounts are small. A large one farad capacitor at five volts holds five coulombs; an alkaline double A cell delivers about nine thousand.

## What sets the capacitance.

Three things decide a capacitor's capacitance, and they mirror the things that set a wire's resistance.

Plate area. Bigger plates have room for more charge at the same voltage.

The gap. Closer plates pull harder on each other's charge, so more fits per volt.

And the dielectric. Some insulators strengthen the effect. How much, compared with empty space, is the material's relative permittivity.

The capacitance is a constant of nature, times the relative permittivity, times the plate area, divided by the gap. Put real sizes in, and the farad's scale becomes obvious. Two ten centimetre square plates, a millimetre apart in air, the size of a coaster, make eighty-nine picofarads: eighty-nine trillionths of a farad. Doubling the area, or halving the gap, gives a hundred and seventy-seven. Filling the gap with aluminum oxide, with a relative permittivity of nine point six, gives eight hundred and fifty.

So how does a can the size of a thumb hold a hundred microfarads? By pushing all three factors to extremes. An aluminum electrolytic capacitor, named for the conducting liquid or paste, the electrolyte, that forms one of its plates, uses aluminum foil coated with aluminum oxide. And the oxide is the gap: about one point four nanometres thick for every volt it's rated to withstand. For a sixteen volt part, that's roughly twenty-two nanometres, a few hundred atoms. Even so, a hundred microfarads needs about two hundred and sixty square centimetres of plate, so the foil is etched into a sponge-like surface many times its flat area, and rolled up tight inside the can.

## Energy: half of Q times V.

Charging a capacitor takes work, because every extra coulomb has to be pushed onto plates that already push back. The first coulomb goes in against almost no voltage; the last goes in against the full voltage. On average, each coulomb is pushed against half the final voltage, so the energy stored is half of charge times voltage: or, half of C times V squared.

The squared voltage matters. Double the voltage, and the energy goes up four times, which is why the flash charger works so hard to raise two double A cells' three volts to three hundred. Wikipedia's article on flashtubes gives three hundred and thirty microfarads at three hundred volts as typical for a camera, and the formula turns that into the flash's energy: half, times three hundred and thirty microfarads, times three hundred squared. About fourteen point nine joules.

## Capacitors in series and parallel.

Combining capacitors works the opposite way round from combining resistors, and the plate picture shows why. Parallel adds plate area; series adds gap.

In parallel, every capacitor sees the same voltage, and their plates act as one larger plate, so capacitances simply add. Two ten microfarad capacitors make twenty.

In series, the charge on each is the same, and the gaps effectively stack, so capacitances combine like resistors in parallel. Two ten microfarad capacitors make five. The shortcuts carry straight over: product over sum for two, and C over n for n equal ones. The voltage across the string divides between them, which is why capacitors are sometimes put in series to handle a higher voltage than either could alone.

## Idea two: filling takes time.

Connect an empty capacitor to a battery through a resistor. At the first instant, the capacitor's voltage is zero, so the resistor has the full battery voltage across it, and the current is as large as Ohm's Law allows. As charge builds, the capacitor's voltage rises, the voltage left for the resistor shrinks, and the current falls. The capacitor fills quickly at first, then more and more slowly, approaching the battery voltage without ever quite getting there.

The shape of that climb is the same for every resistor and capacitor. Only the time scale changes, and the time scale is the product of the two.

The time constant of a resistor-capacitor circuit, an R C circuit, is R times C: in seconds, when R is in ohms and C in farads. It's written with the Greek letter tau. After one time constant, a charging capacitor has reached sixty-three point two percent of the supply voltage. After two, eighty-six and a half; after three, ninety-five; and after five, over ninety-nine percent, which is treated as full.

Take a nine volt battery, a switch, a ten kilohm resistor, and a hundred microfarad capacitor, with a voltmeter across the capacitor. Ten kilohms times a hundred microfarads is one second. The meter reads about five point seven volts after one second, and eight point nine after five. Swap the resistor for one kilohm, and the whole thing happens ten times faster; swap the capacitor for a thousand microfarads, and it's ten times slower. Discharging through a resistor follows the mirror-image curve: down to thirty-six point eight percent after one time constant.

## The flash, solved.

Now the camera flash makes sense. The flash circuit has two very different paths in and out of the same capacitor.

In: a small step-up converter, a transistor switching a little transformer, raises the cells' three volts toward three hundred, and trickles charge into the capacitor. The whine is that converter, and the few seconds' wait is the capacitor filling. Delivering fifteen joules over about five seconds is about three watts: comfortably within what two double A cells can supply.

Out: the trigger turns the xenon gas in the flash tube into a conductor of about one ohm, the resistance Rubycon specifies for testing its photoflash capacitors. The time constant is now one ohm times three hundred and thirty microfarads: three hundred and thirty microseconds. So three time constants, about a millisecond, empty ninety-five percent of the charge.

Fifteen joules in a millisecond is about fifteen thousand watts. The batteries never deliver fifteen kilowatts. They deliver three watts for five seconds, and the capacitor delivers it all again in a millisecond. The capacitor doesn't make energy. It collects it slowly through a high-resistance path, and releases it through a low-resistance one, and the ratio of the two time constants is the ratio of the powers.

## Blocking D C, passing AC.

The R C curve has a consequence that matters far beyond flashes. Once a capacitor is charged, current stops: a capacitor in series blocks steady D C. On AC, the supply keeps reversing, so the capacitor charges one way, discharges, and charges the other way, every cycle. Current flows back and forth in the wires on both sides, even though no charge ever crosses the dielectric.

The faster the AC, the less each half-cycle has to fill the capacitor before the direction reverses, so the more easily the current passes. A capacitor's opposition to AC falls as the frequency rises, and that frequency-dependent opposition has its own name: capacitive reactance, worked out in ohms in Reactance and Impedance, in the Radio section. It's what lets a capacitor pass audio between the stages of an amplifier while blocking their D C voltages, and it's one of the two halves of every radio's tuning circuit.

## Kinds of capacitors.

Every capacitor is two plates and a dielectric. What differs is the dielectric, and with it the range of values, the size, and whether polarity matters.

Ceramic. The dielectric is a ceramic. Class one types, called C zero G, or N P zero, have a relative permittivity of six to two hundred, and are very stable. Class two types, X seven R and similar, based on barium titanate, reach two hundred to fourteen thousand, which packs more capacitance in, at a price. Their capacitance changes with temperature, and can drop by as much as eighty percent under a high D C voltage. They're the everyday small capacitor, from tuning to decoupling, marked with a three-digit code: one oh four is ten followed by four zeros, in picofarads. A hundred nanofarads. Ceramics have no polarity.

Film. The dielectric is a thin plastic film, such as polyester or polypropylene. Film capacitors are stable, low-loss, and tolerant of high voltage, so they turn up in audio, timing, and mains filtering. No polarity.

Aluminum electrolytic. The dielectric is the nanometre-thin oxide described earlier, which is why it reaches large values in a small can: one to a hundred thousand microfarads. They're for power supplies and energy storage. They're polarized: the stripe of minus signs, and the shorter lead, mark the negative side. Tolerance is wide: Rubycon's photoflash series is rated minus ten to plus twenty percent.

Tantalum. The dielectric is tantalum pentoxide, giving more capacitance per cubic millimetre than aluminum, for compact, stable bulk capacitance. Tantalums are polarized too, and the marking runs the opposite way: a tantalum's stripe, or plus sign, marks the positive lead.

And the supercapacitor, which has no conventional dielectric. Its charge sits in a layer only molecules thick, at the surface of porous carbon. It gives farads at a few volts: for keeping a clock or memory alive through a power cut, or absorbing bursts of energy. Polarized, and low-voltage.

Polarity matters on the last three. Note that the electrolytic's stripe marks the negative lead, and the tantalum's marks the positive.

## Where you'll find them.

Capacitors are among the most common parts on any board, and almost every one is doing one of a handful of jobs, each a direct use of the two ideas.

Decoupling. A hundred nanofarad ceramic sits beside the power pin of nearly every chip. When a chip's transistors switch, it draws current in sudden gulps, faster than the supply's wiring can deliver. The capacitor, millimetres away, supplies each gulp from its own charge, and refills between them. Datasheets for almost every digital chip ask for one.

Smoothing. Converting AC to D C starts with diodes that let the current through in one direction only, which leaves a row of humps. A large electrolytic fills at each peak, and feeds the load between them. On a full-wave supply peaking at seventeen volts, the humps fall to zero a hundred and twenty times a second. With two thousand two hundred microfarads across a hundred ohm load, the voltage sags only about zero point six volts between peaks. The bigger the capacitor, or the lighter the load, the less it sags.

Timing. An R C time constant is a built-in clock. Blinking circuits, debounce delays, and the classic five five five timer chip all set their timing with a resistor and a capacitor.

Coupling. Blocking D C while passing AC lets an audio signal travel from one amplifier stage to the next, without carrying the first stage's D C voltage with it.

Energy bursts and backup. Camera flashes, and supercapacitors that keep a real-time clock running when the power goes out.

And tuning. A capacitor and a coil together resonate at one frequency, which is how a radio picks one station out of all the others.

## Measuring capacitance.

Many multimeters have a capacitance range, marked with the capacitor symbol. The meter charges the capacitor with a known small current, and times how quickly its voltage rises: the R C idea, run in reverse. Three habits keep the reading honest, and the meter safe.

Discharge first. A charged capacitor across the meter's input can damage it, and gives a meaningless reading anyway.

Take it out of the circuit, or at least lift one lead. Anything else connected across it, including other capacitors in parallel, adds to the reading.

And expect wide tolerances. An electrolytic that reads fifteen percent high is normal. A reading far below the marked value, or a can whose top has domed, means a worn-out part.

## Safety: charge outlasts the power.

A capacitor's whole job is to keep its charge after the supply is gone, and that's exactly what makes the large ones dangerous.

Large capacitors stay charged. A camera flash capacitor holds about fifteen joules at three hundred volts, and capacitors inside mains-powered equipment, microwave ovens, power supplies, televisions, amplifiers, can hold far more, for minutes or days after the equipment is unplugged. Wikipedia's flashtube article notes that shocks of around one joule have been reported as lethal. Never open mains-powered equipment.

On a high-voltage capacitor, discharge it through a resistor rated for the job. For the flash capacitor, a twenty-two kilohm, five watt resistor works. At the first instant, it takes three hundred squared over twenty-two thousand, about four point one watts, inside its rating. Its time constant, twenty-two kilohms times three hundred and thirty microfarads, is about seven point three seconds, which means waiting at least forty seconds. Then confirm zero volts with a meter. Never short it with a screwdriver: the current welds and spatters metal.

On a hobby bench, the hazard is to the part rather than to you. An electrolytic or tantalum capacitor connected backwards, or run above its rated voltage, breaks down its own dielectric, heats up, and can vent or burst. That's what the scored cross on top of an electrolytic can is for. Match the stripe to the schematic's polarity, and choose a voltage rating comfortably above the highest voltage the capacitor will see.

## Practice.

Six quick questions. Try each one before the answer.

Question one. A forty-seven microfarad capacitor is charged to twelve volts. How much charge does it hold?

[pause 4]

Forty-seven microfarads times twelve volts: five hundred and sixty-four microcoulombs. About half a millicoulomb: tiny next to a battery, which is why capacitors are for bursts and buffering, rather than for running a project for hours.

Question two. A thousand microfarad capacitor in a power supply sits at twenty-five volts. How much energy does it hold, and how much would it hold at fifty volts?

[pause 6]

Half, times zero point oh oh one farads, times twenty-five squared: about zero point three one joules. At fifty volts, it would hold four times as much, one point two five joules, because energy goes with the square of the voltage.

Question three. A ten microfarad capacitor charges through a one megohm resistor. What's the time constant, and roughly how long until the capacitor is fully charged?

[pause 5]

One megohm times ten microfarads is ten seconds. It reaches sixty-three percent after ten seconds, and is considered full, over ninety-nine percent, after five time constants: about fifty seconds.

Question four. What's the total capacitance of a twenty-two and a forty-seven microfarad capacitor in parallel? In series?

[pause 6]

Parallel: twenty-two plus forty-seven, sixty-nine microfarads. Series, by product over sum: one thousand and thirty-four over sixty-nine, about fifteen microfarads. In series, the total is always smaller than the smallest capacitor.

Question five. A thousand microfarad capacitor charged to five volts supplies a circuit that draws a steady twenty milliamps. The circuit keeps working down to three volts. If the supply drops out, roughly how long does the capacitor keep it running?

[pause 7]

The charge the capacitor can give up while falling two volts is zero point oh oh one farads times two volts: zero point oh oh two coulombs. At zero point oh two coulombs per second, that lasts a tenth of a second. Enough to ride through a glitch; nowhere near enough to replace a battery.

Question six. Two identical capacitors are connected first in parallel, then in series. Compared with one capacitor alone, what's the total each time?

[pause 4]

In parallel, double: the plate area doubles. In series, half: the gap effectively doubles. It's the reverse of resistors, where series doubles and parallel halves.

## Quick recap.

Two plates and a gap. Charge parks on the plates; only the field crosses the dielectric.

Q equals C times V. Capacitance is charge per volt, in farads, and practical values are micro, nano, and picofarads.

What sets the capacitance: bigger plates, a smaller gap, and a better dielectric all raise it.

The energy is half C V squared. Doubling the voltage stores four times the energy.

Series and parallel: parallel adds, and series combines like parallel resistors. The reverse of resistors.

The time constant is R times C. Sixty-three percent after one time constant, full after five. Slow in, fast out, is how a flash works.

It blocks D C, and passes AC. Once charged, no steady current flows, and AC passes more easily as the frequency rises.

And charge outlasts power. Discharge large capacitors through a resistor, and check with a meter. Mind polarity and voltage ratings.

[pause 1]

A capacitor resists changes in voltage. Its partner resists changes in current, stores its energy in a magnetic field instead of an electric one, and mirrors nearly every property in this article. Next comes Inductors.

That's the end of Capacitors.
