---
title: "PWM and Servos: Fast Switching for Brightness, Speed and Position"
source: src/content/electronics/pwm_and_servos.md
---

Flux and Filament. Electronics, Motion. Article one: P W M and Servos. Fast Switching for Brightness, Speed and Position.

[pause 1]

An Arduino Uno has no way to put out two and a half volts. Each digital pin is either at zero volts, or at five. Yet an analog write of a hundred and twenty-eight, on pin nine, dims an L E D to about half brightness, and the same call on a fan's transistor slows the fan. Neither the L E D nor the fan ever sees two and a half volts. They see five volts, switched on and off four hundred and ninety times a second, and respond to the average.

That trick is pulse-width modulation, or P W M, and hobby servos use a version of it to set a position instead of a level. Three ideas cover both.

First, switching fast gives an average. The share of each cycle a pin spends on, its duty cycle, sets the average voltage.

Second, a transistor lets P W M run bigger loads. The pin switches the transistor, and the transistor switches the motor.

And third, a servo reads the pulse's width. Its position is set by how long each pulse lasts, not by the duty cycle.

## Idea one: switching fast gives an average.

A pin that's on half the time and off half the time delivers, on average, half its voltage. That's the whole principle; the rest is how fast, and how Arduino sets the share.

A definition. The duty cycle is the fraction of each cycle a P W M signal spends on. A pin at five volts, with a twenty-five percent duty cycle, averages a quarter of five volts: one point two five volts.

Analog write sets it. The value runs from zero, always off, to two hundred and fifty-five, always on, so a hundred and twenty-eight is about fifty percent. Arduino's reference gives the frequency: on an Uno, pins three, nine, ten, and eleven switch at four hundred and ninety hertz, and pins five and six at nine hundred and eighty. At four hundred and ninety hertz, one cycle takes about two point oh four milliseconds.

An analog write of sixty-four keeps the pin at five volts for a quarter of each period, averaging one point two five volts. A hundred and twenty-eight, half the period, averages two and a half. A hundred and ninety-one, three quarters, averages three point seven five. Same frequency, same five volts. Only the on-time changes, and with it, the average.

Arduino's reference adds three details worth knowing.

Only some pins can do it. On the Uno, it's the six pins marked with a tilde: three, five, six, nine, ten, and eleven.

It has nothing to do with the analog pins. Analog write is a digital pin switching fast. Analog read, and the pins eh zero to eh five, are a different thing entirely.

And pins five and six run a little high. They share a timer with millis and delay, so their duty cycles come out higher than asked, most noticeably at low values. A value of zero may not turn the output fully off.

## Fading an L E D.

An L E D driven this way is switching on and off four hundred and ninety times a second, too fast to see as flicker, so it looks dimmer. The article's sketch reads a potentiometer on eh zero, and sets an L E D on pin nine to match. Pin nine is one of the Uno's P W M pins, and the L E D is wired with its resistor, exactly as in Blink an L E D. Analog write doesn't need pin mode first, so setup is empty. In loop, the sketch reads the potentiometer, a number from zero to one thousand and twenty-three, divides it by four, to map it onto zero to two hundred and fifty-five, and writes that to the L E D.

## Idea two: a transistor lets P W M run bigger loads.

The pin itself can only supply about twenty milliamps: enough for an L E D, and nowhere near enough for a motor. Transistors already solved that. The pin drives a MOSFET's gate, and the MOSFET switches the fan's current from its own twelve volt supply.

P W M works through that switch unchanged. Analog write on the gate pin turns the MOSFET fully on and fully off four hundred and ninety times a second, so the fan gets its full twelve volts for a share of each cycle, and runs slower the smaller that share is. The transistor stays where it must, fully on or fully off, which keeps it cool. The difference is how often it switches: the flyback diode across the fan now catches the coil's voltage spike four hundred and ninety times a second, instead of once.

## Idea three: a servo reads the pulse's width.

A hobby servo looks like it should be driven the same way, and it isn't. A servo is a small motor, a train of reduction gears, and a potentiometer on the output shaft that measures where the shaft is. Its electronics compare that position with the one commanded, and drive the motor until they match.

The command is a pulse, repeated about every twenty milliseconds. Its width sets the position. Around one and a half milliseconds is the neutral middle, and the Arduino Servo library's documentation gives one thousand microseconds as fully counterclockwise, and two thousand as fully clockwise, on a standard servo. The duty cycle doesn't matter: most servos go to the same place for a one and a half millisecond pulse every six milliseconds as for one every twenty-five. The gaps between pulses can vary; the width of each pulse is the command.

That's why analog write can't drive a servo. Its whole cycle is two point oh four milliseconds, so it can't produce a one and a half millisecond pulse with an eighteen millisecond gap. The Servo library generates the right signal, on any pin.

The article's sketch makes a servo follow a potentiometer. It includes the Servo library and creates a servo called arm. In setup, it attaches the servo to pin nine. On most boards, using the library disables analog write on pins nine and ten, whether or not a servo is on them. In loop, it reads the potentiometer, uses the map function to rescale the zero to one thousand and twenty-three reading to an angle from zero to a hundred and eighty, writes that angle to the servo, and waits fifteen milliseconds. By default, the library turns zero degrees into a five hundred and forty-four microsecond pulse, and a hundred and eighty degrees into two thousand four hundred. A write microseconds function sets the width directly, when a servo needs its own limits.

## Powering a servo.

A servo has three wires: power, usually red; ground, black or brown; and signal, yellow, orange, or white. For one small servo, power can come from the Arduino's five volt pin. The Servo library's documentation warns that servos draw considerable power, so more than one or two need their own supply, with its ground connected to the Arduino's ground, so the signal has a common reference.

## Where you might have seen this.

P W M is behind most "smooth" control in electronics. A computer fan that slows down when the case is cool, and an L E D desk lamp with a dimmer, both switch fast, and vary the share of time on. Servos are the moving parts of radio-controlled models: the steering on an R C car, and the control surfaces on an R C plane.

## Safety: motors need their own power.

A motor or servo drawing its current through the Arduino's five volt pin can pull that supply down and reset the board, or overload the U S B port feeding it. Power motors from their own supply, through a transistor, or a servo's power wire, and connect the grounds. Never drive a motor directly from a pin: the twenty milliamp rating is for L E Ds and logic inputs.

## Practice.

Four questions on duty cycle and pulse width. Try each one before the answer.

Question one. An analog write of fifty-one, on pin ten of a five volt Uno. What is the duty cycle, and the average voltage?

[pause 5]

Fifty-one over two hundred and fifty-five is twenty percent, and twenty percent of five volts is one volt, on average. The pin itself is still only ever at zero or five volts.

Question two. How long is one P W M cycle on an Uno's pin five?

[pause 4]

Pin five runs at nine hundred and eighty hertz, so one cycle is about one point oh two milliseconds: half the two point oh four of the four hundred and ninety hertz pins.

Question three. Someone connects a servo's signal wire to pin nine, and calls analog write with a value of nineteen, reasoning that nineteen two hundred and fifty-fifths of twenty milliseconds is about one and a half milliseconds. Why doesn't the servo centre?

[pause 5]

The cycle isn't twenty milliseconds. Analog write on pin nine runs at four hundred and ninety hertz, a two point oh four millisecond cycle, so nineteen two hundred and fifty-fifths of it is a pulse of about zero point one five milliseconds, repeated every two point oh four. A servo reads pulse width, and zero point one five milliseconds isn't a valid command. The Servo library generates proper one to two millisecond pulses.

Question four. A project has three servos, all wired to the Arduino's five volt pin, and the board resets whenever they all move at once. What's wrong, and what's the fix?

[pause 4]

The servos are drawing more current than the five volt pin can supply, pulling the voltage down until the board resets. Power them from a separate supply, and connect that supply's ground to the Arduino's ground.

## Quick recap.

P W M: a pin switched fast between zero and five volts. The duty cycle sets the average.

Analog write: zero to two hundred and fifty-five, for zero to a hundred percent. On an Uno, pins three, five, six, nine, ten, and eleven; four hundred and ninety hertz, or nine eighty on pins five and six. No pin mode needed.

Bigger loads: P W M a MOSFET's gate. The transistor switches the motor's own supply, fully on or off, with a flyback diode across the coil.

A servo is a motor, gears, and a potentiometer on the shaft. Its position is set by a pulse's width, about one to two milliseconds, sent about every twenty.

The Servo library: attach, write an angle, or write microseconds. It disables analog write on pins nine and ten on most boards.

And power. More than one or two servos need their own supply, with the grounds connected.

[pause 1]

A transistor can set a motor's speed, but not its direction. Next comes DC Motors and H-Bridges, which adds the four-switch circuit that reverses a motor, brakes it, and lets P W M set its speed either way.

That's the end of P W M and Servos.
