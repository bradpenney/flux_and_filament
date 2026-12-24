---
title: "3.3 V and 5 V: Connecting Parts That Run at Different Voltages"
source: src/content/electronics/logic_levels.md
---

Flux and Filament. Electronics, Communication. Article four: Three point three volts and five volts. Connecting Parts That Run at Different Voltages.

[pause 1]

An Arduino Uno runs at five volts. The E S P thirty-two, the Raspberry Pi Pico, and a great many sensor boards run at three point three. Wire one straight to the other, and each direction has its own problem. The five volt side may not be guaranteed to read the three point three volt side's high, and the three point three volt side may be fed more voltage than its pins are rated for. Serial Communication met both on one pair of wires; this article is the general method. The figures come from the chips' own datasheets.

Three ideas cover it.

First, a high has to clear the receiver's threshold. Compare the lowest high the driver guarantees with the lowest voltage the receiver guarantees to read as high. The difference is the noise margin, and it has to be positive.

Second, every pin has a ceiling. On most chips, it's the supply plus a few tenths of a volt. Above it, the pin's protection diodes conduct, and current flows into a supply rail that was never meant to take it.

And third, translate with the part that fits the signal: a divider for slow one-way lines, a buffer chip for fast ones, and a MOSFET shifter for two-way open-drain buses, such as I squared C.

## Why there are two voltages.

Lower supply voltages arrived for power. Most chips are built from CMOS logic, and the power it spends switching grows with the square of the supply voltage. At the same capacitance and frequency, a chip at three point three volts spends about forty-four percent of the switching power it would at five: a saving of more than half. The five volt parts didn't go away, so mixed systems are normal.

## Idea one: a high has to clear the threshold.

Every digital datasheet gives four voltages, and joining two chips means comparing the driver's two with the receiver's two.

The output high voltage: the lowest voltage the driver guarantees when it outputs high.

The output low voltage: the highest voltage it guarantees when it outputs low.

The input high voltage: the lowest voltage the receiver guarantees to read as high.

And the input low voltage: the highest voltage it guarantees to read as low.

Between the receiver's two is the band Digital Pins calls not guaranteed. A connection is guaranteed to work when the driver's high is above the receiver's input high, and its low is below the receiver's input low. How far above and below is the noise margin. Noise on the wire has to exceed the margin before a bit can be misread.

Here are three chips' numbers.

The ATmega328P on the Uno, at five volts, reads high at or above three volts, and low at or below one and a half. It outputs a high of at least four point two volts, and a low of at most zero point nine, at twenty milliamps. The highest voltage allowed on a pin is five and a half.

The E S P thirty-two, at three point three volts, reads high from two point four seven five volts, and low below zero point eight two five. It outputs a high of at least two point six four, and a low of at most zero point three three. Its ceiling is three point six volts.

And the R P twenty forty on the Pico, at three point three volts, reads high from two volts, and low below zero point eight. It outputs a high of at least two point six two, and a low of at most a half. Its ceiling is three point eight volts.

The ATmega328P and E S P thirty-two thresholds are fractions of the supply, so they move with it. The ceilings are the supply plus half a volt for the ATmega328P and R P twenty forty, from their absolute maximum ratings, and the supply plus zero point three volts for the E S P thirty-two, the top of its input range.

## Three point three volts into five: works on the bench, not guaranteed.

An E S P thirty-two driving an Uno input has a high margin of two point six four minus three: minus zero point three six volts, on paper. The guaranteed high is inside the Uno's unguaranteed band. In practice, it usually works. The E S P thirty-two guarantees two point six four volts while the pin sources its rated current, about forty milliamps at full drive strength, and an input draws almost nothing, at most a microamp of leakage. So a lightly loaded three point three volt output sits much closer to three point three volts. That leaves about zero point three volts of margin, and nothing on either datasheet promises it. This is the "little margin to spare" from Serial Communication.

A receiver with lower thresholds fixes it. The seventy-four eh H C T one twenty-five, a buffer chip run at five volts, reads high from two volts, and low below zero point eight: the thresholds of the older T T L logic family. T I's datasheet calls its inputs "T T L-voltage compatible", which is what the T in its name marks. Against it, the E S P thirty-two's margins are zero point six four volts for a high, and zero point four seven for a low, both guaranteed. The same three point three volt high, measured against two different five volt inputs.

## Idea two: every pin has a ceiling.

The ceiling for the ATmega328P and the R P twenty forty is an absolute maximum, the supply plus half a volt: a stress the chip survives, not a voltage it works at. Microchip's datasheet puts it plainly: stresses beyond the absolute maximum ratings "may cause permanent damage to the device." For the E S P thirty-two, it's the top of the specified input range. A five volt signal into a three point three volt R P twenty forty pin is one point two volts over.

## Clamp diodes.

What sets that ceiling is inside the pin. A CMOS input has a clamp diode to each supply rail, there to bleed off static discharge and spikes, and manufacturers' datasheets specify the maximum current that may flow through them. Once the pin rises one diode drop, about zero point seven volts for silicon, above the supply, the upper diode conducts, and current flows from the five volt output, through the pin, into the three point three volt rail. The diode protects the pin by passing the excess to the supply rail.

Microchip's booklet of three volt tips spells out what that current does.

It needs a limit. A five volt output has a source resistance of around ten ohms, so without a series resistor, almost nothing limits the current. The booklet says to keep the current in the microamp range, because too much risks latch-up: parasitic transistors inside the chip, switched on by an out-of-range input, that can damage or destroy it.

It goes somewhere. The current flows into the three point three volt rail, and "this injected current can float the three point three volt supply voltage above three point three volts", when that rail is lightly loaded.

And it can power a board that's switched off. Raspberry Pi marks some R P twenty forty pins as fault tolerant, meaning very little current flows into the pin while it's below three point six three volts, with the chip's input-output supply at zero. The datasheet makes no such promise for the others.

## "Five volt tolerant" means what the datasheet says.

Some three point three volt parts accept five volts on their inputs, and the datasheet says so, with conditions attached.

The seventy-four L V C one twenty-five eh, run at three point three volts, has inputs that "accept voltages to five point five volts", at any valid supply voltage.

The R P twenty-three fifty, the chip on the Raspberry Pi Pico two, has fault-tolerant pins that "tolerate voltages up to five point five volts, provided the input-output supply is powered to three point three volts." The four analog-capable pins aren't among them, and an unpowered chip is limited to three point six three volts on every pin.

And the E S P thirty-two and R P twenty forty make no such claim.

Read the absolute maximum table and the pin types for every chip in a mixed system. A forum post that a chip is "five volt tolerant" is not a datasheet.

## Idea three: translate with the part that fits.

A level translator passes a logic signal from one voltage to another. Which one fits depends on three questions: which direction the signal goes, how fast it switches, and whether its outputs are push-pull, driven both high and low, or open-drain, pulled low and released, like I squared C.

## Five volts down to three point three: a divider or a buffer.

For one direction, five volts down to three point three, the simplest translator is the divider that Serial Communication uses: one kilohm over two kilohms turns five volts into three point three three. Its cost is speed. The pin and wiring add capacitance, and the divider has to charge it through the two resistors in parallel: an R C time constant, like any other. Microchip's booklet works an example with thirty-five picofarads in total. For the input to rise from zero point three to three volts within one microsecond, the resistors must be no larger than about eight point two and fifteen point nine kilohms.

For fast lines, such as an S P I clock, or for several lines at once, use a buffer chip. The seventy-four L V C one twenty-five eh, powered at three point three volts, has four buffers whose inputs accept up to five and a half volts, and read high from two volts, and whose outputs swing from zero to its three point three volt supply.

## Three point three volts up to five: a buffer with T T L inputs.

In the other direction, the seventy-four eh H C T one twenty-five, powered at five volts, reads high from two volts, and outputs at least four point four volts at a light load. It turns an E S P thirty-two's two point six four volts into a high that clears the Uno's three volts by more than a volt. Each of the four buffers in either chip has an output-enable pin, held low to pass the signal.

## Both directions on an open-drain bus: one MOSFET.

An I squared C line is driven low by whichever device is talking, from either side, so a one-way buffer won't do. A Philips application note gives a circuit with one N-channel MOSFET per line: its gate to the low supply, its source to the low side, its drain to the high side, and a pull-up resistor on each side, to its own supply.

The note walks through three states.

When nobody pulls the line low, the three point three volt side's pull-up holds the source at three point three volts, the same as the gate. The gate-to-source voltage is zero, so the MOSFET is off, and each side sits at its own supply.

When a three point three volt device pulls low, the source drops to zero, while the gate stays at three point three. The gate-to-source voltage passes the MOSFET's threshold, it turns on, and it pulls the five volt side low too.

And when a five volt device pulls low, the MOSFET's built-in body diode, between drain and source, pulls the three point three volt side down, until the gate-to-source voltage passes the threshold. Then the MOSFET turns on, and finishes the job.

Each side keeps its own high; a low from either side reaches the other. The MOSFET has to turn on well below the low supply. Onsemi's B S S one thirty-eight has a gate threshold of zero point eight to one and a half volts, and the application note asks for a threshold about a volt below the lowest low-side supply, which three point three volts clears. The pull-ups are sized as I squared C explains, one pair on each side.

## Auto-direction chips.

Chips that sense direction on their own come in two kinds, and the difference matters. T I's T X B oh one oh eight has outputs too weak to fight a pull-up. Its datasheet says pull-ups on its lines must be larger than fifty kilohms, and that it shouldn't be used with I squared C, or One-Wire, where an open-drain driver shares the line. For those, T I points to its T X S series, such as the T X S oh one oh eight E, designed for both open-drain and push-pull signals.

To sum up the choices. A slow line, such as serial at nine thousand six hundred baud, going down from five volts: a divider. A fast line, such as an S P I clock, going down: the seventy-four L V C one twenty-five eh. Any push-pull line going up to five volts: the seventy-four eh H C T one twenty-five. I squared C, or another open-drain bus, in both directions: the B S S one thirty-eight shifter, or a T X S chip. And push-pull lines that change direction: the T X B chip.

## Where you might have seen this.

Addressable L E D strips built on the W S twenty-eight twelve B are a five volt input that a three point three volt board can't drive directly. The datasheet sets its data input's high threshold at seventy percent of its supply: three and a half volts at five, above even a perfect three point three volt high. Adda fruit's NeoPixel guide says the same. A seventy-four eh H C T one twenty-five between the board and the first L E D fixes it, for the reasons in idea one. And the small "logic level converter" boards sold for hobby use are built on idea three's MOSFET circuit: SparkFun's four-channel board repeats it on each channel.

## Safety: ground first, power both sides.

Logic voltages can't harm a person, but they damage parts quietly. A pin pushed past its absolute maximum may keep working for a while, so a working circuit isn't proof the connection is safe.

Join the grounds. A voltage is only defined against a reference. Two boards without a common ground have no agreed zero volts, and every threshold is measured from it.

Power the three point three volt side before driving its inputs. With its supply off, the chip's rail sits near zero, so its upper clamp diodes conduct from about one diode drop, and the signal powers the chip through them.

Give a translator both supplies. Each side of a level translator needs its own supply connected: a steady, regulated voltage on both.

And check the chip, not the board's label. A breakout board may add its own regulator or level shifting, so its label and its chip can disagree. The board's schematic says which.

## Practice.

Four questions on margins, ceilings, and choosing a translator. Try each one before the answer.

Question one. A Raspberry Pi Pico, an R P twenty forty at three point three volts, drives a seventy-four eh H C T one twenty-five powered at five volts. What are the guaranteed high and low noise margins?

[pause 6]

High: two point six two minus two, zero point six two volts. Low: zero point eight minus zero point five, zero point three volts. Both positive, so the connection is guaranteed.

Question two. An Uno's T X, swinging to five volts, is wired straight to a Pico's R X pin. By how much does it exceed the Pico's limit, and what carries the excess?

[pause 5]

The R P twenty forty's limit is its supply plus half a volt, three point eight, so five volts is one point two volts over. The pin's upper clamp diode conducts, and current flows from the Uno's T X into the Pico's three point three volt rail, limited by almost nothing. Use a divider, or a seventy-four L V C one twenty-five eh.

Question three. A ten kilohm over twenty kilohm divider brings an Uno's eight megahertz S P I clock down to an E S P thirty-two, with thirty-five picofarads on the line. The divider charges it through ten and twenty kilohms in parallel. How long does the line take to reach the E S P thirty-two's threshold of about two and a half volts, and is that fast enough?

[pause 7]

Ten and twenty kilohms in parallel is six point six seven kilohms, and times thirty-five picofarads, that's a time constant of about two hundred and thirty-three nanoseconds. Rising toward three point three three volts, the line reaches the threshold after about one point three six time constants: about three hundred and seventeen nanoseconds. At eight megahertz, each half of the clock lasts sixty-two and a half nanoseconds, so no. A one kilohm over two kilohm divider is ten times faster, about thirty-two nanoseconds, still half the time available. The buffer chip is the safer choice.

Question four. An Uno at five volts and a three point three volt sensor share an I squared C bus. Which translators from this article suit it, and which doesn't?

[pause 5]

The B S S one thirty-eight shifter, one per line, with pull-ups on each side, or a T X S oh one oh eight E. Not a T X B oh one oh eight: T I says it shouldn't be used where an open-drain driver shares the line, and its pull-ups would have to be over fifty kilohms. And the one-way buffers can't pass a low back from the sensor.

## Quick recap.

Four voltages. The output high and output low are what a driver guarantees; the input high and input low are what a receiver guarantees to read.

The noise margin: the driver's high minus the receiver's input high, and the receiver's input low minus the driver's low. Both must be positive for a guaranteed connection.

Three point three volts into an Uno. The E S P thirty-two guarantees two point six four volts; the Uno needs three. It usually works, lightly loaded, but it isn't guaranteed.

The absolute maximum: about the supply, plus zero point three to half a volt. Above it, the clamp diode conducts into the supply rail.

Five volt tolerant: only where the datasheet says so, and under its conditions.

And translators. A divider for slow lines going down. Buffer chips for fast lines: the L V C part going down, and the H C T part going up. And a B S S one thirty-eight shifter, or a T X S chip, for open-drain buses; a T X B chip only for push-pull.

[pause 1]

That completes Communication. A three point three volt part on a five volt board also needs three point three volts to run on. The section continues with Power, starting with Cells and Batteries: Chemistry, Capacity, and Care.

That's the end of three point three volts and five volts.
