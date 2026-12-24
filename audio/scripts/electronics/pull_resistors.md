---
title: "Pull-up and Pull-down Resistors: A Pin's Resting State"
source: src/content/electronics/pull_resistors.md
---

Flux and Filament. Electronics, Microcontrollers. Article four: Pull-up and Pull-down Resistors. A Pin's Resting State.

[pause 1]

A doorbell button has a spring in it. Let go, and it snaps back to a known position: off. Without that spring, the button would sit wherever it was last nudged, and the bell would ring, or stay silent, more or less at random.

A microcontroller's input pin has no spring. Left to itself, it sits at no particular voltage, and drifts on the slightest electrical disturbance. A pull-up or pull-down resistor is the spring you add yourself. It gives the pin a definite state to rest at, so the only thing that ever changes its reading is the button or sensor you actually wired up.

This article explains why a bare input misbehaves, the two ways to fix it, how to choose between them, and how to pick the resistor's value.

## Why a bare input floats.

A pin set to input does one thing: it measures the voltage on it, and reports high or low. It draws almost no current of its own; it just listens. That sensitivity is the problem.

A wire connected to nothing still behaves like a tiny antenna. It picks up stray electrical fields from the mains wiring in your walls, from nearby jumper wires, even from your hand moving near it. With nothing holding the pin at a real voltage, those faint signals are all it has to report. Read it, and you'll get high, then low, then high again: a pin that "reads a button", but changes its mind when no one is touching anything. This drifting, undefined state is called floating. A floating pin reports whatever it picks up. A pull-down gives it one answer.

A button by itself doesn't fix this. A button only connects two points while it's pressed. The rest of the time, the pin on the other side of it is connected to nothing, and floats. To read a button reliably, you need something that holds the pin at a known voltage whenever the button isn't doing it. That something is a resistor.

## Two ways to pin it down.

There are two arrangements, and they're mirror images of each other.

A pull-down resistor connects the pin to ground. Whenever nothing else is driving the pin, the resistor gently "pulls it down" to zero volts, so it reads a steady low. Press the button, which connects the pin to five volts, and the pin reads high. In the schematic, five volts goes through the pushbutton to the pin, and the same point goes down through a ten kilohm resistor to ground. With the button open, only the pull-down connects the pin to anything, so it rests low. With the button pressed, the button connects the pin to five volts, so it reads high. The logic reads naturally: pressed means high.

A pull-up resistor connects the pin to the supply voltage instead. Whenever nothing else is driving the pin, the resistor "pulls it up" to five volts, so it reads a steady high. Press the button, wired to connect the pin to ground, and the pin reads low. In the schematic, five volts goes through a ten kilohm resistor to the pin, and the same point goes down through the pushbutton to ground. With the button open, only the pull-up connects the pin to anything, so it rests high. With the button pressed, the button connects the pin to ground, so it reads low. The logic is inverted: pressed means low. That feels backwards at first, but it's the more common arrangement, and the next section explains why.

Either way, the pin now has a definite answer at all times. The resistor decides the resting state; the button decides the other state.

## Built-in pull-ups: often no resistor needed.

Pull-ups win in practice because microcontrollers have them built into the chip, one per pin, switched on in software. No external resistor, no extra wiring.

On an Arduino, you enable it by setting the pin mode to input pull-up, instead of input. Then a digital read returns high when the button is open, and low when it's pressed.

That single setting connects a resistor of twenty to fifty kilohms between the pin and five volts, inside the chip: the range the ATmega328P datasheet gives. The button just connects the pin to ground. It's the simplest reliable way to read a button, which is why it's everywhere.

The Uno has pull-ups only. Its ATmega328P has internal pull-ups, but no internal pull-downs, so on an Uno, a pull-down is always an external resistor. Newer chips, such as the E S P thirty-two, and the Raspberry Pi Pico's R P twenty forty, offer both, selected with input pull-down. The pull-up habit dates from chips like the Uno's, and it stuck because it works everywhere.

## Sizing the resistor.

A pull resistor's value is a balance, and Ohm's Law sets both ends of it.

When the button is pressed, the resistor has the full supply voltage across it, so it passes a small current straight from five volts to ground, for as long as you hold the button. The current is the voltage over the resistance.

Too small, say a hundred ohms: five volts over a hundred ohms is fifty milliamps, wasted continuously while pressed. That's more than an L E D draws, and at a quarter of a watt, it's the full rating of a typical quarter watt resistor, all turned into heat for nothing.

Too large, say ten megohms: the pull is so weak that noise can overpower it, and the pin starts to float again, the very problem you were solving.

Just right, ten kilohms: five volts over ten thousand ohms is half a milliamp. Negligible waste, yet a firm enough grip to hold the pin steady. The Uno's built-in pull-up, at twenty to fifty kilohms, wastes a tenth to a quarter of a milliamp.

That's why ten kilohms is the everyday default for a pull-up or pull-down on a button. It's strong enough to win against noise, and weak enough that the current it wastes doesn't matter.

## A steady pin can still bounce.

A pull resistor fixes the pin when the button is open. The moment of pressing is a separate problem. A button's metal contacts don't close cleanly: they spring apart and touch again several times in the first few milliseconds. A sketch that counts presses can see one press as several.

The fix is in software, and it's called debouncing: when the pin changes, wait until it has held its new level for a short time before believing it. Arduino's built-in debounce example waits fifty milliseconds, with a comment saying to increase it if the output flickers. That's well past the bounce, and far shorter than any human press. It times those fifty milliseconds by comparing the board's running clock with the time of the last change, rather than calling delay, so the sketch never stops. The article on millis and interrupts explains the pattern.

## Where you'll meet them again.

The same idea, giving a line a defined resting voltage, shows up all over electronics.

Buttons and switches: the case in this article.

Communication lines. Protocols like I squared C require pull-up resistors on their shared wires, so every device sees a clean high when no one is talking.

And reset and enable pins. Many chips need a pull-up or pull-down to sit in a known state at power-on, instead of doing something random.

Learn the pattern on a button, and a datasheet's "add a four point seven kilohm pull-up" stops being mysterious.

## Practice.

Three quick questions. Try each one before the answer.

Question one. You want a circuit where the input pin reads low at rest, and high when the button is pressed. Which resistor arrangement is that, and how is the button wired?

[pause 4]

That's a pull-down. The resistor ties the pin to ground, so it rests low. The button is wired to connect the pin to five volts, so pressing it drives the pin high. If you'd used a pull-up instead, the logic would be inverted: rest high, pressed low.

Question two. A beginner uses a two hundred and twenty ohm resistor as a pull-down, because it's what they had on hand. The circuit works, but they notice the resistor gets warm whenever the button is held. What's happening, and what should they use?

[pause 5]

While the button is held, the two hundred and twenty ohm resistor carries the full supply across it: five volts over two twenty, about twenty-three milliamps, dissipated as heat for as long as the button is down. It works, but it wastes current, and warms the part. A ten kilohm resistor does the same job while passing only about half a milliamp: strong enough to hold the pin, gentle enough to stay cool.

Question three. On a different board, you read a button with the pin set to input pull-up, and no external resistor anywhere, yet the pin reads reliably. How?

[pause 4]

Input pull-up switches on a pull-up resistor built into the microcontroller, connected internally between the pin and the supply. It does the same job as an external pull-up, so the pin rests high, and reads low when the button connects it to ground, with no external part.

## Quick recap.

The problem: a bare input pin floats. It drifts on electrical noise, and reads unpredictably. A button alone doesn't help, because it only connects the pin while pressed.

The fix: a pull-down ties the pin to ground, so it rests low; a pull-up ties it to the supply, so it rests high. The resistor sets the resting state; the button sets the other.

The easy way: microcontrollers have built-in pull-ups, enabled with input pull-up, so a button to ground needs no external resistor.

And the value: ten kilohms is the everyday default. Its current is small enough to ignore, about half a milliamp, and it's firm enough to beat the noise. Too small wastes power; too large floats again.

[pause 1]

You can now read an input as reliably as you can drive an output. Digital pins only answer high or low, though, and plenty of the world isn't on or off. Next comes Reading an Analog Sensor, which measures the voltage in between, using a temperature sensor whose output rises steadily with the heat.

That's the end of Pull-up and Pull-down Resistors.
