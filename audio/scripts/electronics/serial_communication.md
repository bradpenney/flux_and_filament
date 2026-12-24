---
title: "Serial Communication: How an Arduino Talks, Bit by Bit"
source: src/content/electronics/serial_communication.md
---

Flux and Filament. Electronics, Communication. Article one: Serial Communication. How an Arduino Talks, Bit by Bit.

[pause 1]

Every sketch in this section that prints a reading starts with a serial begin, at nine thousand six hundred. Open the serial monitor at nine thousand six hundred, and the readings appear as clean text. Set the monitor to any other speed, and the same board, sending the same text down the same cable, produces a screen of nonsense: odd symbols, accented letters, and boxes. The data didn't change; the receiver's idea of it did.

Two ideas explain why.

First, serial sends one bit at a time, down one wire in each direction. Each character is a number, each number is eight bits, and the wire is held high or low for a fixed time per bit, with a marker bit on each end of every character.

Second, there's no clock wire, only an agreement. Nothing on the wire says how long a bit lasts. Both ends are set to the same speed, the baud rate, in advance, and the receiver times everything from the start of each character.

Set the two ends to different speeds, and the receiver reads the right wire at the wrong moments. The second half shows exactly what that does to the letter A.

## Characters are numbers.

A wire can only carry voltages, so text has to become numbers first. The standard table for that is ASCII, the American Standard Code for Information Interchange, which gives every letter, digit, and punctuation mark a number from zero to a hundred and twenty-seven. Capital A is sixty-five, B is sixty-six, the digit zero is forty-eight, and a space is thirty-two.

Each number travels as one byte: eight binary digits, or bits, each either zero or one. Sixty-five in binary is zero, one, zero, zero, zero, zero, zero, one: one sixty-four, plus one one. So sending an A means sending those eight bits, and a digital pin can show each bit as low, zero volts, or high, five volts.

## Idea one: one bit at a time.

The Arduino's serial hardware is called a UART: a universal asynchronous receiver-transmitter. It sends a byte on its T X, or transmit, pin, as a timed sequence of high and low, and listens on its R X, or receive, pin for the same thing coming back. Between characters, the line rests high. Every character is then wrapped in a frame of ten bits.

First, a start bit: low, for one bit time. The drop from the resting high is the receiver's signal that a character is starting.

Then eight data bits, least significant bit first, so the A's bits go out backwards: one, zero, zero, zero, zero, zero, one, zero.

And then a stop bit, high, which returns the line to rest, and proves the frame ended where it should.

This layout is called eight N one: eight data bits, no parity bit, which is an optional error check, and one stop bit. It's the default for serial begin, and the most common format in use.

A definition. The baud rate is the number of bits sent per second on a serial line. At nine thousand six hundred baud, each bit lasts about a hundred and four microseconds. With eight N one framing, every character costs ten bits, so nine thousand six hundred baud carries nine hundred and sixty characters a second.

## What speed costs.

Ten bits per character makes the arithmetic easy: divide the baud rate by ten for characters per second. That adds up faster than it sounds. Each line the Reading an Analog Sensor sketch prints is about thirty-nine characters, including its line ending, and at nine thousand six hundred baud, it takes about forty milliseconds to send. At fifty-seven thousand six hundred, it's under seven milliseconds; at a hundred and fifteen thousand two hundred, about three and a half. That sketch waits a hundred milliseconds between readings, and forty of them can go to printing at nine thousand six hundred baud.

That's why sketches that print a lot use a hundred and fifteen thousand two hundred baud, twelve times faster. Both ends just have to agree, which is idea two.

## Idea two: no clock, only an agreement.

Nothing in the frame says how long a bit is. The receiver can see when the start bit begins, because the line drops, but after that, it's on its own. It has to know the bit time in advance, and check the line at the right moments. A UART samples each bit near its middle, the moment furthest from both edges, and starts the timing afresh on every start bit, so small errors never accumulate past one character.

When both ends use the same baud rate, the samples land in the middle of every bit. When they don't, they land in the wrong places. The wire carries the same A every time; only the receiver's timing changes.

## The puzzle, solved.

That's the screen of nonsense. A receiver at nineteen thousand two hundred samples twice as fast, bunched into the first half of the character. It reads the A as the byte six, an unprintable control code, and then finds the line low where the stop bit should be: a framing error. A receiver at four thousand eight hundred samples half as fast, runs past the end of the character, and reads two hundred and fifty-two, which a monitor shows as a u with two dots over it. Every character goes wrong in its own way, and the screen fills with symbols.

How close is close enough? The last sample, for the stop bit, comes nine and a half bit times after the start edge, and it has to land inside the stop bit, within half a bit of its middle. So the two clocks may disagree by at most about half a bit in nine and a half: roughly five percent. Simulating the letter A bears that out. A receiver four percent fast still reads it, and one six percent fast misses the stop bit.

A chip can't always hit a baud rate exactly, though, because it divides its own clock down to make the bit time. The ATmega328P datasheet's baud-rate tables show that from the Uno's sixteen megahertz clock, nine thousand six hundred baud comes out within zero point two percent, but a hundred and fifteen thousand two hundred is two point one percent off at best: inside the margin, but using up a good part of it. Still, the common way to break the agreement is simply setting the two ends differently.

## Wiring serial between two devices.

Between two boards, or a board and a module like a G P S receiver, a serial link needs three wires.

T X to R X, and R X to T X. What one side transmits, the other must receive, so the signal wires cross. Wiring T X to T X connects two transmitters together, with nothing listening.

And ground to ground. A high is only "five volts" relative to something. Without a shared ground, the two boards have no common reference to measure each other's voltages against.

On an Uno, the U S B cable is itself a serial link. A converter on the board turns U S B into serial on pins zero, which is R X, and one, which is T X. That's what the serial monitor talks to, and it's why Arduino's Serial reference warns that on the Uno, "connecting anything to these pins can interfere with that communication, including causing failed uploads to the board." Leave pins zero and one free, unless a project needs them, and disconnect anything on them while uploading.

## Voltage levels.

Serial between chips uses ordinary logic levels, but not every chip uses the same ones. The framing is the same everywhere; the voltages are not.

An Uno's T X swings to five volts, and many modern modules run at three point three, where five volts on an input can damage them. A voltage divider fixes the Uno-to-module direction: one kilohm over two kilohms turns five volts into three point three three. The other direction usually needs nothing. The module's three point three volt high is above the three volts the Uno's chip needs to read a high, though with little margin to spare. The divider only goes on the line the five volt side drives. Dedicated level-shifter chips do the same job for faster or bidirectional signals, and the article on three point three and five volt logic compares them.

Older equipment uses R S two thirty-two, a serial standard with much larger voltages. Arduino's Serial reference is blunt: R S two thirty-two ports "operate at plus or minus twelve volts, and can damage your Arduino board." Connecting to one takes an R S two thirty-two converter chip, or a U S B adapter made for it.

## Talking back: reading serial on the Arduino.

Serial goes both ways. Everything typed into the serial monitor arrives at the Uno's R X, where the hardware stores it until the sketch reads it. That storage, the receive buffer, holds sixty-four bytes.

The article's sketch controls the onboard L E D from the serial monitor. In setup, it sets the L E D as an output, begins serial at nine thousand six hundred, so open the monitor at nine thousand six hundred too, and prints an instruction: send one for on, zero for off.

In loop, it first checks serial available, which returns how many bytes are waiting in the receive buffer. Checking first means the sketch never waits for input that hasn't arrived. If something's there, serial read takes the oldest byte out of the buffer. If it's the character one, which is ASCII forty-nine, not the number one, the sketch turns the L E D on and says so. If it's the character zero, it turns it off. Anything else, including the line-ending characters the monitor may send after each line, is quietly ignored.

Upload it, open the serial monitor, type a one, and the L L E D by pin thirteen lights.

## Other serial buses.

UART serial is asynchronous: no clock wire, only the agreement. Two other buses that turn up on sensor and display modules, I squared C, the inter-integrated circuit bus, and S P I, the serial peripheral interface, add a clock wire, so the receiver never has to time anything itself, and let several devices share the same wires. The bits still travel one at a time; idea one carries over unchanged.

## Safety.

Serial runs at logic voltages, so the risks are to the parts, not to you.

Check voltages before connecting. Wiring a five volt T X straight to a three point three volt device's R X can damage the device, over time or at once, and R S two thirty-two's twelve volts can damage the Arduino. Check each device's logic voltage in its datasheet before connecting, and level-shift where they differ. Wiring T X to T X joins two outputs that may fight each other; if a link doesn't work, check for crossed wires before anything else.

## Practice.

Six quick questions. Try each one before the answer.

Question one. The letter B is ASCII sixty-six. What are its eight bits, and in what order do they leave the T X pin?

[pause 6]

Sixty-six is sixty-four plus two, so B is zero, one, zero, zero, zero, zero, one, zero. Least significant bit first, the data bits leave as zero, one, zero, zero, zero, zero, one, zero, wrapped in a low start bit and a high stop bit.

Question two. How long does one bit last at a hundred and fifteen thousand two hundred baud, and how many characters a second can that carry, with eight N one?

[pause 5]

About eight point seven microseconds per bit. Ten bits per character gives eleven thousand five hundred and twenty characters a second.

Question three. A sketch begins serial at a hundred and fifteen thousand two hundred, and the serial monitor shows nothing but strange symbols. What's the most likely cause, and the fix?

[pause 4]

The monitor is set to a different baud rate, most likely the nine thousand six hundred default. Its samples land at the wrong moments, so every character comes out wrong. Open the monitor at a hundred and fifteen thousand two hundred.

Question four. You're connecting an Uno to a three point three volt G P S module that sends position data on its T X pin. Which pins connect to which, and does anything need level shifting?

[pause 6]

The G P S T X goes to the Uno's R X, the Uno's T X to the G P S R X, and ground to ground. The G P S's three point three volt T X can go straight to the Uno's R X, since three point three volts is above the Uno's three volt high threshold. If the Uno's T X is connected to the G P S R X at all, it needs a divider, one kilohm over two kilohms, to bring five volts down to about three point three.

Question five. Why does a mismatch of about five percent between the two ends' baud rates break a serial link, but not one percent?

[pause 5]

The receiver times each frame from its start edge, and samples near the middle of each bit. The last sample, for the stop bit, comes nine and a half bit times in, and must stay within half a bit of its target. Half a bit in nine and a half is about five percent. A one percent mismatch drifts only about a tenth of a bit by the end of the frame, and the next start bit resets the timing.

Question six. An Uno uploads fine on its own, but every upload fails once a Bluetooth module is wired to pins zero and one. Why?

[pause 4]

Pins zero and one carry the Uno's U S B serial link, which is how uploads reach the chip. The module's T X is driving the same R X line as the U S B converter, so the two collide. Disconnect the module while uploading, or connect it to other pins, with a software serial library.

## Quick recap.

Characters are numbers. In ASCII, A is sixty-five, and each character travels as one byte.

One bit at a time. The line idles high. A low start bit, eight data bits least significant first, and a high stop bit: eight N one.

The baud rate is bits per second. Nine thousand six hundred baud is a hundred and four microseconds a bit, and nine hundred and sixty characters a second.

No clock, only agreement. The receiver times each frame from its start bit, and samples mid-bit. Both ends must use the same baud rate.

Wrong speed, wrong bits. A mismatch beyond about five percent puts samples in the wrong bits: garbage characters, and framing errors.

T X to R X, ground to ground. The signal wires cross, and a shared ground gives both sides the same reference.

Check the voltages. Five volt and three point three volt logic need a divider or level shifter one way. R S two thirty-two's twelve volts never goes straight to an Arduino.

And two-way serial: serial available, and serial read, take bytes from a sixty-four byte receive buffer.

[pause 1]

Serial connects exactly two devices. Next comes I squared C, which connects many on just two shared wires, with a clock wire so nobody has to agree on a speed, and an address on every message, so only the right device answers.

That's the end of Serial Communication.
