---
title: "DC Motors and H-Bridges: Direction, Speed and Braking From an Arduino"
source: src/content/electronics/dc_motors.md
---

Flux and Filament. Electronics, Motion. Article two: DC Motors and H-Bridges. Direction, Speed and Braking From an Arduino.

[pause 1]

A transistor and a P W M pin will run a DC motor at any speed, as P W M and Servos showed with a fan. They can't make it run backwards. A brushed DC motor reverses when the voltage across it is reversed, and a single switch to ground can only connect or disconnect it. Reversing takes four switches arranged in an H, and the arrangement is common enough that it comes as one chip.

Three ideas cover it.

First, voltage sets speed; load sets current. A spinning motor makes a voltage of its own that limits its current, so a stalled motor draws the most.

Second, an H-bridge reverses the voltage. Four switches, closed in diagonal pairs, send current through the motor either way, and two other combinations brake it, or let it coast.

And third, a driver chip does the switching. Two logic pins choose forward, reverse, brake, or coast, and P W M on one of them sets the speed.

## Idea one: voltage sets speed; load sets current.

A brushed DC motor is a coil on a shaft, between permanent magnets. Current through the coil makes it a magnet, and it turns to line up with the field. Just before it gets there, the commutator, a split ring on the shaft that the stationary brushes press against, reverses the current through the coil, so the coil keeps being pushed round. Reverse the supply's polarity, and the motor turns the other way.

What surprises people is how the current behaves. A spinning coil in a magnetic field is also a generator, so the motor produces a voltage of its own that opposes the supply: the back E M F, or back electromotive force. That's why a running motor doesn't seem to have the low resistance of the wire in its winding. The faster it spins, the bigger the back E M F, and the less current flows. Two relationships sum it up: speed is proportional to the voltage across the coil after its resistance, and torque is proportional to the current.

So a motor with nothing to turn spins fast, and draws little. Loading it slows it, which shrinks the back E M F, and lets more current through, which makes more torque. And a motor held still, stalled, has no back E M F at all. Only its winding's resistance limits the current, and Ohm's law gives the result. Take a small six volt motor that stalls at eight hundred milliamps: its winding is about six over zero point eight, seven and a half ohms. Eight hundred milliamps is forty times the twenty milliamps an Arduino pin is rated for, and it's the number a driver has to survive whenever the motor starts, or jams.

## Idea two: an H-bridge reverses the voltage.

With one switch, current can only flow through the motor one way. An H-bridge puts the motor across the middle of four switches, two on each side, between the supply and ground. The name comes from the shape of the schematic, with the motor as the crossbar. Call the switches S one and S two, top and bottom on the left; and S three and S four, top and bottom on the right.

Closing one diagonal pair, S one and S four, puts the supply across the motor one way. The other pair, S three and S two, reverses it. Two more combinations stop the motor, differently.

Brake: both bottom switches closed, connecting the motor's terminals together. The result is a sudden stop: the spinning motor's own back E M F drives current through that short, and the current opposes the motion.

Coast: all four open. The motor is effectively disconnected, and it runs down by friction.

One combination must never happen. Closing both switches on the same side, S one and S two, connects the supply straight to ground through them: a short circuit called shoot-through. A driver chip is built so its inputs can't ask for it. Two diagonal pairs for the two directions; never both switches on one side.

## Idea three: a driver chip does the switching.

Building an H-bridge from four MOSFETs works, but a driver chip packs the bridge, the logic that prevents shoot-through, and protection, into one part. The Pololu carrier for Texas Instruments' D R V eighty-eight thirty-three is a typical small one: two H-bridges, so two motors, from a two point seven to ten point eight volt motor supply. It gives about one point two amps per motor continuously, and two amps peak, with inputs that accept three or five volt logic.

Each motor has two input pins, input one and input two, and T I's datasheet gives what each combination does. Both low: coast, with the outputs off. Input one low, input two high: reverse. Input one high, input two low: forward. And both high: brake.

## Speed with P W M.

Speed comes from switching one of those inputs with P W M. The datasheet lists two ways for each direction, and they differ in what happens between pulses.

P W M on input one, with input two low: forward, then coast, every cycle. T I calls it fast decay.

Input one high, with P W M on input two: forward, then brake. T I calls it slow decay. Here, the P W M pin is high for the braking part, so a higher analog write value means a slower motor.

The datasheet's names, fast and slow decay, describe how quickly the motor's current dies away in the gaps. The first is the simpler one to start with, since the number you write is the share of time driven.

The article's sketch ramps a motor up forward, then up in reverse. It uses pins nine and ten, both P W M pins; note that the Servo library takes those over, so a sketch with a servo needs different pins for the motor. A small function called drive takes a speed. For positive speeds, it pulses input one, with input two low; for negative speeds, the reverse. Those are the datasheet's fast-decay rows. In loop, the sketch ramps the speed up from zero to full in steps of five, twenty milliseconds apart. Then it sets both inputs high, the datasheet's brake, so the motor stops sharply before reversing, and waits half a second. Then it ramps up in reverse, and finally drives zero, which puts both inputs low: coast.

## Current, heat, and supply.

The ratings are generous on paper, and tight in practice. Pololu notes that the datasheet recommends at most one and a half amps per channel continuously, but that the chip "will overheat at lower currents" without cooling. In its tests at room temperature, one and a half amps per channel lasted about a minute, before the chip's thermal protection cut in. Choose a motor whose running current sits well below one point two amps, and remember that its stall current is what flows each time it starts.

The motor supply also matters. Running the board from less than five volts slightly reduces the current it can deliver. The motor's own supply goes to the driver's motor input; the Arduino supplies only the logic signals, with its ground connected to the driver's.

## Where you might have seen this.

Brushed DC motors are in most battery-powered things that spin: toy cars, cordless screwdrivers, a car's power windows, and windshield wipers. Anything that runs both ways from one motor, like a power window going up and down, reverses the voltage across it, which is the H-bridge's job.

## Safety: stall current and spinning parts.

A stalled motor draws its maximum current continuously, and both the motor and the driver heat up fast. If a motor jams, cut its power. Size wires and the supply for the stall current, not the running current. And keep fingers and loose clothing away from anything a motor turns: a small motor through a gearbox can have far more torque than its size suggests.

## Practice.

Four questions on motors, bridges, and drivers. Try each one before the answer.

Question one. A twelve volt motor's winding measures four ohms. What current does it draw when stalled?

[pause 4]

With no back E M F, only the winding limits it: twelve volts over four ohms, three amps. That's beyond the D R V eighty-eight thirty-three's two amp peak, so this motor needs a bigger driver.

Question two. In the H-bridge, S one and S four drive the motor forward. Which pair reverses it, and which pair must never close together?

[pause 4]

S three and S two reverse it. S one with S two, or S three with S four, would short the supply to ground through one side: shoot-through.

Question three. A sketch holds input one high, and writes an analog value of two hundred to input two. Why does the motor run slower than with a value of fifty?

[pause 5]

This is the datasheet's slow-decay mode. With input one high, the motor is driven forward while input two is low, and brakes while it's high. A value of two hundred keeps input two high about seventy-eight percent of the time, so the motor is driven only about twenty-two percent of each cycle.

Question four. A motor drives a small winch. Given a heavier weight to lift, it slows down. Does its current go up, or down?

[pause 4]

Up. Slower means less back E M F, so more current flows, which is what makes the extra torque. Current follows the load: the more torque the motor has to make, the more it draws, up to the stall current.

## Quick recap.

A brushed DC motor is a coil between magnets, kept turning by the commutator. Reverse the voltage, reverse the motor.

Back E M F is the spinning motor's own voltage, opposing the supply. Speed follows voltage; torque follows current.

Stall: no back E M F, so the current is the supply over the winding resistance. The most it ever draws.

The H-bridge: four switches. Diagonal pairs for forward and reverse; the bottom pair to brake; all open to coast. Never both on one side: shoot-through.

The D R V eighty-eight thirty-three: two bridges, two point seven to ten point eight volts, about one point two amps continuous per motor. High-low is forward, low-high reverse, high-high brake, and low-low coast.

And P W M speed. P W M on one input with the other low gives drive and coast. With the other input high, it's drive and brake, with the duty inverted.

[pause 1]

A DC motor runs until it's told to stop, and nothing in it knows how far it has turned. Next comes Stepper Motors, which move a fixed angle per pulse instead: how a machine positions an axis without measuring it.

That's the end of DC Motors and H-Bridges.
