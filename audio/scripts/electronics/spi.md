---
title: "SPI: Fast Serial With a Wire for Every Device"
source: src/content/electronics/spi.md
---

Flux and Filament. Electronics, Communication. Article three: S P I. Fast Serial With a Wire for Every Device.

[pause 1]

An S D card, a colour display, and an analog-to-digital converter can all share the same three of an Arduino's pins, plus one more each, to say which device is meant, and the board can talk to them about twenty times faster than I squared C allows. Yet the bus they share has no addresses, so no device is ever called by name; and no acknowledgements, so the Arduino never learns whether anyone heard it. Stranger still, to read a single byte from one of them, the Arduino has to send one.

That bus is S P I, the serial peripheral interface, which Motorola built into its microcontrollers in the early nineteen eighties. Two ideas explain it.

First, every transfer is a swap. The controller and the device each hold a byte in a shift register, wired into a ring. Every clock pulse moves one bit each way at once, so after eight pulses, the two have traded bytes.

Second, a wire per device replaces the address. Each device has its own chip select line. The controller pulls one low, and only that device takes part; the rest ignore the clock entirely.

The send-to-read puzzle comes straight out of idea one, worked through on a real converter in the second half.

## Four signals.

An S P I bus uses three shared wires, plus one select wire per device, and a common ground.

S C K, the serial clock, driven by the controller, as in I squared C.

C O P I, controller out, peripheral in: data from the controller to the device.

C I P O, controller in, peripheral out: data from the device back to the controller.

And chip select, one per device, active low: the device takes part only while its chip select is low.

Older datasheets use older names for the two data lines, and for chip select; Arduino's S P I reference uses the newer ones. On an Uno, they're fixed pins: thirteen for the clock, eleven for controller out, twelve for controller in, and ten as the usual chip select, though any free digital pin can serve as a chip select.

## Idea one: every transfer is a swap.

Inside the controller, and inside each device, sits an eight-bit shift register: a row of eight bit-cells that can all move one place along on a clock pulse. S P I wires the two registers into a ring. The controller-out line carries bits out of the controller's register into the device's, and the controller-in line carries bits out of the device's register back into the controller's.

On every clock pulse, one bit leaves each register and enters the other. After eight pulses, the controller holds the device's byte, and the device holds the controller's. That's full duplex: data flows both ways at the same time, which serial managed only with two separate transmitters, and I squared C never does.

## The puzzle, solved.

The ring has no separate "receive" operation. The controller can only make bits move by pulsing the clock, and every pulse also shifts out one of its own bits. So reading a byte means sending one. If the controller has nothing to say, it sends zeros, or anything else the device will ignore, just to clock the answer back. Arduino's S P I transfer function reflects this exactly: it takes the byte to send, and returns the byte received.

A definition. A full-duplex link carries data in both directions at the same moment. S P I is full duplex: every clock moves one bit out, and one bit in. I squared C is half duplex: its single data line carries one direction at a time.

## Idea two: a wire per device.

I squared C put an address at the start of every message. S P I uses wires instead: each device has its own chip-select line from the controller. Pulling a device's chip select low tells it that the clock pulses that follow are for it. Three shared wires, plus one select wire for each device.

The deselected devices do one more thing that matters: they let go of the controller-in line, leaving their output in a high-impedance state, neither high nor low. Otherwise, several devices would drive that shared line at once, and fight: the very problem I squared C's open-drain design avoided.

## What the wires buy, and what they cost.

Choosing by wire instead of by address has consequences in both directions.

Speed. S P I's outputs drive actively both ways, rather than waiting for a pull-up resistor to lift the line, so the clock can run far faster. The Uno's S P I hardware runs at up to half its sixteen megahertz clock, eight megahertz, against I squared C's four hundred kilobits a second.

No acknowledgement. Nothing in S P I confirms that a device exists. As one summary puts it bluntly, the controller "could be transmitting to nowhere, and not know it." A disconnected device just returns whatever level the line happens to sit at, so a reading of all zeros, or all ones, is worth suspecting.

And pins. Every device needs another chip-select pin, so a bus with many devices uses up a microcontroller's pins, in a way I squared C never does. Each step up in speed costs another wire.

## Clock modes: one more agreement.

With no address and no acknowledgement, the one thing both sides must agree on is when to read a bit. Two settings define it: clock polarity, whether the clock rests low or high; and clock phase, whether bits are read on the first or second edge of each pulse. Together, they give four modes.

Mode zero: the clock idles low, and data is sampled on each rising edge. Mode one: idles low, sampled on falling edges. Mode two: idles high, sampled on falling edges. And mode three: idles high, sampled on rising edges. The device's datasheet names its mode, and the controller has to match it.

Mode zero is the most common. Getting the mode wrong is S P I's version of a wrong baud rate: the bits arrive, but get read at the wrong moments.

## Hands-on: reading an M C P thirty oh oh eight.

The Uno's own analog inputs cover six channels. The M C P thirty oh oh eight adds eight more over S P I: a ten-bit analog-to-digital converter that runs from two point seven to five and a half volts, and, according to Microchip's datasheet, supports modes zero and three, with a clock of up to three point six megahertz at five volts. Here, it reads a potentiometer, which is a voltage divider with a knob.

The wiring: Uno pin thirteen, the clock, goes to the converter's clock pin; pin eleven to its data-in; its data-out to pin twelve; and pin ten to its chip select. A ten kilohm potentiometer between five volts and ground has its wiper connected to the converter's channel zero. The converter's supply and reference pins go to five volts, and both its grounds to ground.

## Three bytes each way.

The datasheet describes the conversation bit by bit. With chip select low, the first one the converter sees on its data-in pin is a start bit. The next bit chooses single-ended input, and three more pick the channel. One clock later, it sends back a null bit, a zero, then the ten-bit result, most significant bit first.

Counted from the start bit, that's seventeen clocks, but an Uno's S P I hardware moves whole bytes. The datasheet's own solution is to pad the start with zeros, so the conversation fits three bytes exactly.

The controller sends seven zeros and a one, the start bit; then a byte whose top bit means single-ended, followed by the channel number; then a byte that doesn't matter. At the same time, the converter sends back a byte that doesn't matter; then a null bit, and the result's top two bits; then the result's bottom eight bits. With two and a half volts on a five volt reference, the result is five hundred and twelve. Idea one in action: the third byte the Arduino sends is only there to clock the answer back.

The article's sketch, described in words. In setup, the chip select pin starts high, so the converter isn't selected until a reading begins.

A function reads a channel. It begins a transaction at one megahertz, most significant bit first, in mode zero: comfortably inside the converter's limit. It pulls chip select low; from then until it goes high, the clock pulses are the converter's. It transfers the start byte, and throws away what comes back. It transfers the channel byte, and keeps what comes back: the two lowest bits are the result's top two bits. It transfers a byte of zeros, sent only to clock the last eight result bits back. Then it releases chip select, ends the transaction, and assembles the answer: the bottom two bits of the second byte, shifted up, plus the third byte. A number from zero to one thousand and twenty-three.

In loop, the sketch reads channel zero, converts the code to volts, prints both, and waits a quarter of a second. Turning the potentiometer sweeps the reading from zero to one thousand and twenty-three. The datasheet's formula is the same shape as the Uno's own converter: the code is one thousand and twenty-four, times the input voltage, divided by the reference. So with a five volt reference, two and a half volts reads five hundred and twelve.

## Choosing between the three.

With serial, I squared C, and S P I all on an Uno, the choice usually makes itself.

Wires: serial and I squared C use two plus ground; S P I uses three, plus one per device, plus ground.

Picking a device: serial has only two devices; I squared C uses an address; S P I uses a chip-select wire.

Clock: serial has none, only an agreed baud rate; I squared C and S P I both have one.

Direction: serial goes both ways at once, on two wires; I squared C one way at a time; S P I both ways at once.

Confirming receipt: only I squared C does it, with an acknowledge after each byte.

Speed on an Uno: serial commonly nine thousand six hundred to a hundred and fifteen thousand two hundred baud; I squared C a hundred or four hundred kilobits a second; S P I up to eight megahertz.

And typical devices: serial for the computer, G P S, and Bluetooth modules; I squared C for sensors, clocks, and small displays; S P I for S D cards, colour displays, and fast converters.

When a device only speaks one of them, the datasheet decides. When it speaks two, I squared C saves pins, and S P I saves time.

## Safety and good practice.

S P I runs at logic levels, so, as with the other buses, the risks are to parts, and to data.

Voltage levels, and floating selects. Many S P I devices, S D cards among them, are three point three volt parts. A five volt Uno's clock, data-out, and chip-select outputs need level shifting before they reach one, and many S D card breakout boards include it. Keep every unused chip-select pin high from the moment the sketch starts, as the setup above does. A floating chip select can select a device by accident, and two selected devices fight over the shared line.

## Practice.

Six quick questions. Try each one before the answer.

Question one. A sketch tries to read one byte from an S P I device without sending anything. Why can't it, and what does it send instead?

[pause 4]

Only clock pulses move bits, and every pulse also shifts a bit out of the controller's register. To get eight bits back, it must send eight: usually a byte of zeros, or whatever the datasheet says the device ignores. A transfer of zero does both at once, and returns the received byte.

Question two. Three devices share the clock and both data lines. The controller pulls the second chip select low, and leaves the first and third high. Which device responds, and what must the other two do with their output pins?

[pause 4]

Device two. Devices one and three must leave their outputs in high impedance, letting go, so device two is the only one driving the shared line.

Question three. How many Uno pins does S P I need for four devices? How many would I squared C need?

[pause 4]

S P I: three shared, plus four chip selects: seven pins. I squared C: two pins, as long as all four devices have different addresses.

Question four. The converter's second returned byte ends in the bits zero, one, and the third byte is binary zero one one zero zero one zero zero, a hundred. What's the ten-bit result, and what voltage is that with a five volt reference?

[pause 6]

Only the bottom two bits of the second byte count: zero, one, which is worth two hundred and fifty-six. Add the third byte, a hundred: three hundred and fifty-six. The voltage is three fifty-six times five, over one thousand and twenty-four: about one point seven four volts.

Question five. An S P I sensor returns the maximum value on every read, even with its input at zero volts. Name two likely causes.

[pause 4]

A disconnected or unpowered device. S P I has no acknowledgement, so the controller reads whatever the line floats or is pulled to, which can be all ones. Or the wrong clock mode, or the two data lines swapped, so the bits are read at the wrong moments, or not at all. Check wiring, and the datasheet's mode, first.

Question six. For each, which bus would you choose? A colour display that redraws the whole screen many times a second; four temperature sensors read once a second; and a link to a laptop for logging.

[pause 5]

S P I for the display: it needs the speed. I squared C for the sensors: two pins for all four, and once a second is no challenge. And serial for the laptop: it's what the U S B connection already is.

## Quick recap.

Four signals: the clock, controller out, controller in, and an active-low chip select per device. On an Uno: pins thirteen, eleven, twelve, and usually ten.

Every transfer is a swap. Two shift registers in a ring, one bit each way per clock: full duplex.

Send to read. Bits only move when the controller clocks them, so reading a byte means sending one.

A wire per device. Chip select picks the device, and deselected devices let go of the shared line.

Fast, but unconfirmed. Active drivers allow megahertz clocks, eight on an Uno. There's no acknowledge, so a missing device goes unnoticed.

Clock modes. Polarity and phase give modes zero to three. Match the datasheet; mode zero is most common.

The M C P thirty oh oh eight: three bytes each way, and the result is one thousand and twenty-four times the input, over the reference.

And choosing a bus: I squared C saves pins, S P I saves time, and serial talks to the computer.

[pause 1]

Serial, I squared C, and S P I all assume both ends run at the same voltage. Next comes three point three volts and five volts, which covers joining an Uno to the three point three volt parts that many modules use.

That's the end of S P I.
