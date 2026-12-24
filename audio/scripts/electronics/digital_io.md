---
title: "Digital Pins: How a Microcontroller Reads and Switches"
source: src/content/electronics/digital_io.md
---

Flux and Filament. Electronics, Microcontrollers. Article two: Digital Pins. How a Microcontroller Reads and Switches.

[pause 1]

Look at the light switch on your wall. It's up, or it's down. The light is on, or it's off. There's no "half-on": the switch commits to one of two states, and stays there until you move it.

A digital pin is a microcontroller's version of that switch. It's a single metal connection along the edge of the board that is only ever in one of two states: fully on, or fully off. A microcontroller like an Arduino Uno has a row of them, and your program decides, many times a second, which are on and which are off; or listens to whether the outside world is pushing them on or off.

That's the whole idea behind making hardware do something. This article covers what the two states actually are, the two jobs a pin can take, and why a pin almost never connects to anything without a resistor in the way.

## On, off, and nothing in between.

"Digital" means two states, and only two. Engineers give them names.

High: the pin is at the supply voltage. On an Arduino Uno, that's five volts.

Low: the pin is at zero volts, the same as ground.

A program only ever sees those two values, and that restriction is what makes digital reliable. When the Uno reads a pin, its chip treats anything above three volts as high, and anything below one and a half volts as low. Those are the ATmega328P datasheet's thresholds: sixty percent and thirty percent of the five volt supply. A signal that sags from five volts to four point six, or picks up a few hundred millivolts of noise, still reads exactly the same. The band between one and a half and three volts is the one place a reading isn't guaranteed, and a well-designed circuit never leaves a pin sitting there. Wide bands on each side are what let a digital input shrug off noise.

Your board may use three point three volts. The Uno's high is five volts, but many modern boards, including the E S P thirty-two, the Raspberry Pi Pico, and the B B C micro bit, use three point three. The idea is identical; only the voltage of high changes. It matters the moment you connect two boards together, as the safety section explains.

## A pin has two possible jobs.

Before a pin can do anything, you have to tell the microcontroller which of two jobs it should do.

Output: the pin provides voltage. The microcontroller drives it high or low, to switch something on or off, like an L E D.

Input: the pin senses voltage. The microcontroller reads whether something outside is holding the pin high or low, like a button being pressed.

You set this once, when the program starts, with pin mode. Get it backwards, and nothing works: an output pin can't hear a button, and an input pin can't light an L E D. An output supplies current; an input only measures voltage.

The code in this article is Arduino C and C plus plus. If void, the curly braces, or setup and loop are unfamiliar, What Is an Arduino? walks through what each piece means. The article shows each sketch as code; here, they're described in words.

## Job one: switching an L E D on.

The simplest useful thing a pin can do is turn a light on. The article's photo shows an Arduino Uno wired to a breadboard with three L E Ds and a button. Follow just one L E D. The pin connects to a resistor, the resistor to the L E D, and the L E D back to ground. Drawn as a schematic, that's pin D three, down through a two hundred and twenty ohm resistor, then an L E D, then to ground.

When the pin is high, it sits at five volts, while the far end of the L E D sits at zero volts, at ground. That five volt difference pushes current through the L E D, and it lights. When the pin goes low, both ends are at zero volts, no current flows, and the L E D goes dark.

In code, that's two steps: declare the pin an output once, in setup, with pin mode three, output; then drive it in loop, with digital write three, high.

Digital write three, high, puts five volts on pin three; digital write three, low, drops it to zero. Alternate between them with a pause in between, and the L E D blinks: the first program nearly everyone writes on a microcontroller.

## Why the resistor is not optional.

Notice the circuit never connects the L E D straight to the pin. There's always a resistor first, and leaving it out is the most common way beginners destroy their first component.

An L E D doesn't behave like a resistor. Below its forward voltage, about two volts for a red L E D, it passes almost nothing. Above it, the current climbs steeply with every extra fraction of a volt. Connected straight to five volts, it tries to draw far more current than it, or the pin, can survive. It may flare brightly and burn out, and it can damage the pin driving it. A resistor in series takes up the extra three volts, and sets the current. Two hundred and twenty ohms, about fourteen milliamps, is the usual choice on five volts.

Always put a resistor in series with an L E D. Connecting an L E D directly to a pin with no resistor lets too much current flow. The L E D can burn out instantly, and you can damage the microcontroller pin driving it. One resistor per L E D, every time.

## Job two: reading a button.

Reading the world is trickier than driving it, and the reason surprises people: a digital input pin connected to nothing doesn't reliably read low. It floats.

An unconnected pin acts as a tiny antenna, picking up stray electrical noise from the air, and from nearby wires. Read it, and you'll get high, then low, then high again, with no pattern: it's drifting through the undefined band between the two thresholds. The pin isn't broken; there's simply nothing holding it at a definite voltage. A button alone doesn't fix it, because a button only connects the pin to anything while it's pressed.

The fix is a second resistor that holds the pin at a definite voltage whenever the button isn't. This circuit uses a pull-down resistor, tying the pin to ground: the pin rests at a steady low, and reads high the instant the button connects it to five volts. With the pin pulled down, reading it is two lines. In setup, pin mode two, input, so pin two listens for the button. In loop, a variable called button state is set to digital read two: high when pressed, low when not.

Digital read returns the pin's current state, high or low. With the pull-down in place, that's high while you hold the button, and low the moment you let go.

Giving an input a reliable resting state is its own skill, pull-down versus pull-up, choosing the value, and the pull-up built into the chip, so it has its own article: Pull-up and Pull-down Resistors.

## Putting both jobs together.

The photo had three L E Ds and a button, and now both halves make sense. The button is an input, the L E Ds are outputs, and a program ties them together. Read the input, decide what to do, drive the outputs, thousands of times a second.

Power the same circuit up, and the program's idle state shows: the green L E D is lit, the reds are dark, waiting for the button.

That loop of reading inputs and driving outputs is the heartbeat of nearly every microcontroller program, from this button-and-L E D circuit, to a thermostat reading a sensor and switching a furnace. Read, decide, drive, repeat: the shape of almost every sketch.

## The same idea on every board.

Once you understand digital pins on an Arduino, you understand them everywhere. The same model carries over to other microcontrollers. Each digital pin can be set to input or output, reads or writes high or low, and floats if you leave an input unconnected. An E S P thirty-two, a Raspberry Pi Pico, a micro bit: same concept, same two jobs.

What changes from board to board is the detail, not the idea: the voltage of high, five volts on an Uno and three point three on most newer boards; the pin numbers, and how many there are; and the exact code, though the shape is always the same. Set the mode, then read or write.

Learn it once here, and every new board is just a new set of numbers on a pattern you already know.

## Safety.

An Arduino's five volts is far too low to give you a shock, but two mistakes destroy pins, and both are easy to make.

A pin can supply only a little current, and only at its own voltage. A microcontroller pin is meant to drive small loads: an L E D, or the input of another chip. An Arduino Uno pin is rated for about twenty milliamps, and forty milliamps is the absolute maximum before damage. A motor, a relay, a buzzer drawing real power, or a strip of L E Ds will try to pull far more, and can destroy the pin. When a load needs more current than a pin can give, the pin switches a transistor, and the transistor switches the load.

Voltage matters too. Five volts from an Uno pin fed into a three point three volt board's pin can damage that board. Before wiring two boards together, confirm they run at the same voltage, or put a level shifter between them.

## Practice.

Three quick questions. Try each one before the answer.

Question one. You set a pin to input, and wire a button to it: just the button, nothing else. With the button untouched, digital read returns high and low seemingly at random. The button isn't even pressed. What's happening, and what's the fix?

[pause 5]

The pin is floating. While the button is open, nothing connects the pin to a definite voltage, so it drifts on stray electrical noise. Add a pull-down resistor, around ten kilohms, from the pin to ground, so the pin rests at a steady low when the button is open. Or set the pin to input pull-up, to use the chip's built-in pull-up instead. Either way, the pin now has a defined state at all times.

Question two. A beginner wires an L E D directly between pin three and ground, with no resistor, and sets pin three high. The L E D flares brightly, and then goes dark forever. What happened?

[pause 4]

With no resistor to limit it, the current through the L E D shot far past what the L E D could handle. It overheated and burned out; that brief bright flare was it failing. The same over-current can damage the pin that was driving it. Every L E D needs a current-limiting resistor in series; two hundred and twenty ohms is a safe starting point on a five volt pin.

Question three. For each of these, would you set the pin to input, or output? A buzzer you want the program to sound. A switch on a door that tells the program whether the door is open. And a second L E D.

[pause 5]

The buzzer is an output: the program drives it. Many buzzers draw more current than a pin should supply, so drive one through a transistor. The door switch is an input: the program senses whether the switch holds the pin high or low. And the second L E D is an output, same as the first.

## Quick recap.

Two states only. A digital pin is high, the supply voltage, five volts on an Uno; or low, zero volts. Wide thresholds on each side make it shrug off noise.

Two jobs, set with pin mode. An output pin drives a load high or low; an input pin reads whether the outside world is holding it high or low.

Outputs need a resistor. Digital write high puts five volts on a pin. Always pass it through a current-limiting resistor before an L E D, or the L E D, and maybe the pin, burns out.

And inputs need a reference. A bare input pin floats on noise. A pull-down, or pull-up, resistor gives it a definite resting state, so digital read returns a reliable high or low.

[pause 1]

The fastest way to make this stick is to build it. Next comes Blink an L E D, which walks through wiring a single L E D and flashing your first sketch, end to end, on real hardware.

That's the end of Digital Pins.
