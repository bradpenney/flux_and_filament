---
date: "2026-12-23 15:00"
title: "DC Motors and H-Bridges: Direction, Speed and Braking From an Arduino"
description: "How a brushed DC motor turns, why it draws most current when stalled, how an H-bridge reverses it, and driving one with a DRV8833 and PWM."
heading: "DC Motors and H-Bridges"
level: Beginner
section: electronics
deck:
  file: /downloads/electronics/dc_motors.apkg
  cards: 12
  blurb: "Back-EMF and stall current, the four switches that reverse a motor, brake and coast, and a DRV8833 driven with PWM."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *Electronics*, in *Motion*, beside the cards from any other article you've added."
---

:::about
The second article in **Motion**, after [PWM and Servos](/electronics/pwm_and_servos/). It uses [Transistors](/electronics/transistors/#switching-bigger-loads-with-a-mosfet) (a pin switching a motor through a MOSFET), [Ohm's Law and Power](/electronics/ohms_law/), and `analogWrite()` from PWM and Servos.
:::

A transistor and a PWM pin will run a DC motor at any speed, as [PWM and Servos](/electronics/pwm_and_servos/#idea-two-a-transistor-lets-pwm-run-bigger-loads) showed with a fan. They can't make it run backwards. A brushed DC motor reverses when the voltage across it is reversed, and a single switch to ground can only connect or disconnect it. Reversing takes four switches arranged in an H, and the arrangement is common enough that it comes as one chip.

Three ideas cover it:

1. **Voltage sets speed; load sets current.** A spinning motor makes a voltage of its own that limits its current, so a stalled motor draws the most.
2. **An H-bridge reverses the voltage.** Four switches, closed in diagonal pairs, send current through the motor either way, and two other combinations brake it or let it coast.
3. **A driver chip does the switching.** Two logic pins choose forward, reverse, brake or coast, and PWM on one of them sets the speed.

## Idea One: Voltage Sets Speed; Load Sets Current

A brushed DC motor is a coil on a shaft between permanent magnets. Current through the coil makes it a magnet, as [Magnetism and Electromagnetism](/electronics/magnetism/) describes, and it turns to line up with the field. Just before it gets there, the **commutator**, a split ring on the shaft that the stationary **brushes** press against, reverses the current through the coil, so the coil keeps being pushed round ([Wikipedia, Brushed DC electric motor](https://en.wikipedia.org/wiki/Brushed_DC_electric_motor)). Reverse the supply's polarity and the motor turns the other way.

What surprises people is how the current behaves. A spinning coil in a magnetic field is also a generator, so the motor produces a voltage of its own that opposes the supply: the **back-EMF** (back electromotive force). Wikipedia notes that this is why a running motor doesn't seem to have the low resistance of the wire in its winding. The faster it spins, the bigger the back-EMF, and the less current flows. Wikipedia sums up the two relationships: speed is proportional to the voltage across the coil after its resistance, and torque is proportional to the current.

So a motor with nothing to turn spins fast and draws little. Loading it slows it, which shrinks the back-EMF and lets more current through, which makes more torque. And a motor held still, **stalled**, has no back-EMF at all: only its winding's resistance limits the current, and [Ohm's law](/electronics/ohms_law/) gives the result. Take a small 6 V motor that stalls at 800 mA: its winding is about 6 ÷ 0.8 = 7.5 Ω, and 800 mA is forty times the 20 mA an Arduino pin is rated for, and it's the number a driver has to survive whenever the motor starts or jams.

## Idea Two: An H-Bridge Reverses the Voltage

With one switch, current can only flow through the motor one way. An **H-bridge** puts the motor across the middle of four switches, two on each side, between the supply and ground; Wikipedia notes the name comes from the shape of the schematic, with the motor as the crossbar.

<figure>
  <img src="/images/electronics/dc_motors/hbridge.svg" alt="Four H-bridges, each with a motor across the middle of four switches, S1 and S2 on the left from the supply down to 0 volts, S3 and S4 on the right. Forward: S1 and S4 closed, current flows left to right through the motor. Reverse: S3 and S2 closed, current flows the other way. Brake: S2 and S4 closed, joining the motor's terminals. Shoot-through: S1 and S2 closed together, shorting the supply through the left side." width="900" loading="lazy">
  <figcaption>Two diagonal pairs for the two directions. Never both switches on one side.</figcaption>
</figure>

Closing one diagonal pair, S1 and S4, puts the supply across the motor one way. The other pair, S3 and S2, reverses it. Two more combinations stop the motor, differently:

- **Brake** — both bottom switches closed, connecting the motor's terminals together. Wikipedia describes the result as a sudden stop: the spinning motor's own back-EMF drives current through that short, and the current opposes the motion.
- **Coast** — all four open. The motor is effectively disconnected, and it runs down by friction.

One combination must never happen. Closing both switches on the same side, S1 and S2, connects the supply straight to ground through them: a short circuit called **shoot-through**. A driver chip is built so its inputs can't ask for it: the DRV8833's table below has no such combination.

## Idea Three: A Driver Chip Does the Switching

Building an H-bridge from four MOSFETs works, but a driver chip packs the bridge, the logic that prevents shoot-through, and protection into one part. The Pololu carrier for Texas Instruments' DRV8833 is a typical small one: two H-bridges, so two motors, from a 2.7 to 10.8 V motor supply, about 1.2 A per motor continuously and 2 A peak, with inputs that accept 3 V or 5 V logic.

Each motor has two input pins, and TI's datasheet gives what each combination does:

| AIN1 | AIN2 | The motor |
|---|---|---|
| 0 | 0 | Coast (outputs off) |
| 0 | 1 | Reverse |
| 1 | 0 | Forward |
| 1 | 1 | Brake |

### Speed With PWM

Speed comes from switching one of those inputs with PWM. The datasheet lists two ways for each direction, and they differ in what happens between pulses:

<figure>
  <img src="/images/electronics/dc_motors/decay.svg" alt="Two timelines of PWM speed control on a DRV8833 at 60 percent duty. With AIN1 pulsed and AIN2 low, each cycle alternates forward drive with coasting, called fast decay. With AIN1 high and AIN2 pulsed, each cycle alternates forward drive with braking, called slow decay." width="900" loading="lazy">
  <figcaption>The datasheet's names, fast and slow decay, describe how quickly the motor's current dies away in the gaps.</figcaption>
</figure>

- **PWM on AIN1, AIN2 low:** forward, then coast, every cycle. TI calls it fast decay.
- **AIN1 high, PWM on AIN2:** forward, then brake. TI calls it slow decay. Here the PWM pin is high for the braking part, so a higher `analogWrite()` value means a *slower* motor.

The first is the simpler one to start with, since the number you write is the share of time driven. This sketch ramps a motor up forward, then up in reverse:

```cpp title="Forward and reverse with a DRV8833"
const int ain1 = 9;    // (1)
const int ain2 = 10;

void drive(int speed) {          // (2)
  if (speed >= 0) {
    analogWrite(ain1, speed);
    digitalWrite(ain2, LOW);
  } else {
    digitalWrite(ain1, LOW);
    analogWrite(ain2, -speed);
  }
}

void setup() {
  pinMode(ain1, OUTPUT);
  pinMode(ain2, OUTPUT);
}

void loop() {
  for (int s = 0; s <= 255; s += 5) { drive(s); delay(20); }
  digitalWrite(ain1, HIGH);      // (3)
  digitalWrite(ain2, HIGH);
  delay(500);
  for (int s = 0; s >= -255; s -= 5) { drive(s); delay(20); }
  drive(0);                      // (4)
  delay(1000);
}
```

1. Both pins need PWM, so both are on the Uno's PWM pins. They're 9 and 10, which the Servo library takes over, so a sketch with a servo needs different pins for the motor.
2. Positive speeds pulse AIN1 with AIN2 low, negative speeds the reverse: the datasheet's fast-decay rows.
3. Both inputs high is the datasheet's brake: the motor stops sharply before reversing.
4. `drive(0)` writes 0 to AIN1 with AIN2 low, both inputs low: coast.

### Current, Heat and Supply

The ratings are generous on paper and tight in practice. Pololu notes that the datasheet recommends at most 1.5 A per channel continuously, but that the chip "will overheat at lower currents" without cooling: in its tests at room temperature, 1.5 A per channel lasted about a minute before the chip's thermal protection cut in. Choose a motor whose running current sits well below 1.2 A, and remember that its stall current is what flows each time it starts.

The motor supply also matters. Pololu notes that running the board from less than 5 V slightly reduces the current it can deliver. The motor's own supply goes to the driver's VIN; the Arduino supplies only the logic signals, with its ground connected to the driver's.

## Where You Might Have Seen This

Brushed DC motors are in most battery-powered things that spin: toy cars, cordless screwdrivers, a car's power windows and windshield wipers. Anything that runs both ways from one motor, like a power window going up and down, reverses the voltage across it, which is the H-bridge's job.

## Safety: Stall Current and Spinning Parts

A stalled motor draws its maximum current continuously, and both the motor and the driver heat up fast. If a motor jams, cut its power. Size wires and the supply for the stall current, not the running current. Keep fingers and loose clothing away from anything a motor turns: a small motor through a gearbox can have far more torque than its size suggests.

## Practice

Four questions on motors, bridges and drivers.

::::question[1. Stall Current]{collapsed}
A 12 V motor's winding measures 4 Ω. What current does it draw when stalled?

:::tip[Solution]{collapsed}
With no back-EMF, only the winding limits it: 12 V ÷ 4 Ω = **3 A**. That's beyond a DRV8833's 2 A peak, so this motor needs a bigger driver.
:::
::::

::::question[2. Which Switches?]{collapsed}
In the H-bridge figure, S1 and S4 drive the motor forward. Which pair reverses it, and which pair must never close together?

:::tip[Solution]{collapsed}
**S3 and S2** reverse it. **S1 with S2**, or **S3 with S4**, would short the supply to ground through one side: shoot-through.
:::
::::

::::question[3. A Slower Motor From a Bigger Number]{collapsed}
A sketch holds AIN1 high and writes `analogWrite(ain2, 200)`. Why does the motor run slower than with `analogWrite(ain2, 50)`?

:::tip[Solution]{collapsed}
This is the datasheet's slow-decay mode: with AIN1 high, the motor is driven forward while AIN2 is **low** and brakes while it's high. A value of 200 keeps AIN2 high about 78% of the time, so the motor is driven only about 22% of each cycle.
:::
::::

::::question[4. A Heavier Load]{collapsed}
A motor drives a small winch. Given a heavier weight to lift, it slows down. Does its current go up or down?

:::tip[Solution]{collapsed}
**Up.** Slower means less back-EMF, so more current flows, which is what makes the extra torque. Current follows the load: the more torque the motor has to make, the more it draws, up to the stall current.
:::
::::

## Quick Recap

:::recap
- **Brushed DC motor**
  A coil between magnets, kept turning by the commutator. Reverse the voltage, reverse the motor.
- **Back-EMF**
  The spinning motor's own voltage, opposing the supply. Speed follows voltage; torque follows current.
- **Stall**
  No back-EMF, so current = supply ÷ winding resistance: the most it ever draws.
- **H-bridge**
  Four switches. Diagonal pairs for forward and reverse; bottom pair to brake; all open to coast. Never both on one side: shoot-through.
- **DRV8833**
  Two bridges, 2.7–10.8 V, about 1.2 A continuous per motor. 1/0 forward, 0/1 reverse, 1/1 brake, 0/0 coast.
- **PWM speed**
  PWM on one input with the other low: drive and coast. Other input high: drive and brake, with the duty inverted.
:::

::flashcards

## What's Next

A DC motor runs until it's told to stop, and nothing in it knows how far it has turned. **[Stepper Motors](/electronics/stepper_motors/)** move a fixed angle per pulse instead, which is how a machine positions an axis without measuring it.

## Further Reading

**Reference**

- [Texas Instruments: DRV8833 datasheet](https://www.ti.com/lit/ds/symlink/drv8833.pdf) — the H-bridge logic table and the two PWM modes
- [Pololu: DRV8833 Dual Motor Driver Carrier](https://www.pololu.com/product/2130) — voltage and current ratings, pins, and what the chip delivers before it overheats
- [Wikipedia: H-bridge](https://en.wikipedia.org/wiki/H-bridge) — the four switches, braking, coasting and shoot-through
- [Wikipedia: Brushed DC electric motor](https://en.wikipedia.org/wiki/Brushed_DC_electric_motor) — the commutator, back-EMF, and speed and torque

**Related Articles**

- [PWM and Servos](/electronics/pwm_and_servos/) — `analogWrite()` and duty cycle
- [Transistors](/electronics/transistors/) — one switch for one direction, and why it must be fully on or off
- [Magnetism and Electromagnetism](/electronics/magnetism/) — the force that turns the coil
