---
title: "Stepper Motors: Coils, Drivers, and Why a Machine Loses Its Place"
source: src/content/electronics/stepper_motors.md
---

Flux and Filament. Electronics, Motion. Article three: Stepper Motors. Coils, Drivers, and Why a Machine Loses Its Place.

[pause 1]

A C N C router and a 3D printer both move their axes with stepper motors, and neither knows where its axes are. There's no sensor on the shaft. The controller sends pulses, each pulse turns the motor one small fixed step, and the position is a count of the pulses sent. That's why a machine has to home at every power-up, as the C N C section explains. This article is the electronics underneath: why a motor moves in steps, what the driver board between the controller and the motor does, and why the count can quietly go wrong.

Three ideas cover it.

First, coils switched in turn pull the rotor round. Energize them in sequence, and the rotor follows, one step at a time.

Second, a driver turns two logic signals into coil current. The controller only says "step", and "which way". The driver does the switching, and limits the current.

And third, torque falls with speed. Ask for more than the motor has, and it skips steps, and nothing notices.

## Idea one: coils switched in turn pull the rotor round.

A stepper's rotor carries permanent magnets, and around it sit coils that become electromagnets when current flows. Energize one coil, and the rotor turns to line up with it, then holds there. Energize the next, and it turns again. Unlike a servo, there's no measurement involved: the rotor goes where the magnetic field puts it.

The common motor in machines is a two-phase bipolar stepper: two coils, A and B, and four wires. Bipolar means current flows through each coil in either direction, which reverses its poles. The typical full-step pattern is coil A forward, coil B forward, coil A reversed, coil B reversed, and repeat. In a simple two-pole drawing, each step turns the rotor ninety degrees: up, right, down, left. Reverse the order, and the rotor turns the other way. Stop, and it holds where it is.

A real motor's rotor and stator are cut with many small teeth, so each step is much smaller than ninety degrees. The common hybrid stepper takes one point eight degrees a step: two hundred steps a turn. Such motors are typically rated so each full step is within three or five percent of every other. Those two hundred steps are where calibration starts, when it works out steps per millimetre.

Two kinds of holding come with it. Powered and stopped, the energized coil holds the rotor firmly in place: the holding torque. Unpowered, the permanent magnets still give a weaker hold, the detent torque, which is the slight notchy feel when you turn a disconnected stepper's shaft by hand.

## Finding the coil pairs.

Four wires and two coils means two pairs, and the driver needs each pair on its own outputs. A multimeter on its resistance setting finds them. Two wires of the same coil read the coil's low resistance, and two wires from different coils read open, because the coils aren't connected to each other.

## Idea two: a driver turns two logic signals into coil current.

A coil needs far more current than a microcontroller pin can give, reversed on cue, in the right order. A stepper driver does all of it. The Pololu eh forty-nine eighty-eight carrier, a common one on hobby boards, takes its logic supply from three to five and a half volts, and its motor supply from eight to thirty-five volts. The controller speaks to it with two pins.

Step: each pulse moves the motor one step, or one microstep.

Direction: the level on this pin decides which way.

The driver also has three pins that set the step size, and a small potentiometer that sets the current limit. Its four outputs go to the stepper's two coils. The Arduino pin never carries motor current. The controller's whole job is pulses and a direction, and a G R B L board on a C N C router does exactly this, one driver per axis.

Pololu's page carries two warnings worth hearing twice. Connecting or disconnecting a stepper while the driver is powered can destroy the driver. And the motor supply needs a decoupling capacitor near the board: long power leads can ring with the board's ceramic capacitors, and spike past the thirty-five volt rating.

With the motor's coils on the driver's outputs, the article's sketch turns it one full revolution each way. A small function called turn sends a given number of pulses: the step pin high for a thousand microseconds, then low for a thousand. Each high pulse is one step, and two thousand-microsecond halves make five hundred steps a second. In loop, the sketch sets the direction pin high, which decides the direction for all the pulses that follow, turns two hundred steps, waits a second, sets the direction low, and turns two hundred back. With the step-size pins left unconnected, the driver's internal pull-down resistors select full steps, so two hundred pulses is one turn of a one point eight degree motor.

## Microstepping.

The driver can also split each full step into smaller ones: half, quarter, eighth, or sixteenth, chosen with its step-size pins. It does it by sharing current between the two coils in proportion, which puts the rotor at positions between the full steps. At one sixteenth, the same motor takes three thousand two hundred pulses a turn. The main benefit: smaller microsteps make the motor run more smoothly, and greatly reduce resonance. That's why machines run microstepped, and why the microstep setting appears in the steps-per-millimetre formula.

## The current limit, not the voltage.

Here's the counterintuitive part. Drivers run motors from supplies well above the motor's rated voltage, on purpose. A coil is an inductor, and an inductor resists any change in its current. Every step needs the current to reverse, or rise quickly, and a higher voltage forces that change faster. Pololu puts it directly: a higher voltage "generally allows for higher step rates and stepping torque."

What keeps the coils from burning is that the driver limits the current, switching the supply on and off to hold it at a set value. That value is set with the small potentiometer on the board, and checked by measuring the voltage on its reference pin. For this carrier, Pololu gives the current limit as the reference voltage, divided by eight times the current-sense resistance.

The current-sense resistance is zero point oh six eight ohms on Pololu units made since twenty seventeen. So the reference voltage is eight, times the current, times zero point oh six eight ohms, and a one amp limit needs zero point five four four volts, which Pololu rounds to five hundred and forty millivolts. The board handles about one amp per coil without a heat sink; Pololu rates the chip for two amps per coil only with extra cooling.

Set the limit to the motor's rated current, or below it. Don't set it by measuring at the power supply. The driver acts like a step-down converter, so the supply current can be well below the coil current.

## Idea three: torque falls with speed.

A stepper is strongest standing still, and slowest. As the step rate rises, each coil has less time to reach full current before the next step, and the spinning rotor also generates a voltage that opposes the drive: the back E M F. Less and less time at full current means less torque, the faster the motor runs.

Picture torque against step rate: highest at low speed, and falling as speed rises. A higher supply voltage, with the current limited by the driver, keeps the torque up to a higher speed. Now draw a flat line for the torque the axis needs. Where the motor's curve crosses it, the motor can no longer keep up, and past that speed, it loses steps. A higher supply voltage moves the crossing to the right. The load line doesn't move.

Where the motor's torque falls below what the axis needs, the rotor can't follow the field, and it slips. The pull-out torque is defined this way: measured by accelerating the motor to speed, and adding load "until the motor stalls or misses steps." Acceleration counts too, since getting a heavy carriage up to speed takes torque on top of the cutting or printing load.

Resonance is the other trap. A stepper and its load have a natural frequency, and stepping near it makes the rotor ring. With full steps, it can jump to the wrong position entirely. Microstepping, by not exciting the resonance as much, is the usual cure.

## Why the machine never notices.

A lost step is invisible to the controller. It counted the pulse, so as far as it knows, the axis moved. Every coordinate after that is off by the lost distance. On a printer, the layers above the slip are shifted sideways; on a router, the rest of the cut lands in the wrong place. Only homing, which finds a physical switch, puts the count right again.

That's why a machine's speed and acceleration limits are set by finding the stall and backing off. C N C calibration raises G R B L's maximum rate and acceleration until the motor stalls, then sets them ten to twenty percent below. The torque curve is the reason that margin exists.

## Where you might have seen this.

Stepper motors are in anything that has to move to a position without measuring it. An older optical disc drive moves its laser across the disc with one, and a flatbed scanner moves its scan head with one, through a set of gears. And the notchy, buzzing sound a 3D printer makes as it moves is its steppers, stepping.

## Safety: don't unplug a running motor.

Disconnecting a stepper with the driver powered can destroy the driver, and so can plugging one in. Wire everything with the power off. Drivers run hot at their current limit: Pololu says this chip needs a heat sink, or other cooling, above about one amp per coil. Let a driver and motor cool before touching them. And keep fingers clear of belts and pulleys when testing; a stepper has enough holding torque to pinch.

## Practice.

Four questions on steps, drivers, and limits. Try each one before the answer.

Question one. The driver is set to one eighth step, and drives a one point eight degree motor. How many step pulses make one revolution?

[pause 4]

Two hundred full steps, times eight: one thousand six hundred pulses. Each pulse is one eighth of one point eight degrees: zero point two two five degrees.

Question two. A motor is rated zero point eight amps per coil. On the Pololu carrier, with zero point oh six eight ohm sense resistors, what reference voltage sets the current limit to match?

[pause 6]

Eight, times zero point eight amps, times zero point oh six eight ohms: zero point four three five volts, about four hundred and thirty-five millivolts. That's below one amp, so the board needs no heat sink.

Question three. A stepper's four wires are unlabelled. Your meter reads a few ohms between wires one and three, and open between one and two. Which wires go together?

[pause 4]

One and three are one coil, so two and four are the other. Put one and three on the first coil's outputs, and two and four on the second's. A reading between two and four confirms it.

Question four. A router's rapid moves were sped up, and now its jobs come out offset by a few millimetres partway through. The steps per millimetre are correct. What's happening?

[pause 5]

The motor is losing steps. At the new speed, its torque falls below what the axis needs, so the rotor slips, and G R B L keeps counting as if it hadn't. Lower the maximum rate, and check the acceleration, to ten to twenty percent below where it stalls.

## Quick recap.

Steps: coils energized in turn pull the rotor round. A common hybrid stepper takes one point eight degrees a step, two hundred a turn.

Open loop: there's no sensor on the shaft. The controller counts pulses, so a lost step goes unnoticed until the machine homes.

Coil pairs: two wires of one coil read a low resistance; wires of different coils read open.

The driver: step pulses and a direction level in; coil currents out. Never connect or disconnect a motor while it's powered.

Microstepping: current shared between coils gives steps of a half to a sixteenth. Smoother, less resonance, and more pulses per turn.

The current limit: higher voltage for speed, with the current held by the driver. One amp needs a reference voltage of about zero point five four volts.

And torque and speed. Torque falls as speed rises; past the load, or near resonance, steps are lost. Machine speed limits are set below the stall.

[pause 1]

That completes Motion. The C N C section's Calibration article turns these steps into millimetres. Here, the section continues with Communication, starting with Serial Communication: How an Arduino Talks, Bit by Bit.

That's the end of Stepper Motors.
