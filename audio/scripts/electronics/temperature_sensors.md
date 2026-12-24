---
title: "Temperature Sensors: How Heat Becomes Voltage"
source: src/content/electronics/temperature_sensors.md
---

Flux and Filament. Electronics, Components. Article seven: Temperature Sensors. How Heat Becomes Voltage.

[pause 1]

A microcontroller's analog pin measures exactly one thing: voltage. Not heat, not light, not pressure. So how does a two dollar sensor tell a circuit that a room has got warmer?

It never measures heat directly. It relies on a material property that changes predictably as it warms, and its whole job is turning that change into something a circuit can read. This article covers the three common ways that's done, and exactly how one of them, the sensor wired up in Reading an Analog Sensor, turns temperature into a voltage on a single pin.

That sensor is the M C P ninety-seven hundred eh: a small black package the same shape as a common transistor, with three legs doing three separate jobs. Power in, ground, and one pin that reports a voltage proportional to temperature.

## Three ways to sense heat.

Every temperature sensor here is built around a material property that shifts predictably with heat. Industrial thermocouples, and resistance temperature detectors, apply the same idea with other materials; this article sticks to the three common hobby types. Which property, and how much translation work the sensor does for you, is what separates them. Same job, three outputs: a resistance, a voltage, or a finished number.

The thermistor. What changes is its resistance, sharply and nonlinearly, meaning not by the same amount for every degree, as temperature rises. Every material's resistance moves with temperature; a thermistor is made to move a lot. What you get is nothing directly readable. You pair it with a known resistor as a voltage divider, measure the divider's output voltage, convert that back to a resistance, and finally to a temperature, with a formula specific to that thermistor. It's cheap and physically tiny, but all the conversion math is on you, and the relationship isn't a straight line.

The analog I C. What changes is the voltage across transistor junctions inside the chip, the boundaries between P and N-type silicon, which shifts steadily with temperature. The chip's own circuitry turns that into a clean, linear output voltage. What you get is a voltage that rises by a fixed, predictable amount per degree. One analog read, the Arduino function that measures a pin's voltage, one small formula, done. It's less flexible than a bare thermistor, but far less math, and it's the part this article, and the next one, focuses on.

The digital I C. Internally, much the same as the analog I C, but the chip also does the voltage-to-temperature conversion itself, and reports a ready-made number over a digital protocol. Often that's One-Wire, a bus that needs only one data wire, used by the D S eighteen B twenty; or I squared C, used by the M C P ninety-eight oh eight, which the I squared C article reads step by step. It's the most convenient, and often the most accurate: the D S eighteen B twenty is rated to within half a degree. The cost is a slightly more involved wiring and code setup than a single analog pin.

The difference between them is where the conversion work happens: inside the sensor, or inside your code. This site starts with the analog I C, because it's the shortest path from a physical sensor to a number you understand, with the least new machinery to learn at once.

## Inside an analog temperature I C.

The M C P ninety-seven hundred eh is an analog I C. Physically, it's a small black T O ninety-two package, the same shape as a common transistor, with three legs: power, ground, and one output. Inside, the voltage across its transistors' junctions changes in a very predictable, nearly linear way with the chip's own temperature. The manufacturer has done the hard part, designing and trimming the circuit so every unit follows the same line.

What you get on the output pin is a straight line. The voltage rises by a fixed ten millivolts for every degree Celsius, with a five hundred millivolt offset built in at zero degrees. The offset is deliberate. The sensor runs on a single positive supply, and can't output a negative voltage, but temperatures often are negative. Shifting the whole scale up by five hundred millivolts lets it represent temperatures down to minus forty degrees, at zero point one volts, without needing a voltage the circuit can't produce.

As a formula: the output voltage, in volts, is zero point five, plus zero point oh one times the temperature in Celsius.

Rearranged the other way round, with the voltage measured and the temperature wanted, which is what the code in the next article does: the temperature is the output voltage minus zero point five, divided by zero point oh one.

Try it. Room temperature, twenty-two degrees, gives zero point five plus zero point two two: zero point seven two volts. An M C P ninety-seven hundred eh sitting on a desk outputs something very close to that.

Accuracy has a limit. The datasheet rates this sensor at plus or minus two degrees, maximum, from zero to seventy degrees, and typically closer to one. Good enough to answer "is it getting warmer in here?", or "did that closet just spike ten degrees?", but not for lab or medical use.

## Wiring it is just three pins.

A resistor doesn't care which way round it goes, and an L E D asks you to check one thing: which leg is which. This sensor asks more: three pins, with three jobs, power, ground, and signal, none of them interchangeable.

The power pin is labelled V D D on the M C P ninety-seven hundred eh's datasheet. Other datasheets call the same pin V C C. The name comes from the transistor family the chip is built from, V D D from a MOSFET's drain, V C C from a bipolar transistor's collector, but both mean "connect this to the positive supply." Match whichever label the part in front of you uses.

Reversed power pins can destroy the sensor. Swap V D D and ground on this part, and you can damage it permanently in seconds. Before powering the circuit, double-check the pinout against the datasheet or the packaging, not against memory.

## Practice.

Three quick questions. Try each one before the answer.

Question one. An M C P ninety-seven hundred eh outputs zero point six two volts. What temperature does that represent?

[pause 5]

Zero point six two minus zero point five, divided by zero point oh one: twelve degrees.

Question two. Your freezer sits at minus eighteen degrees. What voltage should the sensor output?

[pause 5]

Zero point five, plus zero point oh one times minus eighteen: zero point three two volts. This is why the five hundred millivolt offset exists. Without it, a negative temperature would need a negative voltage the chip can't produce.

Question three. You need to log a greenhouse's temperature once a minute from across the yard, over a single cheap wire, with a device that does its own math and hands you a clean number. Which of the three sensor types fits best, and why?

[pause 5]

A digital I C sensor. The analog I C would work too, but it needs an analog-capable pin, and you'd write the conversion math yourself. A digital sensor reports an already-converted number over one data line, plus ground, and a number survives a long cable run, where a small analog voltage would pick up noise, and lose a little in the wire.

## Quick recap.

The core problem: a microcontroller pin only measures voltage. Every temperature sensor's job is turning heat into a voltage, or a number, some other way.

Three types, one trade-off. The thermistor is cheap and nonlinear, and you do the math. The analog I C gives a linear voltage, with minimal math. The digital I C does the math itself, and reports a ready-made number.

The M C P ninety-seven hundred eh's formula: ten millivolts per degree, with a five hundred millivolt offset at zero degrees, so negative temperatures don't require a negative voltage.

And three pins, no room for error. Power, ground, and output each have a specific job. Reversing the power pins can destroy the part, so check the pinout before powering it.

[pause 1]

You now know why the sensor's output voltage means what it means. Reading an Analog Sensor wires this exact sensor to an Arduino, and turns that voltage into a live temperature reading. But first, the last article in Components: Package Types.

That's the end of Temperature Sensors.
