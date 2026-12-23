---
date: "2026-12-23 12:00"
title: "Stepper Motors: Coils, Drivers, and Why a Machine Loses Its Place"
description: "How a stepper turns in fixed steps, how a driver like the A4988 turns STEP and DIR pulses into coil current, setting its current limit, and why steps get lost."
heading: "Stepper Motors"
level: Beginner
section: electronics
deck:
  file: /downloads/electronics/stepper_motors.apkg
  cards: 13
  blurb: "Coils switched in turn, the A4988's STEP and DIR, microstepping, setting the current limit, and why steps get lost."
  detail: "13 concept cards. They join your *Flux & Filament* deck under *Electronics*, in *Motion*, beside the cards from any other article you've added."
---

:::about
The second article in **Motion**, after [PWM and Servos](/electronics/pwm_and_servos/). It builds on [Magnetism and Electromagnetism](/electronics/magnetism/) (a coil carrying current is a magnet) and [Inductors](/electronics/inductors/#idea-one-inductance-resists-change) (a coil resists changes in its current). The machines it explains are in [CNC](/cnc/axes_and_coordinate_systems/) and 3D Printing.
:::

A CNC router and a 3D printer both move their axes with stepper motors, and neither knows where its axes are. There's no sensor on the shaft. The controller sends pulses, each pulse turns the motor one small fixed step, and the position is a count of the pulses sent. [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) explains why that forces a machine to home at every power-up. This article is the electronics underneath: why a motor moves in steps, what the driver board between the controller and the motor does, and why the count can quietly go wrong.

Three ideas cover it:

1. **Coils switched in turn pull the rotor round.** Energize them in sequence and the rotor follows, one step at a time.
2. **A driver turns two logic signals into coil current.** The controller only says "step" and "which way"; the driver does the switching, and limits the current.
3. **Torque falls with speed.** Ask for more than the motor has and it skips steps, and nothing notices.

## Idea One: Coils Switched in Turn Pull the Rotor Round

A stepper's rotor carries permanent magnets, and around it sit coils that become electromagnets when current flows, as [Magnetism and Electromagnetism](/electronics/magnetism/) describes. Energize one coil and the rotor turns to line up with it, then holds there. Energize the next and it turns again. Unlike a servo, there's no measurement involved: the rotor goes where the magnetic field puts it.

The common motor in machines is a **two-phase bipolar** stepper: two coils, A and B, four wires. "Bipolar" means current flows through each coil in either direction, which reverses its poles. Wikipedia gives the typical full-step driving pattern: A+, B+, A−, B−, and repeat.

<figure>
  <img src="/images/electronics/stepper_motors/sequence.svg" alt="Four full steps of a two-phase bipolar stepper, driven A plus, B plus, A minus, B minus. In each step one coil is energized and the rotor's north pole turns to the pole that coil makes south: up, then right, then down, then left. The rotor is drawn with two poles, so each step is 90 degrees; a real hybrid motor's toothed rotor makes each step 1.8 degrees, 200 a turn." width="900" loading="lazy">
  <figcaption>Reverse the order and the rotor turns the other way. Stop, and it holds where it is.</figcaption>
</figure>

A real motor's rotor and stator are cut with many small teeth, so each step is much smaller than the figure's 90°. The common hybrid stepper takes **1.8° a step, 200 steps a turn**, and Wikipedia notes that such motors are typically rated so each full step is within 3% or 5% of every other. Those 200 steps are where [Calibration](/cnc/calibration/#idea-two-steps-per-millimetre-comes-from-the-drive) starts when it works out steps per millimetre.

Two kinds of holding come with it. Powered and stopped, the energized coil holds the rotor firmly in place, the **holding torque**. Unpowered, the permanent magnets still give a weaker hold, the **detent torque**, which is the slight notchy feel when you turn a disconnected stepper's shaft by hand.

### Finding the Coil Pairs

Four wires and two coils means two pairs, and the driver needs each pair on its own outputs. A multimeter on its resistance setting ([Using a Multimeter](/electronics/tools/multimeter/)) finds them: two wires of the same coil read the coil's low resistance, and two wires from different coils read open, because the coils aren't connected to each other.

## Idea Two: A Driver Turns Two Logic Signals Into Coil Current

A coil needs far more current than a microcontroller pin can give, reversed on cue, in the right order. A **stepper driver** does all of it. The Pololu A4988 carrier, a common one on hobby boards, takes its logic supply from 3 to 5.5 V and its motor supply from 8 to 35 V, and the controller speaks to it with just two pins:

- **STEP** — each pulse moves the motor one step, or one microstep.
- **DIR** — the level on this pin decides which way.

<figure>
  <img src="/images/electronics/stepper_motors/driver.svg" alt="Wiring blocks. An Arduino sends STEP pulses on one pin and a DIR level on another to an A4988 driver, which takes a 3 to 5.5 volt logic supply and an 8 to 35 volt motor supply, has three pins that set the step size and a potentiometer that sets the current limit. The driver's four outputs, 1A and 1B, 2A and 2B, go to the stepper's two coils. A 12 volt motor supply with a capacitor at VMOT feeds the driver. The Arduino pin never carries motor current." width="900" loading="lazy">
  <figcaption>The controller's whole job is pulses and a direction. A GRBL board on a CNC router does exactly this, one driver per axis.</figcaption>
</figure>

Pololu's page also carries two warnings worth reading twice. Connecting or disconnecting a stepper while the driver is powered can destroy the driver. And the motor supply needs a decoupling capacitor near the board: long power leads can ring with the board's ceramic capacitors and spike past the 35 V rating.

With the motor's coils on 1A/1B and 2A/2B, this sketch turns it one full revolution each way:

```cpp title="One turn each way with an A4988"
const int stepPin = 3;
const int dirPin = 4;

void setup() {
  pinMode(stepPin, OUTPUT);
  pinMode(dirPin, OUTPUT);
}

void turn(int steps) {
  for (int i = 0; i < steps; i++) {
    digitalWrite(stepPin, HIGH);    // (1)
    delayMicroseconds(1000);
    digitalWrite(stepPin, LOW);
    delayMicroseconds(1000);
  }
}

void loop() {
  digitalWrite(dirPin, HIGH);       // (2)
  turn(200);                        // (3)
  delay(1000);
  digitalWrite(dirPin, LOW);
  turn(200);
  delay(1000);
}
```

1. Each HIGH pulse on STEP is one step. Two 1,000 µs halves make 500 steps a second.
2. DIR set before the pulses decides the direction for all of them.
3. With MS1 to MS3 left unconnected, the A4988's internal pull-down resistors select full steps, so 200 pulses is one turn of a 1.8° motor.

### Microstepping

The A4988 can also split each full step into smaller ones: half, quarter, eighth or sixteenth, chosen with its MS1 to MS3 pins. It does it by sharing current between the two coils in proportion, which puts the rotor at positions between the full steps. At 1/16, the same motor takes 3,200 pulses a turn. Wikipedia notes the main benefit: smaller microsteps make the motor run more smoothly and greatly reduce resonance. That's why machines run microstepped, and why the microstep setting appears in the steps-per-millimetre formula.

### The Current Limit, Not the Voltage

Here's the counterintuitive part: drivers run motors from supplies well above the motor's rated voltage, on purpose. A coil is an inductor, and [Inductors](/electronics/inductors/#idea-one-inductance-resists-change) shows that an inductor resists any change in its current. Every step needs the current to reverse or rise quickly, and a higher voltage forces that change faster. Pololu puts it directly: a higher voltage "generally allows for higher step rates and stepping torque."

What keeps the coils from burning is that the driver limits the current, switching the supply on and off to hold it at a set value. That value is set with a small potentiometer on the board, checked by measuring the voltage on its **VREF** pin. For the A4988 carrier, Pololu gives:

> current limit = VREF ÷ (8 × R<sub>CS</sub>)

R<sub>CS</sub> is the board's current-sense resistance, 0.068 Ω on Pololu units made since 2017. So VREF = 8 × current × 0.068 Ω, and a 1 A limit needs 8 × 1 × 0.068 = 0.544 V, which Pololu rounds to 540 mV. The board handles about 1 A per coil without a heat sink; Pololu rates the chip for 2 A per coil only with extra cooling.

Set the limit to the motor's rated current, or below it. Don't set it by measuring at the power supply: Pololu notes that the driver acts like a step-down converter, so the supply current can be well below the coil current.

## Idea Three: Torque Falls With Speed

A stepper is strongest standing still and slowest. As the step rate rises, each coil has less time to reach full current before the next step, and the spinning rotor also generates a voltage that opposes the drive, the back-EMF (electromotive force). Wikipedia sums up the result: less and less time at full current, and so less torque, the faster the motor runs.

<figure>
  <img src="/images/electronics/stepper_motors/torque.svg" alt="A sketch of stepper torque against step rate. Torque is highest at low speed and falls as speed rises. A higher supply voltage with the current limited by the driver keeps torque up to a higher speed. A dashed horizontal line is the torque the axis needs. Where each curve crosses it, the motor can no longer keep up, and past that speed it loses steps." width="900" loading="lazy">
  <figcaption>A higher supply voltage moves the crossing to the right. The load line doesn't move.</figcaption>
</figure>

Where the motor's torque falls below what the axis needs, the rotor can't follow the field, and it slips. Wikipedia defines the **pull-out torque** this way: measured by accelerating the motor to speed and adding load "until the motor stalls or misses steps." Acceleration counts too, since getting a heavy carriage up to speed takes torque on top of the cutting or printing load.

Resonance is the other trap. Wikipedia notes that a stepper and its load have a natural frequency, and stepping near it makes the rotor ring; with full steps it can jump to the wrong position entirely. Microstepping, by not exciting the resonance as much, is the usual cure.

### Why the Machine Never Notices

A lost step is invisible to the controller. It counted the pulse, so as far as it knows the axis moved. Every coordinate after that is off by the lost distance: on a printer, the layers above the slip are shifted sideways; on a router, the rest of the cut lands in the wrong place. Only homing, which finds a physical switch, puts the count right again.

That's why a machine's speed and acceleration limits are set by finding the stall and backing off: [Calibration](/cnc/calibration/#idea-four-how-fast-and-how-hard) raises GRBL's maximum rate and acceleration until the motor stalls, then sets them 10 to 20% below. The torque curve is the reason that margin exists.

## Where You Might Have Seen This

Stepper motors are in anything that has to move to a position without measuring it. An older optical disc drive moves its laser across the disc with one, and a flatbed scanner moves its scan head with one through a set of gears; Wikipedia pictures both. The notchy, buzzing sound a 3D printer makes as it moves is its steppers, stepping.

## Safety: Don't Unplug a Running Motor

Disconnecting a stepper with the driver powered can destroy the driver, and so can plugging one in. Wire everything with the power off. Drivers run hot at their current limit: Pololu says the A4988's chip needs a heat sink or other cooling above about 1 A per coil. Let a driver and motor cool before touching them. Keep fingers clear of belts and pulleys when testing; a stepper has enough holding torque to pinch.

## Practice

Four questions on steps, drivers and limits.

::::question[1. Microsteps per Turn]{collapsed}
An A4988 is set to 1/8 step and drives a 1.8° motor. How many STEP pulses make one revolution?

:::tip[Solution]{collapsed}
200 full steps × 8 = **1,600 pulses**. Each pulse is one eighth of 1.8°, or 0.225°.
:::
::::

::::question[2. Setting VREF]{collapsed}
A motor is rated 0.8 A per coil. On a Pololu A4988 carrier with 0.068 Ω sense resistors, what VREF sets the current limit to match?

:::tip[Solution]{collapsed}
VREF = 8 × 0.8 A × 0.068 Ω = **0.435 V**, about 435 mV. That's below 1 A, so the board needs no heat sink.
:::
::::

::::question[3. Coil Pairs]{collapsed}
A stepper's four wires are unlabelled. Your meter reads a few ohms between wires 1 and 3, and open between 1 and 2. Which wires go together?

:::tip[Solution]{collapsed}
**1 and 3 are one coil**, so 2 and 4 are the other. Put 1 and 3 on 1A and 1B, and 2 and 4 on 2A and 2B. A reading between 2 and 4 confirms it.
:::
::::

::::question[4. Faster Rapids]{collapsed}
A router's rapids were raised, and now its jobs come out offset by a few millimetres partway through. The steps per millimetre are correct. What's happening?

:::tip[Solution]{collapsed}
**The motor is losing steps.** At the new speed its torque falls below what the axis needs, so the rotor slips, and GRBL keeps counting as if it hadn't. Lower the maximum rate (and check the acceleration) to 10 to 20% below where it stalls, as Calibration describes.
:::
::::

## Quick Recap

:::recap
- **Steps**
  Coils energized in turn (A+, B+, A−, B−) pull the rotor round. A common hybrid stepper: 1.8°, 200 steps a turn.
- **Open loop**
  No sensor on the shaft. The controller counts pulses, so a lost step goes unnoticed until the machine homes.
- **Coil pairs**
  Two wires of one coil read a low resistance; wires of different coils read open.
- **Driver**
  STEP pulses and a DIR level in; coil currents out. A4988: logic 3–5.5 V, motor 8–35 V. Never connect or disconnect a motor while powered.
- **Microstepping**
  Current shared between coils gives steps of 1/2 to 1/16; smoother, less resonance, and more pulses per turn.
- **Current limit**
  Higher voltage for speed, with the current held by the driver. A4988 carrier: VREF = 8 × I × 0.068 Ω; 1 A needs about 0.54 V.
- **Torque and speed**
  Torque falls as speed rises; past the load, or near resonance, steps are lost. Machine speed limits are set below the stall.
:::

::flashcards

## What's Next

The steps a driver counts become millimetres in the machine's settings. **[Calibration](/cnc/calibration/)** works out steps per millimetre from the motor, the microstep setting and the drive, and sets the speed limits this article explained.

## Further Reading

**Reference**

- [Pololu: A4988 Stepper Motor Driver Carrier](https://www.pololu.com/product/1182) — wiring, microstep settings, the current-limit formula, and the warnings
- [Wikipedia: Stepper motor](https://en.wikipedia.org/wiki/Stepper_motor) — bipolar windings, microstepping, torque against speed, pull-out torque and resonance

**Related Articles**

- [Inductors](/electronics/inductors/) — why a coil resists changes in its current
- [PWM and Servos](/electronics/pwm_and_servos/) — the other motor an Arduino drives, which measures its own position
- [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) — homing, the fix for a count that can't be trusted after power-off
