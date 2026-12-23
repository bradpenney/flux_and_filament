---
date: "2026-12-23 11:30"
title: "PWM and Servos: Fast Switching for Brightness, Speed and Position"
description: "How analogWrite() dims an LED by switching a pin 490 times a second, how the same trick sets a fan's speed, and why a servo reads pulse width instead."
heading: "PWM and Servos"
level: Beginner
section: electronics
deck:
  file: /downloads/electronics/pwm_and_servos.apkg
  cards: 12
  blurb: "Duty cycle and analogWrite(), dimming an LED, a fan's speed through a transistor, and why a servo reads pulse width."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *Electronics*, in *Motion*, beside the cards from any other article you've added."
---

:::about
The first article in **Motion**. It follows [Building a Threshold Ladder](/electronics/threshold_output/) and assumes [Digital Pins](/electronics/digital_io/) (a pin is HIGH or LOW, and is rated for about 20 mA), [Reading an Analog Sensor](/electronics/analog_input/) (`analogRead()`), and for driving a fan, [Transistors](/electronics/transistors/#switching-bigger-loads-with-a-mosfet).
:::

An Arduino Uno has no way to put out 2.5 volts. Each digital pin is either at 0 V or at 5 V, as [Digital Pins](/electronics/digital_io/) showed. Yet `analogWrite(9, 128)` dims an LED to about half brightness, and the same call on a fan's transistor slows the fan. Neither the LED nor the fan ever sees 2.5 V. They see 5 V switched on and off 490 times a second, and respond to the average.

That trick is **pulse-width modulation (PWM)**, and hobby servos use a version of it to set a position instead of a level. Three ideas cover both:

1. **Switching fast gives an average.** The share of each cycle a pin spends on, its duty cycle, sets the average voltage.
2. **A transistor lets PWM run bigger loads.** The pin switches the transistor, and the transistor switches the motor.
3. **A servo reads the pulse's width.** Its position is set by how long each pulse lasts, not by the duty cycle.

## Idea One: Switching Fast Gives an Average

A pin that's on half the time and off half the time delivers, on average, half its voltage. That's the whole principle; the rest is how fast, and how Arduino sets the share.

:::info[Definition: Duty Cycle]{open}
The **duty cycle** is the fraction of each cycle a PWM signal spends on. A pin at 5 V with a 25% duty cycle averages 0.25 × 5 V = 1.25 V.
:::

`analogWrite(pin, value)` sets it. The value runs from 0 (always off) to 255 (always on), so 128 is about 50%. Arduino's reference gives the frequency: on an Uno, pins 3, 9, 10 and 11 switch at 490 Hz, and pins 5 and 6 at 980 Hz. At 490 Hz one cycle takes 1 ÷ 490 = 2.04 ms.

<figure>
  <img src="/images/electronics/pwm_and_servos/duty.svg" alt="Three PWM waves from analogWrite on an Uno pin at 490 hertz, each period 2.04 milliseconds. analogWrite 64 keeps the pin at 5 volts for 25 percent of each period, averaging 1.25 volts; 128 for 50 percent, averaging 2.5 volts; 191 for 75 percent, averaging 3.75 volts. The pin is only ever at 0 or 5 volts; what changes is how long it stays on." width="900" loading="lazy">
  <figcaption>Same frequency, same 5 V. Only the on-time changes, and with it the average.</figcaption>
</figure>

Arduino's reference adds three details worth knowing:

- **Only some pins can do it.** On the Uno, the six pins marked with a `~`: 3, 5, 6, 9, 10 and 11.
- **It has nothing to do with the analog pins.** `analogWrite()` is a digital pin switching fast; `analogRead()` and the A0 to A5 pins are a different thing entirely.
- **Pins 5 and 6 run a little high.** They share a timer with `millis()` and `delay()`, so their duty cycles come out higher than asked, most noticeably at low values; a value of 0 may not turn the output fully off.

### Fading an LED

An LED driven this way is switching on and off 490 times a second, too fast to see as flicker, so it looks dimmer. This sketch reads a potentiometer on A0, as in [the voltage divider's hands-on](/electronics/voltage_divider/#hands-on-a-potentiometer-on-a0), and sets an LED on pin 9 to match:

```cpp title="Brightness from a potentiometer"
const int ledPin = 9;    // (1)
const int potPin = A0;

void setup() {
}                        // (2)

void loop() {
  int reading = analogRead(potPin);   // 0 to 1023
  analogWrite(ledPin, reading / 4);   // (3)
}
```

1. Pin 9 is one of the Uno's PWM pins. Wire the LED with its resistor exactly as in [Blink an LED](/electronics/blink_an_led/).
2. Arduino's reference says `analogWrite()` doesn't need `pinMode()` first, so `setup()` is empty.
3. `analogRead()` returns 0 to 1023 and `analogWrite()` takes 0 to 255, so dividing by 4 maps one range onto the other.

## Idea Two: A Transistor Lets PWM Run Bigger Loads

The pin itself can only supply about 20 mA, enough for an LED and nowhere near enough for a motor. [Transistors](/electronics/transistors/#switching-bigger-loads-with-a-mosfet) already solves that: the pin drives a MOSFET's gate, and the MOSFET switches the fan's current from its own 12 V supply.

PWM works through that switch unchanged. `analogWrite()` on the gate pin turns the MOSFET fully on and fully off 490 times a second, so the fan gets its full 12 V for a share of each cycle, and runs slower the smaller that share is. The transistor stays where [Transistors](/electronics/transistors/#why-a-switch-must-be-fully-on-or-fully-off) says it must, fully on or fully off, which keeps it cool. The difference is how often it switches: the flyback diode across the fan, from [Diodes and LEDs](/electronics/diodes_and_leds/#taming-a-coil-the-flyback-diode), now catches the coil's voltage spike 490 times a second instead of once.

## Idea Three: A Servo Reads the Pulse's Width

A hobby servo looks like it should be driven the same way, and it isn't. A servo is a small motor, a train of reduction gears, and a potentiometer on the output shaft that measures where the shaft is; its electronics compare that position with the one commanded and drive the motor until they match ([Wikipedia, Servo (radio control)](https://en.wikipedia.org/wiki/Servo_(radio_control))).

The command is a pulse, repeated about every 20 ms. Its **width** sets the position: around 1.5 ms is the neutral middle, and the Arduino Servo library's documentation gives 1,000 microseconds as fully counterclockwise and 2,000 as fully clockwise on a standard servo. Wikipedia's servo control article is specific that the duty cycle doesn't matter: most servos go to the same place for a 1.5 ms pulse every 6 ms as for one every 25 ms.

<figure>
  <img src="/images/electronics/pwm_and_servos/servo.svg" alt="Three servo signals, each a pulse repeated about every 20 milliseconds. A 1.0 millisecond pulse turns the servo's horn to one end, 1.5 milliseconds to the neutral middle, and 2.0 milliseconds to the other end. Only the pulse's width matters, not how much of the time the signal is on." width="900" loading="lazy">
  <figcaption>The gaps between pulses can vary; the width of each pulse is the command.</figcaption>
</figure>

That's why `analogWrite()` can't drive a servo: its whole cycle is 2.04 ms, so it can't produce a 1.5 ms pulse with an 18 ms gap. The **Servo library** generates the right signal on any pin:

```cpp title="A servo that follows a potentiometer"
#include <Servo.h>

Servo arm;
const int potPin = A0;

void setup() {
  arm.attach(9);                          // (1)
}

void loop() {
  int reading = analogRead(potPin);
  int angle = map(reading, 0, 1023, 0, 180);   // (2)
  arm.write(angle);                       // (3)
  delay(15);
}
```

1. `attach()` ties the servo to pin 9. On boards other than the Mega, the library documentation notes that using it disables `analogWrite()` on pins 9 and 10, whether or not a servo is on them.
2. `map()` rescales the 0 to 1023 reading to an angle from 0 to 180.
3. `write()` takes an angle. By default the library turns 0° into a 544 µs pulse and 180° into 2,400 µs; `writeMicroseconds()` sets the width directly when a servo needs its own limits.

### Powering a Servo

A servo has three wires: power (usually red), ground (black or brown) and signal (yellow, orange or white). For one small servo, power can come from the Arduino's 5 V pin. The Servo library's documentation warns that servos draw considerable power, so more than one or two need their own supply, with its ground connected to the Arduino's ground so the signal has a common reference.

## Where You Might Have Seen This

PWM is behind most "smooth" control in electronics. A computer fan that slows down when the case is cool and an LED desk lamp with a dimmer both switch fast and vary the share of time on. Servos are the moving parts of radio-controlled models: the steering on an RC car and the control surfaces on an RC plane.

## Safety: Motors Need Their Own Power

A motor or servo drawing its current through the Arduino's 5 V pin can pull that supply down and reset the board, or overload the USB port feeding it. Power motors from their own supply, through a transistor or a servo's power wire, and connect the grounds. Never drive a motor directly from a pin: the 20 mA rating is for LEDs and logic inputs.

## Practice

Four questions on duty cycle and pulse width.

::::question[1. An Average]{collapsed}
`analogWrite(10, 51)` on a 5 V Uno. What is the duty cycle, and the average voltage?

:::tip[Solution]{collapsed}
51 ÷ 255 = **20%**, and 0.20 × 5 V = **1.0 V** average. The pin itself is still only ever at 0 V or 5 V.
:::
::::

::::question[2. One Cycle on Pin 5]{collapsed}
How long is one PWM cycle on an Uno's pin 5?

:::tip[Solution]{collapsed}
Pin 5 runs at 980 Hz, so one cycle is 1 ÷ 980 ≈ **1.02 ms**, half the 2.04 ms of the 490 Hz pins.
:::
::::

::::question[3. A Servo on analogWrite()]{collapsed}
Someone connects a servo's signal wire to pin 9 and calls `analogWrite(9, 19)`, reasoning that 19 ÷ 255 of 20 ms is about 1.5 ms. Why doesn't the servo centre?

:::tip[Solution]{collapsed}
**The cycle isn't 20 ms.** `analogWrite()` on pin 9 runs at 490 Hz, a 2.04 ms cycle, so 19 ÷ 255 of it is a pulse of about 0.15 ms, repeated every 2.04 ms. A servo reads pulse width, and 0.15 ms isn't a valid command. The Servo library generates proper 1 to 2 ms pulses.
:::
::::

::::question[4. Three Servos]{collapsed}
A project has three servos, all wired to the Arduino's 5 V pin, and the board resets whenever they all move at once. What's wrong, and what's the fix?

:::tip[Solution]{collapsed}
**The servos are drawing more current than the 5 V pin can supply**, pulling the voltage down until the board resets. Power them from a separate supply, and connect that supply's ground to the Arduino's ground.
:::
::::

## Quick Recap

:::recap
- **PWM**
  A pin switched fast between 0 V and 5 V; the duty cycle sets the average.
- **analogWrite()**
  0 to 255 for 0% to 100%. On an Uno, pins 3, 5, 6, 9, 10 and 11; 490 Hz, or 980 Hz on pins 5 and 6. No `pinMode()` needed.
- **Bigger loads**
  PWM a MOSFET's gate; the transistor switches the motor's own supply, fully on or off, with a flyback diode across the coil.
- **Servo**
  Motor, gears and a potentiometer on the shaft. Position is set by a pulse's width, about 1 to 2 ms, sent about every 20 ms.
- **Servo library**
  `attach()`, `write(angle)`, `writeMicroseconds()`. It disables `analogWrite()` on pins 9 and 10 on most boards.
- **Power**
  More than one or two servos need their own supply, with grounds connected.
:::

::flashcards

## What's Next

A servo knows where its shaft is because it measures it. A stepper motor doesn't: it moves by counting steps, which is how a CNC router and a 3D printer work. **[Stepper Motors](/electronics/stepper_motors/)** covers the coils, the driver, and why a machine can lose its place.

## Further Reading

**Reference**

- [Arduino: analogWrite()](https://docs.arduino.cc/language-reference/en/functions/analog-io/analogWrite/) — PWM pins and frequencies for every board, and the pins 5 and 6 caveat
- [Arduino: Servo library](https://docs.arduino.cc/libraries/servo/) — `attach()`, `write()`, `writeMicroseconds()`, wiring and power
- [Wikipedia: Servo control](https://en.wikipedia.org/wiki/Servo_control) — pulse width, the 20 ms frame, and why duty cycle doesn't matter

**Related Articles**

- [Transistors](/electronics/transistors/) — switching a fan or motor from a pin
- [Diodes and LEDs](/electronics/diodes_and_leds/) — the flyback diode across a motor
- [Reading an Analog Sensor](/electronics/analog_input/) — `analogRead()`, the other half of the sketches here
