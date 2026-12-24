---
title: "What Is an Arduino? The Board and Its First Sketch"
source: src/content/electronics/what_is_an_arduino.md
---

Flux and Filament. Electronics, Microcontrollers. Article one: What Is an Arduino? The Board and Its First Sketch.

[pause 1]

The name comes up constantly around blinking L E Ds, robots, and home automation projects, and it gets used loosely: for a board, a piece of software, and a whole ecosystem, often in the same sentence.

This article untangles them: what's physically on the board, what a microcontroller actually is, and, because every article from here on shows real code, how to read the few lines every Arduino program starts with. No prior electronics or coding knowledge is assumed. This is where both begin.

## The board itself.

Before any wiring, it helps to know what's on the board, and which parts matter.

Take the breadboard and wiring away, and what's left is the board on its own: a small rectangular circuit board, a bit bigger than a credit card, with a U S B port along one edge, and two rows of metal pin sockets along the front and back. That board is an Arduino Uno, the most widely used model in the Arduino family, and the one every article in this section uses.

The U S B port does two jobs at once. It powers the board, and it's the path your code travels to reach the chip.

The power jack runs the board away from a computer, from a wall adapter or a battery.

The reset button restarts the program on the board from the beginning.

The onboard L E D, labelled with a capital L, is a small light wired to pin thirteen. Because it needs no wiring, Blink an L E D uses it as the first test that a program has reached the board at all.

The pin headers are the rows of sockets along the edges, where breadboard wires plug in. They're the subject of the next article, Digital Pins.

And the chip near the corner is the part that actually matters. Everything else on the board exists to support it.

Finding a specific pin on the real board: every pin socket has its number or label printed beside it, in tiny white text called the silkscreen, easy to miss until you know to look. When an article says "pin three", don't count sockets from the end; look for the little three. The digital pins are numbered zero through thirteen along one edge. The analog pins are labelled eh zero through eh five on another. And ground appears more than once, since any ground pin works the same as any other.

## What that chip actually is.

That chip is a microcontroller; on the Uno, a part called the ATmega328P. The word sounds intimidating; the idea isn't. A microcontroller is a tiny, self-contained computer on one chip: a processor, a little memory, thirty-two kilobytes for programs and two kilobytes for working data, and the pins that connect it to the outside world. It has no screen, no operating system, and runs exactly one program.

The program lives in flash memory, which keeps it with the power off, so it survives a power cut. The working data lives in S RAM, and is lost when the power goes off.

Think of a wind-up music box. Wind it, and it plays one tune, the same way every time, with no menu, and no other song to choose. A microcontroller works the same way. You load one program onto it, and from the moment it powers on, that's all it does, until you load something different.

That single-mindedness is the point. A traffic light, a microwave's keypad, and a wall thermostat don't need to run a dozen apps; they need to do one job reliably for years. An Arduino Uno is a microcontroller with just enough hardware around it, the U S B port, the power jack, the pin headers, to make it easy to learn on.

## The program has a name: a sketch.

Arduino calls the program you load onto the board a sketch. It's an ordinary text file of code.

That code is C plus plus, a real, general-purpose programming language. Arduino didn't invent a language of its own. It adds a small set of ready-made functions on top of C plus plus, like pin mode and digital write, which you'll meet in Digital Pins, so you get a real language's full power, without needing to know all of it on day one.

## Reading your first sketch.

The smallest complete sketch does nothing yet, but every sketch, however complex, has its shape. It's two short blocks. The first reads "void setup", followed by an empty pair of parentheses, and then an opening and closing curly brace with nothing between them. The second is the same, but named "loop". That's all. The article shows it as code.

It looks like almost nothing, which makes it the perfect place to learn what every piece of punctuation is doing, before any actual instructions get added.

Setup and loop are functions: named, self-contained blocks of instructions. Every sketch has exactly these two, and the names are fixed, because the tools that build the sketch look for them by name.

The parentheses follow every function name, and hold any information the function needs. Setup and loop need none, so theirs are empty, but the parentheses are still required.

The curly braces hold everything the function does. Both are empty here, which is why this sketch does nothing.

And void means the function does something, but hands back no answer. Some functions return a result, a calculation, for instance. Setup and loop only act, so both are void.

That's the entire punctuation vocabulary of a sketch's skeleton. Everything else you'll learn is about what goes inside the braces.

## Why two functions, and why these two.

The Arduino core runs these two functions automatically, in a fixed pattern.

Setup runs exactly once, when the board powers on, or you press reset. One-time jobs, like telling a pin whether it's an input or an output, go here.

Loop runs as soon as setup finishes, then again and again, for as long as the board has power. Anything the program keeps doing, like checking a button or blinking a light, goes here.

You never call setup or loop yourself. The board calls them for you, which is why the names must be spelled exactly. One trip through setup, then loop, forever.

Add one real instruction, and the pattern holds. In the L E D example from Digital Pins, setup holds one line, pin mode, with the values three and output, so pin three will drive the L E D. And loop holds one line, digital write, with the values three and high, which puts five volts on pin three and turns the L E D on.

Pin mode and digital write are function calls too: functions Arduino has already written, each told by the values in its parentheses which pin to act on, and what to do. Each instruction ends with a semicolon, which does the job of a full stop: "this instruction is complete." Leave one off, and the sketch won't build.

The code is only half of it. On the board, the L E D connects to pin three through a resistor, two hundred and twenty ohms is typical, never straight to the pin. Without one, the L E D draws far more current than it, or the pin, can take.

You'll see comments in every code example. Text after two forward slashes on a line is a comment: a note for a human reader, which the board ignores completely. A line runs exactly the same with or without its comment; the comment is there purely to explain the line to you.

## Practice.

Three quick questions. Try each one before the answer.

Question one. A beginner types a sketch whose setup holds one line, pin mode with three and output, and an empty loop. It won't build. Looking at that line in the article, with nothing after the closing parenthesis, what's missing?

[pause 4]

A semicolon. That pin mode instruction needs to end with one, like every instruction inside a function's braces. As written, the tools building the sketch can't tell where that instruction ends.

Question two. You want a pin to be configured as an output exactly once, and you want the program to keep checking a button for as long as the board has power. Which function does each belong in?

[pause 4]

Configuring the pin is a one-time setup step, so it belongs in setup. Checking the button is something that has to keep happening, so it belongs in loop, which runs forever once setup finishes.

Question three. Would you expect a function that calculates and returns the sum of two numbers to be declared void?

[pause 4]

No. Void means "hands nothing back." A function whose entire purpose is to return a sum has an answer to give back to whatever called it, so it would be declared with the type of that answer, instead of void. You won't need to write one of these yet, but recognizing why setup and loop are void, because they perform an action, and don't calculate an answer, is the useful part.

## Quick recap.

The board: a U S B port, for power and code; a power jack; a reset button; pin headers along the edges; and a microcontroller chip, the part that actually runs your program.

The microcontroller: a tiny, dedicated computer. No operating system, no multitasking, just the one program you loaded, running forever from power-on.

The sketch: an Arduino program, written in C plus plus. Its code is text, and the tools that build it are covered in the Arduino C L I article.

And the skeleton. Every sketch has a void setup and a void loop. Setup runs once; loop runs forever after it. Functions, parentheses, braces, and semicolons are the punctuation everything else builds on.

[pause 1]

You know what's on the board, and what a sketch's bare structure means. Next comes Digital Pins, which puts that structure to work, driving an L E D and reading a button through the pin headers you just learned to identify.

That's the end of What Is an Arduino?
