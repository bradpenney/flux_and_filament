---
title: "Voltage Dividers: Two Resistors, Any Voltage You Need"
source: src/content/electronics/voltage_divider.md
---

Flux and Filament. Electronics, Circuit Foundations. Article twelve: Voltage Dividers. Two Resistors, Any Voltage You Need.

[pause 1]

Connect two ten kilohm resistors in series across a nine volt battery, and the point between them sits at exactly four and a half volts. A multimeter confirms it. Now connect a small one kilohm load to that point, expecting it to get four and a half volts, and the reading drops to zero point seven five. Nothing is broken, and no part has changed value.

Two ideas explain both readings.

First, resistors in series share the supply voltage in proportion to their resistance. The same current flows through both, so the bigger resistor takes the bigger share, and the point between them gives a fixed fraction of the supply. That circuit is a voltage divider.

Second, seen from its output, a divider is a smaller battery with a resistor in series. Anything connected to the output draws current through that hidden resistor, and the voltage sags. A light load barely moves it, and a heavy one drags it down.

The first idea gives the four and a half volts. The second gives the zero point seven five, worked out in the second half.

## Idea one: the same current, shared voltage.

Resistors in series carry the same current, and their voltages add up to the supply. A voltage divider is just that circuit, with a wire taken from the point between the resistors. By convention, the top resistor is called R one, and the bottom one, the one the output is measured across, R two.

Ohm's Law gives the current through both resistors: the input voltage over R one plus R two. The output is that current times R two. Put the two together, and the current cancels out. The output voltage is the input voltage, times R two over R one plus R two.

That's the voltage divider formula. R two over the total is the fraction of the supply that appears at the output. With two ten kilohm resistors, the fraction is ten over twenty, one half, and nine volts times a half is four and a half volts.

## Only the ratio sets the voltage.

The formula has no units in its fraction: it only cares about the ratio. A one kilohm pair, a ten kilohm pair, and a hundred kilohm pair all give four and a half volts from nine. What the values do set is the current, and that current flows all the time, whether or not anything is using the output.

Two one kilohm resistors pass four and a half milliamps, and waste forty point five milliwatts. Two ten kilohm resistors pass zero point four five milliamps, and waste about four milliwatts. And two hundred kilohm resistors pass forty-five microamps, and waste zero point four milliwatts.

Large values waste less, which matters on a battery. Small values hold up better when something is connected to the output, which is the second idea. Choosing a divider is a trade-off between the two.

## Designing one.

Designing a divider is the formula run backwards: choose the ratio from the voltages, then choose the total resistance from how much current you can spare.

Say a nine volt supply needs to become three volts. The output should be a third of the input, so R two must be a third of the total, and R one the other two-thirds: R one is twice R two. A total of about thirty kilohms draws zero point three milliamps, so R one is twenty kilohms, and R two is ten kilohms, both standard values. Nine volts, times ten over thirty, is three volts.

When the exact ratio doesn't land on standard values, pick the nearest pair, and check the result with the formula. Resistor tolerance moves the output too. Two five percent resistors can each be off in opposite directions, so precise dividers use one percent metal-film parts.

## Idea two: what the output sees.

Here's the puzzle. A one kilohm load connected to the output sits in parallel with R two: current that reached the junction now has two paths to the bottom rail. Two resistors in parallel give less resistance than either one, so the bottom half of the divider shrinks. Ten kilohms in parallel with one kilohm is about nine hundred and nine ohms.

The divider is now ten kilohms over nine hundred and nine ohms, and the formula gives the new output: nine volts, times nine oh nine over ten thousand nine hundred and nine. About zero point seven five volts.

## A smaller battery behind a resistor.

Redoing the parallel arithmetic for every load gets tedious, and there's a shortcut that also explains why the output sags. From the output's point of view, any divider behaves exactly like a smaller battery, with a single resistor in series.

The battery's voltage is the divider's unloaded output: four and a half volts here.

And the resistor is R one and R two in parallel: ten kilohms in parallel with ten kilohms, five kilohms here. This is the divider's output resistance.

Connect a load, and it forms a new divider with that hidden five kilohms. For the one kilohm load: four and a half volts, times one over five plus one. Zero point seven five volts. Same answer, one line. This simplification is called the Thévenin equivalent, after the French telegraph engineer Léon Charles Thévenin, and it works for any linear circuit built from resistors and sources, not just dividers.

## The puzzle, solved.

The one kilohm load is a fifth of the divider's five kilohm output resistance, so most of the four and a half volts is lost across that hidden resistor, and only zero point seven five reaches the load. The divider was fine. It just can't push enough current through its own resistance to feed a load that heavy.

Follow the same divider across a range of loads. A one kilohm load gives zero point seven five volts. Ten kilohms gives three. A hundred kilohms gives four point two nine. And ten megohms gives the full four and a half. The heavier the load, the further the output falls.

That gives the working rule. A load at least ten times the divider's output resistance keeps the output within about ten percent of its unloaded value, and a hundred times keeps it within one percent. The article has a calculator for trying your own values.

## Why you can't power things from a divider.

The rule rules out using a divider as a power supply. Take a five volt circuit that draws fifty milliamps, a typical figure for a small microcontroller board with a few L E Ds lit. It looks like a load of about a hundred ohms. To hold five volts within ten percent for that, the divider's output resistance would have to be about eleven ohms, which means resistors like twenty ohms over twenty-five. That pair passes zero point two amps from a nine volt supply, and turns one point eight watts into heat around the clock: several times the quarter watt the circuit itself uses. And the voltage would still wander as the circuit's current changed.

Dropping a supply voltage to power something is the job of a voltage regulator, which adjusts itself to hold its output steady, whatever the load draws. Dividers are for signals: sensing, scaling, and setting reference levels, where the load draws almost nothing.

## Measuring a divider.

A multimeter is a load too, which makes it a good way to see idea two in action. On its volts setting, a typical digital multimeter has an input resistance of about ten megohms. Fluke's specifications for its one fourteen to one seventeen meters give more than ten megohms for D C volts.

On a ten kilohm plus ten kilohm divider, with five kilohms of output resistance, ten megohms is two thousand times larger, and the meter reads four point four nine eight volts: indistinguishable from four and a half.

On a one megohm plus one megohm divider, with five hundred kilohms of output resistance, the meter is only twenty times larger. It reads four point two nine volts, almost five percent low, and the error is the meter's, not the circuit's.

So when a reading from a high-value divider looks low, check whether the meter itself is loading it, before suspecting a part. To measure a divider, measure voltage from the output to the bottom rail, with the circuit powered. Then measure each resistor with it unpowered, and lifted from the circuit, if the reading disagrees with the formula.

## Where you'll find them.

Once you know the shape, voltage dividers turn up everywhere, usually doing one of four jobs.

Adjustable voltage: the potentiometer. A potentiometer is a divider whose ratio you set by turning a shaft: the wiper splits one resistive track into R one and R two. Volume and brightness knobs work this way.

Turning resistance into voltage: sensors. A thermistor or a light-dependent resistor changes resistance, which a microcontroller can't read directly. Put it in a divider with a fixed resistor, and its changes become a voltage.

Scaling a voltage down: monitors. A battery, a solar panel, or a car's electrical system runs higher than a microcontroller's input can take. A divider scales it into range. The worked example below builds one.

And setting a regulator's output. Adjustable regulators read their own output through a divider. The L M three seventeen's output is one point two five volts, times one plus R two over R one, plus a small correction for the fifty microamps its adjust pin draws, according to the Texas Instruments datasheet. So changing one resistor sets the voltage.

## Worked example: a battery monitor.

An Arduino Uno's analog pins measure zero to five volts. A twelve volt lead-acid battery reads about twelve point six volts when fully charged, and higher while it's on a charger, so it has to be scaled down before it reaches a pin, with some headroom.

Designing for fifteen volts in and five volts out gives a ratio of one third, and the same twenty kilohm over ten kilohm pair from earlier. The junction connects to the Arduino's analog pin A0, and the bottom rail to the Arduino's ground. One third of the battery voltage reaches the pin, and the divider's bottom must share the Arduino's ground.

Three checks make it a good design.

Range: fifteen volts times a third is five volts at most, the top of the pin's range, and a full twelve point six volts gives four point two.

Output resistance: twenty kilohms in parallel with ten is about six point seven kilohms. The datasheet for the Uno's ATmega328P chip says its analog input is optimized for signals with an output impedance of approximately ten kilohms or less. Above that, the chip needs longer to charge its internal sampling capacitor, and readings become less accurate.

And drain: twelve point six volts over thirty kilohms is zero point four two milliamps, about ten milliamp-hours a day: nothing to a car battery.

There are two conversions. The divider divides by three, and the chip's analog-to-digital converter, the A D C, turns volts into a number from zero to ten twenty-three. A twelve point six volt battery puts four point two volts on the pin, which reads about eight hundred and sixty. The fifteen volt maximum puts five volts on the pin, which reads ten twenty-three, the top of the scale.

The sketch in the article undoes both conversions to report the battery voltage. Once a second, it reads the pin, divides the raw number by ten twenty-four and multiplies by five to get the volts at the pin, then multiplies by the divider ratio of three to get the volts at the battery, and prints the result to the serial port. For a more accurate reading, measure the two resistors, and use their real ratio instead of exactly three.

## Hands-on: a potentiometer on A0.

The quickest divider to experiment with is a potentiometer. Connect a ten kilohm pot's outer legs to the Arduino's five volt and ground pins, and its middle leg, the wiper, to A0. Then upload the same sketch, with the divider ratio set to one. Turning the shaft sweeps the Serial Monitor's reading from zero to five volts.

Its output resistance changes as you turn it: zero at either end, and largest in the middle, where the two halves are five kilohms in parallel with five kilohms: two and a half kilohms. That's comfortably under the ten kilohms the chip wants, which is why ten kilohm pots are the usual choice for Arduino inputs.

## Safety: when a divider fails.

A divider connected to a higher voltage than its load can survive is only as safe as its resistors. In the battery monitor, the top resistor is the only thing standing between twelve point six volts and a pin rated to an absolute maximum, the datasheet's limit beyond which damage can occur, of half a volt above the chip's supply: five and a half volts on an Uno.

A wiring slip puts the full voltage on the pin. If R one is shorted, skipped, or the wires to A0 and the battery are swapped, the pin sees the whole battery voltage, with nothing to limit the current, and the microcontroller can be destroyed. If R two comes loose, the pin is fed through R one alone, and rises above the chip's supply, held down only by its internal protection diodes. Check the wiring with the battery disconnected, and measure the divider's output with a multimeter before connecting it to the Arduino.

And never use a homemade divider on mains. Dividing household mains voltage down to measure it gives no isolation. Every part of the circuit, including the "low-voltage" side, can be at a lethal voltage relative to ground. Measuring mains takes purpose-built, isolated sensors, and a meter rated for it. Keep divider experiments to batteries and low-voltage D C supplies.

## Practice.

Six quick questions. Try each one before the answer.

Question one. A twelve volt supply feeds R one, three point three kilohms, over R two, one kilohm. What's the output, with nothing attached?

[pause 6]

Twelve volts, times one over four point three: about two point seven nine volts. The output is always the bottom resistor over the total.

Question two. You need three point three volts from a five volt signal, using standard resistor values, and drawing about one milliamp or less. Which pair would you choose?

[pause 8]

The output needs to be three point three over five, zero point six six of the input: very close to two thirds. So R one should be half of R two. One kilohm over two kilohms gives about three point three three volts, but draws five volts over three kilohms, about one point seven milliamps: over the budget. The ratio is right; the values are too small. Scale both up: ten kilohms and twenty kilohms give the same three point three three volts, at about zero point one seven milliamps. This pair is the classic way to bring a five volt signal down for a three point three volt chip's input.

Question three. A nine volt supply feeds two ten kilohm resistors, and a twenty kilohm load is connected to the output. What does the output read?

[pause 7]

The divider looks like four and a half volts behind five kilohms. The load forms a new divider with that five kilohms: four and a half volts, times twenty over twenty-five, is three point six volts. The load is only four times the output resistance, so the output sags twenty percent.

Question four. Two one megohm resistors divide nine volts. Your meter, with a ten megohm input, reads four point two nine volts instead of four and a half. Is a resistor out of tolerance?

[pause 6]

Probably not. The divider's output resistance is one megohm in parallel with one megohm: five hundred kilohms. The meter's ten megohms forms a new divider with it: four and a half volts, times ten over ten and a half, is about four point two nine volts. That's exactly the reading. The meter is loading the circuit. Measure each resistor out of circuit to be sure.

Question five. The battery monitor, twenty kilohms over ten, returns a raw reading of seven hundred. What's the battery voltage, and is it healthy?

[pause 7]

Steps to pin volts, then undo the divider. Seven hundred over ten twenty-four, times five volts, is about three point four two volts at the pin. Times three, about ten point two five volts at the battery. A twelve volt lead-acid battery at about ten point three volts, under no load, is deeply discharged: well below the roughly twelve point six volts of a full one.

Question six. Someone proposes powering a five volt board that draws about fifty milliamps from a nine volt battery, through a divider. What goes wrong, and what should they use instead?

[pause 6]

The board looks like a load of about a hundred ohms, so the divider's output resistance would have to be about eleven ohms for the voltage to hold within ten percent. That wastes more power in the resistors than the board uses, about one point eight watts for a twenty over twenty-five ohm pair, and the voltage still changes as the board's current does. A voltage regulator holds the output steady regardless of the load, and is the right part for supplying power.

## Quick recap.

The output voltage is the input, times R two over R one plus R two. Series resistors share the supply in proportion to their resistance, and the output is the bottom resistor's share.

The ratio sets the voltage. The values set the current, which flows all the time. Larger values waste less; smaller values hold up better under load.

A load joins R two. Anything on the output is in parallel with the bottom resistor, so it pulls the output down.

From the output, a divider is a battery behind a resistor: its unloaded voltage behind R one in parallel with R two. That's the Thévenin equivalent.

Ten times and a hundred times. A load ten times the output resistance sags about ten percent; a hundred times, about one percent.

Signals, not power. Dividers scale and sense. Supplying a lower voltage to a circuit is a regulator's job.

Keep it under ten kilohms for an Arduino. The ATmega328P's analog input wants a source resistance of ten kilohms or less.

And the top resistor is a safety part. Lose it, and the full input voltage reaches whatever is on the output.

[pause 1]

Resistors share voltage instantly, and forever. Next comes Capacitors, which add time to the picture. Put one where R two is, and the output takes a predictable while to rise, which is how circuits make delays, smooth power, and flash a camera.

That's the end of Voltage Dividers.
