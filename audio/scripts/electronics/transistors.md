---
title: "Transistors: Small Currents Controlling Large Ones"
source: src/content/electronics/transistors.md
---

Flux and Filament. Electronics, Components. Article four: Transistors. Small Currents Controlling Large Ones.

[pause 1]

An Arduino Uno pin is rated for twenty milliamps at five volts. A small twelve volt cooling fan draws about a hundred and fifty milliamps. That's seven times the current, at more than twice the voltage, and connecting the fan straight to the pin would destroy the pin, and leave the fan still. Yet a transistor in a package smaller than a pea lets that pin switch the fan on and off, and the pin barely notices.

Two ideas explain how.

First, a transistor is a valve worked by a smaller valve. A small current into one terminal, or a voltage on it, controls a much larger current between the other two. In a bipolar transistor, the large current is a fixed multiple of the small one; that multiple is its gain.

Second, how it's driven decides what it does. Driven fully on, or fully off, a transistor is a switch, and it runs cool. Driven partway, the output follows the input in proportion, and it's an amplifier, which is also where the heat is.

## Idea one: a valve worked by a smaller valve.

The picture is a wide water pipe with a gate in it, and a thin side pipe that works the gate. A trickle through the side pipe opens the gate in proportion, and a much larger flow passes through the main pipe. One milliamp into the side pipe might let a hundred and fifty milliamps through the main one: a current gain of a hundred and fifty. The small flow never joins the big one's job; it only sets how wide the gate opens.

A transistor is that arrangement in silicon, with three terminals. Two carry the main current; the third controls it. There are two great families, built differently, and both appear on the Canadian amateur radio Basic exam.

## Bipolar transistors: N P N and P N P.

A bipolar junction transistor, or B J T, is a three-layer sandwich of doped silicon: either N, P, N, or P, N, P. The middle layer is very thin. Its three terminals are the emitter, the base, which is the thin middle, and the collector. It's two P N junctions back to back, with a base thin enough that the two interact.

In an N P N transistor, a small current flowing into the base, forward-biasing the base-emitter junction exactly like a diode, floods the thin base with electrons from the emitter. Most of them don't stop there. The base is so thin that they're swept straight on into the collector. The result is a collector current many times the base current: the collector current is the gain times the base current.

The current gain, written h F E, or beta, is typically somewhere between a hundred and three hundred for a small transistor. Onsemi's P two N twenty-two twenty-two eh datasheet promises a gain between a hundred and three hundred at a hundred and fifty milliamps: a wide spread, because no two transistors are quite alike. Good circuits are designed so the exact gain doesn't matter.

A P N P transistor is the mirror image: every polarity is reversed. Its emitter sits at the positive side, current flows out of its base to turn it on, and the arrow in its symbol points in. That's why a P N P can't simply replace an N P N in a circuit. The symbol's arrow marks the emitter, and points the way conventional current flows through it. "N P N: Not Pointing iN" remembers which is which.

## Field-effect transistors: controlled by voltage.

A field-effect transistor, or F E T, does the same job by a different mechanism: a voltage, rather than a current, controls the main current. Its terminals are the source, the gate, and the drain, and they map onto the bipolar transistor's. The source corresponds to the emitter, the gate to the base, and the drain to the collector. The main current flows through a channel of doped silicon between source and drain, either N-type, an N-channel F E T, or P-type, a P-channel F E T. Charge carriers enter the channel at the source, and leave at the drain, which is where the names come from.

The most common kind is the MOSFET: metal-oxide-semiconductor F E T. Its gate is a metal plate sitting on a layer of insulating oxide, so it's literally one plate of a tiny capacitor.

Put a positive voltage on an N-channel MOSFET's gate, and its field draws electrons into the P-type silicon just under the oxide, forming an N-type channel that joins source to drain. Above the gate threshold voltage, current flows; below it, none does. Because the gate sits on an insulator, essentially no current flows into the gate once it's charged. Infineon rates the I R L Z forty-four N's gate leakage at no more than a hundred nanoamps. That's what makes a F E T a high-impedance device: it controls amps while drawing almost nothing from whatever drives it.

The older junction F E T, or JFET, uses a reverse-biased P N junction as its gate, instead of an oxide layer. Its channel is open with the gate at zero volts, and more reverse bias on the gate widens the junction's depletion zone, the region emptied of free carriers, into the channel, and squeezes it shut. At zero volts on the gate, the channel is wide open. At minus one volt, it's narrower, and less current flows. Further negative, the zones meet, and pinch the channel off. A JFET works backwards from a MOSFET: decreasing the gate's reverse bias opens the channel, and increases the current.

## Idea two: switch or amplifier.

Back to the N P N transistor driving the fan. As the base current rises from zero, the transistor passes through three regions.

Cutoff: no base current, no collector current. The transistor is an open switch.

Active: the collector current is the gain times the base current. Small changes in base current make proportionally larger changes in collector current. This is the amplifier region.

And saturation: the transistor is fully on, with only a few tenths of a volt across it. More base current can't raise the collector current any further, because the load now limits it. The fan's eighty ohms, across the eleven point seven volts left after the transistor's zero point three, allows eleven point seven over eighty, about a hundred and forty-six milliamps, and that's all there is. The gain only applies in the middle. At the top, the fan, not the transistor, sets the current.

A transistor driven back and forth between cutoff and saturation behaves like a switch, which is how almost every transistor in a computer and a microcontroller is used.

## Why a switch must be fully on or fully off.

The transistor's own heat is the power across it: the voltage between collector and emitter, times the current through it. That's what makes the middle region dangerous for a switch.

Off, it has twelve volts across it, but no current: zero watts.

Fully on, a hundred and forty-six milliamps flow through it, but the P two N twenty-two twenty-two eh's saturation voltage is at most zero point three volts: about forty-four milliwatts.

Half on, it has six volts across it, and seventy-five milliamps through it: four hundred and fifty milliwatts. Ten times as much, and most of the part's six hundred and twenty-five milliwatt rating.

Off: no current. Fully on: almost no voltage. Halfway: plenty of both. Excessive heat is the commonest way transistors die, and a switch left halfway on is the commonest way to cook one. Drive it hard into saturation, or not at all.

## Switching the fan with an N P N transistor.

To be sure of saturation, designers don't rely on the typical gain. The P two N twenty-two twenty-two eh datasheet guarantees its zero point three volt saturation voltage at a hundred and fifty milliamps, with a base current of fifteen milliamps: a "forced gain", collector current divided by base current, of just ten. That's the usual rule of thumb for a hard switch.

The circuit: an Arduino pin drives the transistor's base through a two hundred and seventy ohm resistor. The emitter goes to ground. The collector connects to the bottom of the twelve volt fan, whose top goes to plus twelve volts, with a one N four oh oh one diode across the fan, cathode to plus twelve. It's a low-side switch: the transistor sits between the load and ground.

The base-emitter junction is a diode, so the base sits about zero point eight volts above ground when saturated. The base resistor gets the rest of the pin's five volts. Five minus zero point eight, divided by fifteen milliamps, is two hundred and eighty ohms; the nearest standard value, two hundred and seventy, gives fifteen point six milliamps.

That's within the pin's twenty milliamp rating, and the hundred and forty-six milliamps through the fan come from the twelve volt supply, not the pin. The emitter connects to the same ground as the Arduino, so the two supplies share a reference. And the diode across the fan is the flyback diode that catches the motor coil's spike when the transistor turns off.

## Switching bigger loads with a MOSFET.

A bipolar transistor needs base current in proportion to its load: fifteen milliamps to switch a hundred and fifty. So a two amp load would need two hundred milliamps, ten times what the pin can give. A MOSFET's gate needs essentially none, so for anything heavier than a few hundred milliamps, a MOSFET is the better switch.

The circuit: an Arduino pin drives the gate of an I R L Z forty-four N, an N-channel MOSFET, through a two hundred and twenty ohm resistor, with a ten kilohm resistor from the gate to ground. The source goes to ground, and the drain switches a twelve volt load, with a flyback diode across it.

Three details matter.

First, choose a logic-level MOSFET. The gate threshold voltage is where the MOSFET starts to conduct, not where it's fully on. The I R L Z forty-four N's threshold is one to two volts, and Infineon specifies its on-resistance at five volts on the gate, zero point oh two five ohms, and at four volts, zero point oh three five ohms, so a five volt pin turns it fully on. Many power MOSFETs are specified only at ten volts, and run half-on, and hot, from a microcontroller pin. On a three point three volt board, choose a part whose on-resistance is specified at three point three volts or below; the I R L Z forty-four N's isn't.

Second, the gate resistor. The gate is a capacitor, so at the instant the pin switches, it draws a brief rush of current to charge it. Two hundred and twenty ohms limits that to five over two twenty, about twenty-three milliamps, for a moment.

Third, the pull-down. While an Arduino resets or boots, its pins are inputs, and a floating gate could leave the MOSFET half-on, the hottest place to be. The ten kilohms holds the gate at zero volts until the sketch takes over.

Fully on, a MOSFET behaves like a small resistor, so its heat is the current squared, times the resistance. At the fan's hundred and forty-six milliamps, the I R L Z forty-four N dissipates about half a milliwatt. At five amps, it would dissipate zero point six two five watts, and with no heatsink, a metal block that draws heat away, its junction-to-air thermal resistance of sixty-two degrees per watt means a rise of about thirty-nine degrees: warm, but fine. The headline "forty-seven amps" on the datasheet assumes the case is held at twenty-five degrees on a large heatsink, which a hobby build never achieves.

## Amplifying.

In the active region, the output follows the input in proportion. A small varying current into the base produces a collector current many times larger, with the same shape, and a resistor in the collector turns that current into a voltage. That's an amplifier: a circuit that increases the size, the amplitude, of a signal. How much bigger is its gain, the ratio of output to input, which can be a voltage gain, a current gain, or a power gain, and is often quoted in decibels.

A good amplifier is linear: twice the input gives twice the output, so the shape is preserved. Push it too hard, and the output runs into saturation at one end, and cutoff at the other. The peaks are flattened, and the signal is distorted. An amplifier copies the shape at a larger size, until the signal runs out of supply.

Two other properties come up constantly.

Efficiency is the useful output power, divided by the DC power the amplifier draws from its supply. The rest becomes heat in the transistors.

Feedback is part of the output fed back to the input. Fed back in opposition, negative feedback, it makes an amplifier more stable and linear. Fed back in step, positive feedback, enough of it makes the amplifier feed itself, and it oscillates: it produces a signal of its own, which is exactly how radio transmitters, and every clock in a microcontroller, generate their frequencies.

Designing amplifiers is a subject of its own. What matters here is that it's the same transistor, driven in its middle region instead of at its ends.

## The parts you'll meet.

A handful of transistors cover nearly every hobby job, and the pin order differs from part to part, so always check the datasheet's pinout before wiring one. The P two N twenty-two twenty-two eh's order is collector, base, emitter; the older metal-can two N twenty-two twenty-two eh, and many similar parts, use emitter, base, collector. Check every time.

Small-signal N P N and P N P. The P two N twenty-two twenty-two eh is an N P N rated for forty volts, six hundred milliamps, and six hundred and twenty-five milliwatts, and it has P N P partners in the same small plastic T O ninety-two shape. They switch L E Ds, relays, and small fans, and amplify audio and radio signals. Its three hundred megahertz gain-bandwidth product, roughly the frequency at which its gain falls to one, makes it useful well into radio frequencies.

The logic-level power MOSFET. The I R L Z forty-four N is N-channel, rated fifty-five volts, and zero point oh two five ohms at a five volt gate. It switches motors, L E D strips, heaters, and solenoids straight from a microcontroller pin.

P-channel MOSFETs and P N Ps are the mirror images, with every polarity reversed. They switch on the positive side of a load, the high side, such as cutting power to a whole section of a circuit.

And the JFET: normally on, turned off by reverse bias on its gate, with very high input impedance. It's found in the input stages of test instruments, microphones, and sensitive radio receivers.

## Testing a transistor.

A multimeter's diode-test mode checks a bipolar transistor, because it's two junctions sharing a base. On an N P N, with the red probe on the base, both the base-emitter and base-collector junctions read about zero point six to zero point seven volts, and reversed, they read O L. Between collector and emitter, it should read O L both ways. A low reading between collector and emitter means the transistor has failed short, the usual result of overheating. Some multimeters also have an h F E socket that measures gain directly. MOSFETs are harder to test this simply, and their gates can be damaged by static, so handle loose ones by the package, rather than the leads.

## Safety.

Transistors at hobby voltages can't hurt you, but they can destroy themselves, and the circuits they switch.

Heat, flyback, and ratings. Keep a switching transistor fully on or fully off; partway is where it overheats. Check the power: collector-emitter voltage times collector current for a bipolar transistor, or the current squared times the on-resistance for a MOSFET, and add a heatsink if it's more than about a watt in a T O two twenty package. Always fit a flyback diode across a motor, relay, or solenoid. Stay inside the voltage and current ratings: the P two N twenty-two twenty-two eh is rated for forty volts and six hundred milliamps, and its six hundred and twenty-five milliwatts is at twenty-five degrees ambient, falling by five milliwatts for every degree warmer. Anything switching mains belongs in a properly rated, enclosed module, never on a breadboard.

## Practice.

Six quick questions. Try each one before the answer.

Question one. An N P N transistor with a gain of two hundred, operating in its active region, has zero point four milliamps flowing into its base. What's the collector current?

[pause 4]

The gain times the base current: two hundred times zero point four milliamps, eighty milliamps. That's as long as the load allows that much. If it doesn't, the transistor saturates, and the load sets the current.

Question two. A P two N twenty-two twenty-two eh will switch a twelve volt relay coil drawing sixty milliamps, from a five volt pin. Using a forced gain of ten, and zero point eight volts for the base, what base resistor?

[pause 7]

The base needs sixty over ten, six milliamps. Five minus zero point eight, divided by zero point oh oh six, is seven hundred ohms. Take the next E twelve value down, six hundred and eighty ohms, which gives six point two milliamps: a forced gain of about nine point seven, just inside the usual ten to one rule for driving a transistor hard into saturation. Rounding up would starve the base. And fit a flyback diode across the coil.

Question three. Match each bipolar terminal to its field-effect equivalent.

[pause 4]

Emitter to source, base to gate, collector to drain. In both, the control terminal is the middle one in the list, and the main current flows between the other two.

Question four. A MOSFET specified only at a ten volt gate is driven from a five volt Arduino pin to switch a three amp load, and it gets too hot to touch. What's wrong, and what's the fix?

[pause 5]

At five volts on the gate, it isn't fully on. It's in the region between off and on, with both voltage and current across it, so it dissipates far more than its datasheet on-resistance suggests. Use a logic-level MOSFET whose on-resistance is specified at five volts or lower, such as the I R L Z forty-four N.

Question five. An N-channel JFET's gate is at minus two volts. What happens to the drain current if the gate moves to minus one volt?

[pause 4]

It increases. Less reverse bias shrinks the depletion zone, widening the channel.

Question six. An amplifier's output looks like the input on small signals, but on loud passages, the peaks come out flattened. What's happening?

[pause 4]

On large signals, the transistor is being driven out of its linear active region, into saturation and cutoff, so the output can't swing any further, and the peaks are clipped. The amplifier has become non-linear, and the output is distorted. Reduce the input, or lower the gain.

## Quick recap.

A valve worked by a valve. A small current, in a bipolar transistor, or a voltage, in a F E T, controls a much larger current.

Bipolar transistors have a collector, base, and emitter. They're N P N or P N P, with polarities reversed. In the active region, the collector current is the gain times the base current.

Field-effect transistors have a drain, gate, and source, and are N-channel or P-channel. MOSFET gates draw almost no current; a JFET is opened by reducing reverse bias.

Three regions: cutoff, which is off; active, the amplifier; and saturation, fully on, with the current set by the load.

Switches run cool: fully on, or fully off. Halfway on is where transistors overheat and fail.

Driving loads. A bipolar transistor gets a base resistor for a forced gain of ten. Bigger loads get a logic-level MOSFET, with a gate resistor and a pull-down. And always a flyback diode on coils.

Amplifiers. Gain is output over input. Overdriven means distorted; positive feedback means oscillation; and efficiency is output over DC input.

And check the pinout. Pin order varies between parts, even with the same number.

[pause 1]

A transistor switches electrically. Next comes Relays, which switch mechanically: a coil moves real contacts, so the controlling circuit and the load share no wire, and the load can be AC or DC.

That's the end of Transistors.
