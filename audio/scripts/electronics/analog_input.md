---
title: "Reading an Analog Sensor: analogRead() and the ADC"
source: src/content/electronics/analog_input.md
---

Flux and Filament. Electronics, Microcontrollers. Article five: Reading an Analog Sensor. Analog Read and the A D C.

[pause 1]

Things that shouldn't overheat tend to live where nobody looks: a battery charger in a cupboard, electronics in a closet, a pump in a crawlspace. The only way to know it's hot in there is to open the door and check, by which point it may have been cooking for hours. What you want is a sensor in there that reports the temperature, without anyone opening the door.

Every microcontroller project so far in this section has read the world in two states: a button is pressed or it isn't, a pin is high or low. Temperature is a continuous value, and a digital pin can't represent "twenty-two point four degrees". This article wires up the M C P ninety-seven hundred eh from Temperature Sensors, and introduces the tool that reads it: an analog pin.

## From two states to one thousand and twenty-four.

A digital pin knows only high and low. An analog pin measures the voltage in between, and reports it as one of one thousand and twenty-four steps.

A digital read can only ever return two answers. An analog pin, on an Arduino Uno one of the pins labelled eh zero through eh five, measures the actual voltage on the wire, and reports, as a number, where it falls between zero volts and the supply voltage.

The circuit inside the microcontroller that does the measuring is an analog-to-digital converter, or A D C. The Uno's A D C has ten bits of resolution. It divides the zero to five volt range into one thousand and twenty-four steps, of about four point nine millivolts each, and reports which step the voltage falls in: from zero, at zero volts, to one thousand and twenty-three, at the top of the range. That raw number is what analog read returns: a position on the scale, not yet a voltage or a temperature.

Why one thousand and twenty-four, and not a rounder number? It's two to the tenth: every value a ten-bit binary number, ten binary digits, can hold. That's what "ten-bit A D C" means.

## What you'll build.

The circuit is one temperature sensor, wired to one analog pin. The sensor's power pin goes to the five volt rail, its ground pin to ground, and its output pin straight to eh zero. Three wires, no resistor.

Compared with every L E D circuit so far, the current-limiting resistor is missing. Nothing here needs its current limited: the pin is only listening to a voltage the sensor already produces, and draws essentially no current.

## Reading and converting the value.

Two conversions turn the raw A D C number into a temperature: first, A D C steps to voltage; then voltage to temperature, using the formula from Temperature Sensors.

The sketch, described in words. In setup, it opens a serial connection to your computer, at nine thousand six hundred baud, which is what the Serial Monitor listens to. Serial Communication explains what that number means.

In loop, it reads the raw value on eh zero: a whole number from zero to one thousand and twenty-three. It divides that by one thousand and twenty-four, and multiplies by five, to recover the actual voltage. Then it applies the sensor's formula: subtract the half-volt offset, and multiply by a hundred, which is the same as dividing by ten millivolts per degree, since the voltage is in volts. It prints the raw value, the volts, and the degrees Celsius on one line, waits a tenth of a second, and repeats.

So a temperature of twenty-two point four degrees becomes a sensor output of zero point seven two four volts, which analog read reports as step one hundred and forty-eight. The sketch converts that back to zero point seven two three volts, and twenty-two point three degrees. The tenth of a degree lost comes from rounding down to a whole A D C step; each step is about half a degree. Two conversions in the sensor and the A D C, and two in the sketch to undo them.

The raw reading is stored as a whole number, an integer, because analog read always returns one: there's no fractional A D C step. The voltage and temperature are stored as decimal numbers, floats, because once the arithmetic starts, a fraction of a degree is a real answer.

The "times five" assumes the five volt rail is exactly five point oh oh oh volts, because the A D C measures against that rail. A U S B port only promises somewhere between four point seven five and five point two five volts. If the rail actually sits at four point eight volts, the same zero point seven two four volts reads as one fifty-four instead of one forty-eight, and the sketch reports about twenty-five point two degrees, instead of twenty-two point four. Measuring the rail with a multimeter, and putting that number in place of the five, removes most of the error. Switching the A D C to the Uno's internal one point one volt reference removes the dependence on the rail altogether. Electrical noise is a separate problem: it can make the reading hop by a step between loops, and averaging several readings smooths that out.

## Verifying it works.

Upload the sketch, then open the Serial Monitor. You should see a new line roughly every tenth of a second, something close to: raw one forty-eight, volts zero point seven two, Celsius twenty-two point two seven.

Hold the sensor gently between two fingers. Skin is well above room temperature, so the number should climb within a couple of seconds, and drift back down when you let go. That live response is the point: a physical quantity, moving in real time.

Troubleshooting, in four cases.

A raw value stuck at zero: check that the sensor's output really reaches eh zero, and that ground connects to the Arduino's ground, not just to the sensor's own leg.

A raw value stuck at one thousand and twenty-three: usually the power and output pins are swapped. Recheck the pinout before applying power again.

Readings that jump around wildly: a loose breadboard connection is the most common cause. The sensor's body sits proud of the board on three stiff legs, which makes it easy for one leg to seat fully while another barely makes contact. Reseat the sensor, and press each leg down individually.

And a temperature that reads plausible, but off by a degree or two: that's normal. This sensor isn't a precision instrument.

## Practice.

Three quick questions. Try each one before the answer.

Question one. Your Serial Monitor shows a raw value of two hundred and five. What voltage does that correspond to, and what temperature?

[pause 6]

Voltage: two oh five over one thousand and twenty-four, times five, is one point oh oh volts. Temperature: one minus zero point five, times a hundred, is fifty degrees. That's hot enough to double-check, if you weren't expecting it.

Question two. Two consecutive A D C steps are one apart, say one forty-seven and one forty-eight. How many volts, and how many degrees, does that one-step difference represent?

[pause 5]

One step is five over one thousand and twenty-four, about four point nine millivolts. At ten millivolts per degree, that's roughly zero point four nine degrees per A D C step: the finest change this setup can distinguish.

Question three. Why does analog read return a whole number, when the voltage it's measuring is a continuous, fractional quantity?

[pause 4]

The A D C has one thousand and twenty-four discrete steps, and there's no such thing as "step one forty-seven point three". The hardware can't report anything finer than one whole step, so the value it returns is always a whole number.

## Quick recap.

Analog versus digital. A digital pin reports high or low. An analog pin's A D C measures the actual voltage, and reports a position on a one thousand and twenty-four step scale: zero to one thousand and twenty-three on the Uno.

No resistor needed. Analog read only measures voltage, and draws essentially no current, so nothing needs current-limiting the way an L E D does.

Two conversions: the raw A D C value to voltage, by dividing by one thousand and twenty-four and multiplying by five; then voltage to temperature, with the sensor's formula.

And resolution has a floor. One A D C step is about four point nine millivolts, about half a degree on this sensor. Finer changes than that simply aren't visible to this setup.

[pause 1]

You can watch the temperature climb in the Serial Monitor, but that means someone has to be looking at a laptop. Next comes Building a Threshold Ladder, which takes this exact circuit and adds three L E Ds, so the circuit itself shows when the space has got too warm, with no laptop required.

That's the end of Reading an Analog Sensor.
