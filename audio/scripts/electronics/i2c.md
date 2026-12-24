---
title: "I²C: Many Devices on Two Shared Wires"
source: src/content/electronics/i2c.md
---

Flux and Filament. Electronics, Communication. Article two: I squared C. Many Devices on Two Shared Wires.

[pause 1]

An Arduino Uno can read eight temperature sensors using just two of its pins: the same two wires, running past every sensor. Each sensor answers only when it's spoken to by name, and none of them ever talks over another. But leave out two small resistors, and the same circuit does nothing at all. No sensor answers, and depending on the library, the code either hangs waiting for a reply, or reports a failure.

That's I squared C, the inter-integrated circuit bus, said "I squared C" or "I two C". Philips Semiconductors created it around nineteen eighty, for chips on the same board to talk to each other. Two ideas explain it.

First, every device can pull a wire low, and none can push it high. A resistor lifts each wire high whenever everyone lets go. Because no device ever drives high, any number of them can share a wire without fighting.

Second, one wire carries a clock, so nobody has to agree on a speed, and every message starts with an address. The device in charge sets the pace, and only the device whose address was called answers.

The missing resistors break idea one, and the second half shows exactly how.

## Two wires: S D A and S C L.

An I squared C bus is two signal wires, plus a shared ground.

S D A, serial data, carries the bits, in both directions.

S C L, serial clock, carries the timing.

On an Uno, they're pins eh four, for S D A, and eh five, for S C L, which the R three board also brings out to two labelled pins on its digital header. Every device on the bus connects to the same two wires.

One device, usually the microcontroller, runs the bus: it generates the clock, and decides who talks when. Current documents call it the controller, and the others targets. Older datasheets, including the one for the sensor in this article, use older terms for the same roles.

Picture an Arduino and three M C P ninety-eight oh eight temperature sensors, all on the same two wires, each target answering only to its own seven-bit address. Up to eight of these sensors fit on one bus. Serial needed two wires per pair of devices. I squared C needs two wires in total.

## Idea one: pull down, never push up.

A normal digital output drives its pin both ways: to five volts for high, and to zero volts for low. Wire two of them together, let one try high while the other tries low, and they fight: current pours from one straight into the other. That's why serial needed one T X wire per transmitter.

I squared C pins are different. Each is open drain. Inside, a transistor can connect the line to ground, or let go of it, and that's all. It can pull low, but it can't push high. A pull-up resistor on each line does that job: when every device lets go, the resistor lifts the line to the supply. Pull-up and Pull-down Resistors showed the same trick holding a button input high.

The line is high only if every device lets go, and low if any one pulls. As T I's application note on the bus puts it, an open-drain output "can either pull the bus down to a voltage, ground in most cases, or release the bus, and let it be pulled up by a pull-up resistor." Two devices pulling low at once is harmless: the line is just low. Nothing ever fights.

A definition. An open-drain output can only connect its pin to ground, or let it float. It can make a low, but never a high; an external pull-up resistor supplies the high. It's named after the drain terminal of the MOSFET that does the pulling. With a bipolar transistor, it's called open collector.

## The puzzle, solved.

Without the pull-ups, nothing ever lifts the lines high. They sit low, or drift, the controller can't produce a clean clock, and no target ever sees its address. The Arduino's Wire reference says it directly: "a pull-up resistor is needed when connecting S D A and S C L pins." Many sensor breakout boards include them. A bare chip on a breadboard never does, so check the board's schematic.

## Choosing the pull-ups.

The resistor's value is a balance, and the ATmega328P datasheet's two-wire bus requirements set both ends.

Too small, and a device can't pull the line low enough. A device must hold the line below zero point four volts while sinking three milliamps, so on five volts, the resistor must be at least five minus zero point four, divided by three milliamps: about one point five three kilohms.

Too large, and the line rises too slowly. Every wire and pin adds capacitance, and the pull-up has to charge it: an R C time constant, like any other. At a hundred kilohertz, the datasheet's limit is a thousand nanoseconds, divided by the bus capacitance. N X P's I squared C specification divides by a further zero point eight four seven three, because it times the rise from thirty to seventy percent of the supply, which allows a slightly larger resistor. The datasheet's simpler form errs on the safe side.

So on a five volt bus at a hundred kilohertz, the minimum is always one point five three kilohms, and the maximum falls as the capacitance rises: ten kilohms at a hundred picofarads, five at two hundred, and two and a half at four hundred. A common four point seven kilohm resistor sits inside the range, up to about two hundred picofarads.

Each pin adds up to ten picofarads, and the wires add more, so a short breadboard bus with a few devices sits near the top of that range, where four point seven kilohms is comfortable. That's why I squared C is a bus for chips on one board, or a short cable, not for running across a room.

## Idea two: a clock and an address.

Serial had no clock: both ends agreed on a baud rate, and the receiver timed each bit itself. I squared C sends the timing on its own wire. The controller pulses S C L, and the receiver reads S D A on each pulse, whatever the speed. The common speeds are a hundred kilobits a second, standard mode, and four hundred, fast mode, and the Arduino's Wire library accepts either.

## Start, bits, acknowledge, stop.

Because S C L marks every bit, S D A has a rule: it may only change while S C L is low. A change while S C L is high means something else, and the bus uses exactly that for its two markers.

Start: S D A falls while S C L is high. Every target starts listening.

Stop: S D A rises while S C L is high. The bus is free again.

Between them, bytes travel most significant bit first, the opposite of serial's least significant first, and every byte is followed by a ninth clock pulse, for the receiver to reply. To acknowledge, it pulls S D A low during that pulse. If S D A stays high, that's a not-acknowledge. Open drain makes this work: the sender lets go of S D A, and the receiver pulls it down. Nine clocks per byte: eight for the data, and one for the reply.

## Addresses.

The first byte after every start is an address. Seven bits pick the target, which allows a hundred and twenty-eight addresses, of which sixteen are reserved for special purposes, leaving a hundred and twelve. The eighth bit says which way the data will go: zero to write to the target, one to read from it. Only the target whose address matches pulls S D A low to acknowledge. Every other device ignores the rest of the transaction.

Chips set part of their address with pins. The M C P ninety-eight oh eight's datasheet gives its address as binary zero, zero, one, one, followed by its three address pins, each tied to ground, for zero, or to the supply, for one. That's hex one eight with all three grounded, up to hex one F with all three high: eight sensors, eight addresses, one bus.

Seven-bit and eight-bit addresses. Some datasheets and example code quote an "eight-bit address" that includes the read-write bit, such as hex three zero, for a device the Arduino calls hex one eight. Arduino's Wire library uses seven-bit addresses throughout. If a datasheet's number doesn't work, shift it right by one bit: divide it by two.

## Hands-on: reading an M C P ninety-eight oh eight.

The M C P ninety-eight oh eight is a digital temperature sensor: it measures, converts, and hands back a ready-made number. Its datasheet rates it to within half a degree, from minus twenty to a hundred degrees, with a resolution of zero point oh six two five degrees, and it runs from two point seven to five and a half volts, so it works straight from an Uno's five volts.

In the schematic, S D A on eh four and S C L on eh five run the width of the drawing, each pulled up to five volts through a four point seven kilohm resistor, with two sensors, at hex one eight and hex one nine, connected to both lines. It's one pair of pull-ups for the whole bus, not one per device. Each sensor also needs five volts and ground, and its address pins tied high or low.

## Is anyone there? A bus scanner.

The acknowledge makes a quick test possible: call every address, and see who answers. In the Wire library, ending a transmission returns zero when the address was acknowledged, and two when it wasn't.

The article's scanner sketch joins the bus as the controller, then counts through the addresses from eight to a hundred and nineteen, skipping the reserved ones at each end. For each, it begins a transmission and ends it, which sends a start, the address, and a stop. If the result is zero, some device pulled S D A low to acknowledge, and the sketch prints the address it found. With one sensor and its address pins grounded, the serial monitor shows "found a device at hex one eight". If it finds nothing, check the pull-ups first.

## Reading the temperature.

The sensor keeps its readings in registers: numbered slots inside the chip. The temperature is in register five, two bytes long. Reading it takes one transaction, in two halves: write the register number, then read two bytes back.

The controller sends a start, the address with the write bit, and the register number, each acknowledged by the target. Then it sends a repeated start, and the address with the read bit. The target sends the upper byte, which the controller acknowledges, and the lower byte, which the controller answers with a not-acknowledge, before sending stop. A repeated start turns the bus around, without letting another controller in between.

The article's sketch does exactly that, in words. It begins a transmission to the sensor, writes the register number, and ends the transmission with "false", which means no stop, so the next request starts with a repeated start. Then it requests two bytes, and reads them in order: upper, then lower.

The top three bits of the upper byte are alarm flags, not temperature, so the sketch clears them. The next bit is the sign. Below zero degrees, the datasheet's formula gives the magnitude, and the sketch makes it negative.

The arithmetic is the datasheet's own. The temperature in degrees is the upper byte times sixteen, plus the lower byte divided by sixteen, because each step of the twelve temperature bits is a sixteenth of a degree. An upper byte of one and a lower byte of a hundred and forty-eight gives sixteen, plus nine point two five: twenty-five point two five degrees.

## Serial and I squared C compared.

Both send one bit at a time; they solve sharing and timing differently.

Wires: serial uses T X and R X; I squared C uses S D A and S C L. Both add a ground.

Timing: serial uses an agreed baud rate with no clock; I squared C has a clock wire, set by the controller.

Devices: serial connects two, one at each end; I squared C connects many, each with an address.

Outputs: serial's push-pull pins drive high and low; I squared C's are open drain, with pull-ups.

Bit order: serial sends least significant first; I squared C, most significant first.

Replies: serial has none built in; I squared C acknowledges after every byte.

And typical use: serial for board to computer, and G P S and Bluetooth modules; I squared C for sensors, clocks, and displays on one board.

## Safety and good practice.

I squared C runs at logic voltages, so the risks are to parts, and to a bus that silently stops working.

Pull up to the right voltage. The pull-ups set the bus's high voltage. On a five volt Uno with a three point three volt-only sensor, five volt pull-ups put five volts on the sensor's pins, which can damage it. Check every device's supply range in its datasheet. Mixed-voltage buses need pull-ups to the lower voltage, or a level shifter made for I squared C. And give each device on a bus its own address: two devices answering the same address corrupt each other's replies.

## Practice.

Six quick questions. Try each one before the answer.

Question one. Two I squared C devices try to use S D A at the same moment, one sending a one, and the other a zero. What happens on the wire, and why isn't anything damaged?

[pause 5]

The line goes low. Sending a one means letting go; sending a zero means pulling down. One device pulling down wins, and since nothing drives the line high, there's no short between two outputs. The device sending the one can even notice the line isn't high, and back off: that's how two controllers can share a bus.

Question two. An M C P ninety-eight oh eight has its first address pin grounded, and the other two tied to five volts. What's its seven-bit address?

[pause 5]

Zero, zero, one, one, then zero, one, one: binary zero zero one one zero one one, which is hex one B, or twenty-seven.

Question three. A five volt bus at a hundred kilohertz has an estimated hundred and fifty picofarads of capacitance. Using the ATmega328P limits, what range of pull-up resistance is allowed? Is four point seven kilohms in it?

[pause 6]

The minimum is five minus zero point four, over three milliamps: about one point five three kilohms. The maximum is a thousand nanoseconds over a hundred and fifty picofarads: about six point seven kilohms. Four point seven kilohms is inside the range.

Question four. The sensor returns an upper byte of one, and a lower byte of eighty-eight. What's the temperature?

[pause 5]

The flags and sign bit are clear, so: one times sixteen, plus eighty-eight over sixteen. Sixteen plus five and a half: twenty-one and a half degrees.

Question five. A bus scanner reports no devices, on a sensor wired straight to eh four and eh five on a breadboard. Name the two most likely causes.

[pause 4]

No pull-up resistors: a bare chip has none, so the lines never go high. And S D A and S C L swapped. After those: a missing ground or supply, or a sensor whose address pins are floating.

Question six. You need to connect six sensors to an Uno, all within ten centimetres of it. Which bus, and why?

[pause 4]

I squared C. Six sensors on two shared wires, each with its own address, and a short bus, where capacitance stays low. Serial would need a separate T X and R X pair for each sensor, and the Uno has only one hardware serial port, already used by U S B.

## Quick recap.

Two wires, many devices. S D A carries data, S C L the clock. On an Uno: eh four and eh five.

Open drain plus pull-ups. Devices can only pull low; resistors make the high. Nothing ever fights.

Choosing pull-ups: at least one point five three kilohms on five volts, and at most a thousand nanoseconds over the bus capacitance at a hundred kilohertz. Four point seven kilohms suits a short bus.

A clock, not a baud rate. The controller drives S C L: a hundred kilobits a second standard, four hundred fast.

Start, stop, and the rule. S D A changes only while S C L is low. A change while S C L is high is a start or a stop.

Addresses and acknowledge. Seven address bits, plus read or write. The matching target pulls S D A low on the ninth clock.

Registers: write the register number, send a repeated start, and read the bytes back.

And check voltages and addresses. The pull-ups set the high voltage, and every device needs its own address.

[pause 1]

I squared C trades speed for pins. Next comes S P I, which makes the opposite trade: a select wire for every device, and no acknowledgements, in exchange for clocks twenty times faster, and a full-duplex design where reading a byte means sending one.

That's the end of I squared C.
