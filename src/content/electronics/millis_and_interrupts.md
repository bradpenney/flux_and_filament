---
date: "2026-12-23 22:00"
title: "Timing Without delay(): millis() and Interrupts"
description: "Why delay() stops a sketch hearing anything, checking the clock with millis() instead, why the subtraction survives the 49-day wrap, and interrupts."
heading: "millis() and Interrupts"
level: Intermediate
section: electronics
deck:
  file: /downloads/electronics/millis_and_interrupts.apkg
  cards: 12
  blurb: "Why delay() stops a sketch hearing anything, the millis() pattern, the 49.7-day wrap, and interrupts."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *Electronics*, in *Microcontrollers*, beside the cards from any other article you've added."
---

:::about
This article is in the **Microcontrollers** topic and follows [Building a Threshold Ladder](/electronics/threshold_output/). It uses `delay()` from [Blink an LED](/electronics/blink_an_led/), a button read with `INPUT_PULLUP` from [Pull-up and Pull-down Resistors](/electronics/pull_resistors/), and `Serial.println()` from [Reading an Analog Sensor](/electronics/analog_input/). The facts about each function come from Arduino's language reference.
:::

Every sketch so far has done one thing at a time. Blink an LED, wait a second, blink again. That's fine until the sketch has to do two things: blink an LED *and* notice a button. Then `delay()` becomes the problem, because a sketch inside `delay()` notices nothing at all.

Three ideas fix it:

1. **delay() stops everything.** While it waits, `loop()` doesn't run, so no input is read.
2. **Check the clock, don't wait for it.** `millis()` says how long the board has been running; comparing it with a saved time lets `loop()` run constantly and act only when an interval has passed.
3. **Some events can't wait for loop().** An interrupt runs a short function the moment a pin changes, whatever `loop()` is doing.

## Idea One: delay() Stops Everything

Arduino's reference for `delay()` is plain about the cost: "No other reading of sensors, mathematical calculations, or pin manipulation can go on during the delay function, so in effect, it brings most other activity to a halt." A few things carry on underneath, because `delay()` doesn't disable interrupts: serial data arriving on the RX pin is still recorded, and [PWM](/electronics/pwm_and_servos/) outputs keep running. But your own code is stopped.

Here's the problem in a sketch. It blinks an LED on pin 3 once a second, and is meant to light the built-in LED while a button on pin 2 is held:

```cpp title="Blinking and a button, with delay()"
void setup() {
  pinMode(3, OUTPUT);
  pinMode(LED_BUILTIN, OUTPUT);
  pinMode(2, INPUT_PULLUP);   // (1)
}

void loop() {
  digitalWrite(LED_BUILTIN, digitalRead(2) == LOW ? HIGH : LOW);   // (2)
  digitalWrite(3, HIGH);
  delay(1000);
  digitalWrite(3, LOW);
  delay(1000);
}
```

1. The button connects pin 2 to ground; the internal pull-up holds it HIGH otherwise, so pressed reads LOW.
2. The button is checked once per pass through `loop()`, which with two `delay(1000)` calls is once every two seconds.

<figure>
  <img src="/images/electronics/millis_and_interrupts/blocked.svg" alt="Two timelines over two seconds, with a button held from 1.2 to 1.5 seconds. In the top one, using delay of 1000, loop runs at 0 and at 1 second and spends the rest of each second inside delay, where nothing else runs, so the press is never seen. In the bottom one, using millis, loop runs dozens of times a second, drawn as close-set ticks, and sees the press on the next pass." width="900" loading="lazy">
  <figcaption>A press that starts and ends inside a delay() is never seen. The ticks in the lower row are schematic: how often loop() runs depends on what's in it.</figcaption>
</figure>

The built-in LED responds late, or not at all: a press shorter than the time left in the current `delay()` is missed entirely. The sketch isn't broken. It's doing exactly what it says, and most of what it says is "wait".

## Idea Two: Check the Clock, Don't Wait for It

`millis()` returns the number of milliseconds since the board started running the sketch, as an `unsigned long`. Instead of waiting for a second to pass, the sketch notes the time when it last changed the LED and, on every pass through `loop()`, asks whether a second has passed since then. If not, it carries on with everything else.

This is Arduino's own Blink Without Delay example, with the button added:

```cpp title="Blinking and a button, with millis()"
const int ledPin = 3;
const int buttonPin = 2;
const unsigned long interval = 1000;   // (1)

unsigned long previousMillis = 0;      // (2)
int ledState = LOW;

void setup() {
  pinMode(ledPin, OUTPUT);
  pinMode(LED_BUILTIN, OUTPUT);
  pinMode(buttonPin, INPUT_PULLUP);
}

void loop() {
  unsigned long now = millis();
  if (now - previousMillis >= interval) {   // (3)
    previousMillis = now;                   // (4)
    ledState = (ledState == LOW) ? HIGH : LOW;
    digitalWrite(ledPin, ledState);
  }
  digitalWrite(LED_BUILTIN, digitalRead(buttonPin) == LOW ? HIGH : LOW);   // (5)
}
```

1. Times are `unsigned long`, the type `millis()` returns. The next section explains why that matters.
2. When the LED last changed. It starts at 0, so the first change comes one second after the sketch starts.
3. *How long since the last change?* Write the test exactly this way, as a subtraction; Idea Two's last section shows why.
4. Start the next interval from now.
5. Nothing in `loop()` waits any more, so this line runs on every pass and the button responds at once.

Each task in `loop()` keeps its own saved time and its own interval, so a second LED blinking at a different rate is one more `previousMillis`, one more interval, and one more `if`. None of them blocks the others. Practice question 2 builds it.

### Why unsigned long

The reference warns that doing time arithmetic with a smaller type such as `int` causes logic errors. On an Uno, an `int` is 16 bits and holds at most 32,767, per Arduino's `int` reference. `millis()` passes 32,767 after 32.8 seconds, and an `int` holding the time goes wrong from then on. A signed `long` lasts longer, but as the reference notes, its maximum is half that of an `unsigned long`.

### The 49-Day Wrap

An `unsigned long` is 32 bits, so the largest value `millis()` can return is 2³² − 1 = 4,294,967,295 ms. One millisecond later it goes back to 0. That's 2³² ms ÷ 86,400,000 ms a day ≈ **49.7 days**, which Arduino's reference rounds to "about 49 days".

A sketch that runs for months crosses the wrap, and the subtraction in `now - previousMillis` handles it. Unsigned arithmetic in C++ wraps the same way the counter does, so the difference comes out as the true elapsed time:

<figure>
  <img src="/images/electronics/millis_and_interrupts/wrap.svg" alt="A dial standing for millis as a 32-bit unsigned counter, 0 at the top, about 2.1 billion at the bottom, wrapping back to 0 after 49.7 days. A start time 296 milliseconds before the wrap, at 4,294,967,000, and a now 200 milliseconds after it, at 200, are joined by a short green arc of 496 milliseconds, drawn exaggerated. Beside it, the arithmetic: now minus start equals 496 because unsigned subtraction wraps the same way; the alternative test, now at least start plus 1000, breaks because start plus 1000 itself wraps to 704." width="900" loading="lazy">
  <figcaption>200 − 4,294,967,000 wraps around to 496, the real gap. Adding to the saved time instead wraps the wrong number.</figcaption>
</figure>

The test that looks equivalent, `if (now >= previousMillis + interval)`, fails here. With `previousMillis` at 4,294,967,000, the sum `previousMillis + 1000` wraps to 704, and `now`, still above four billion, is already bigger than 704. The test passes at once, long before a second has passed. Keep the subtraction.

### How Precise Is millis()?

On a 16 MHz AVR chip such as the Uno's ATmega328P, the reference explains, `millis()` counts in steps of 1.024 ms and corrects itself by sometimes adding 2 instead of 1, so some values are skipped. For a blink or a timeout, that doesn't matter. For short intervals, use `micros()`: microseconds since the sketch started, in steps of 4 µs on a 16 MHz board. It wraps much sooner, after 2³² µs ≈ 71.6 minutes, and the same subtraction handles it.

## Idea Three: Some Events Can't Wait for loop()

Checking `millis()` works as long as `loop()` comes round faster than anything it needs to notice. Some inputs are quicker than that. Arduino's reference gives examples: the pulses from a rotary encoder, a sound sensor catching a click, a slot sensor catching a coin as it drops. A pulse that starts and ends between two passes of `loop()` is missed, however short `loop()` is.

An **interrupt** solves this in hardware. You tell the microcontroller to watch a pin, and when the pin changes, it stops whatever it's doing, runs a function you named, and goes back to exactly where it was. That function is an **interrupt service routine** (ISR).

<figure>
  <img src="/images/electronics/millis_and_interrupts/isr.svg" alt="A timeline. loop runs; pin 2 falls from high to low; at that moment the processor leaves loop, runs a short interrupt service routine that adds one to a count, and returns, and loop resumes at the line where it stopped. A note says that inside the ISR millis doesn't advance and delay doesn't work." width="900" loading="lazy">
  <figcaption>The pin's edge, not loop(), decides when the ISR runs.</figcaption>
</figure>

On an Uno (Rev3, and the R4 Minima and WiFi), only **pins 2 and 3** can trigger an interrupt this way. `attachInterrupt()` takes three things: the interrupt for the pin, written `digitalPinToInterrupt(pin)`; the ISR; and the mode, which says what change triggers it:

- **RISING** — the pin goes from LOW to HIGH
- **FALLING** — the pin goes from HIGH to LOW
- **CHANGE** — either
- **LOW** — whenever the pin is LOW

This sketch counts presses of a button on pin 2 in an ISR, and prints the total once a second using `millis()`:

```cpp title="Counting presses with an interrupt"
const byte buttonPin = 2;
volatile unsigned long presses = 0;   // (1)
unsigned long lastReport = 0;

void countPress() {   // (2)
  presses++;
}

void setup() {
  Serial.begin(9600);
  pinMode(buttonPin, INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(buttonPin), countPress, FALLING);   // (3)
}

void loop() {
  if (millis() - lastReport >= 1000) {
    lastReport += 1000;   // (4)
    noInterrupts();       // (5)
    unsigned long copy = presses;
    interrupts();
    Serial.println(copy);
  }
}
```

1. **`volatile`** tells the compiler the value can change at any moment, outside the normal flow of the code, so it must read it from memory every time rather than reuse a copy it already loaded. Any variable an ISR changes should be `volatile`, per the reference.
2. An ISR takes no parameters and returns nothing. Keep it as short as possible: here it does one thing.
3. Pressing the button pulls pin 2 from HIGH to LOW, so FALLING catches the press itself.
4. Adding the interval, rather than setting `lastReport` to the current time, keeps reports exactly a second apart even when a pass through `loop()` runs late.
5. The Uno's ATmega328P is an 8-bit microcontroller: it handles 8 bits at a time, so reading a 32-bit `unsigned long` takes four steps, and the reference warns that an interrupt landing between them can produce a corrupted value. Switching interrupts off for the copy, then straight back on, makes the read safe.

### What an ISR Can't Do

The reference lists the limits. Inside an ISR, `millis()` doesn't advance, because it relies on an interrupt of its own, and only one ISR runs at a time. `delay()` needs that same interrupt, so it doesn't work there. Serial data arriving during the ISR may be lost. The pattern that follows from all three: the ISR records that something happened, in a `volatile` variable, and `loop()` does the slow work like printing.

## Where You Might Have Seen This

Arduino's reference names the jobs interrupts suit: reading a rotary encoder, so that no pulse is missed however busy the sketch is, and catching brief events like a click on a sound sensor or a coin passing through a photo-interrupter. The millis() pattern, meanwhile, is how the Debounce example in [Pull-up and Pull-down Resistors](/electronics/pull_resistors/#a-steady-pin-can-still-bounce) times its 50 ms: it saves the time of the last change and compares, rather than waiting.

## Safety: A Stop That Waits Isn't a Stop

A sketch built on `delay()` reads its inputs only between waits. If one of those inputs is a stop button for a motor, a heater or a [relay](/electronics/relays/), the button only works once the current wait is over. Non-blocking code shortens that gap, but software of any kind is the wrong place for an emergency stop: anything that can hurt someone or start a fire needs a stop that cuts its power directly, in hardware, so that it works even when the sketch has crashed.

## Practice

Four questions on waiting, the wrap and interrupts.

::::question[1. How Long Can a Press Hide?]{collapsed}
A sketch checks a button at the top of `loop()`, then calls `delay(2000)`. What's the longest press it can miss completely?

:::tip[Solution]{collapsed}
**Almost 2 seconds.** If the press starts right after the check and ends before the delay finishes, the next check sees nothing. Any press shorter than the time left in the current delay can be missed.
:::
::::

::::question[2. Two Rates at Once]{collapsed}
Extend the millis() sketch to blink a second LED on pin 4 every 350 ms, alongside the one on pin 3. What do you add?

:::tip[Solution]{collapsed}
A second saved time, interval and state, and a second test:

```cpp
unsigned long previous4 = 0;
const unsigned long interval4 = 350;
int led4 = LOW;
// in setup(): pinMode(4, OUTPUT);
// in loop(), after the first if:
if (now - previous4 >= interval4) {
  previous4 = now;
  led4 = (led4 == LOW) ? HIGH : LOW;
  digitalWrite(4, led4);
}
```

The two tests never wait on each other, so each LED keeps its own rate.
:::
::::

::::question[3. Across the Wrap]{collapsed}
`previousMillis` is 4,294,966,800 and `millis()` has wrapped round to 704. With `interval` at 1000, does `now - previousMillis >= interval` fire?

:::tip[Solution]{collapsed}
**Yes.** Unsigned subtraction wraps: from 4,294,966,800 to the wrap at 4,294,967,296 is **496**, and from the wrap to 704 is **704** more, so the difference is **1,200**. That's at least 1000, so it fires, 200 ms late only because nothing checked sooner.
:::
::::

::::question[4. One Press, Three Counts]{collapsed}
With the interrupt sketch running, one press of the button sometimes adds 2 or 3 to the count. Why, and why didn't the millis() sketch show this?

:::tip[Solution]{collapsed}
**Contact bounce.** As [Pull-up and Pull-down Resistors](/electronics/pull_resistors/#a-steady-pin-can-still-bounce) explains, a button's contacts bounce for a moment as they close, so the pin falls several times. The interrupt catches every fall. The millis() sketch only drives an LED from the pin's current level, and a few milliseconds of flicker on an LED is too quick to see. The fix is debouncing: ignore further edges for a short time after the first.
:::
::::

## Quick Recap

:::recap
- **delay() stops everything**
  No input is read, no code runs. Interrupts and PWM carry on underneath.
- **millis()**
  Milliseconds since the sketch started, as an `unsigned long`. Save a time; act when `now - saved >= interval`.
- **One saved time per task**
  Each task keeps its own time and interval, so none waits for another.
- **unsigned long, not int**
  An Uno `int` tops out at 32,767: 32.8 seconds of `millis()`.
- **The 49.7-day wrap**
  2³² ms. Subtraction survives it; `now >= saved + interval` doesn't.
- **micros()**
  Microseconds, in 4 µs steps on a 16 MHz board; wraps after about 71.6 minutes.
- **Interrupts**
  `attachInterrupt()` with `digitalPinToInterrupt(pin)`, the ISR and a mode; pins 2 and 3 on an Uno. RISING, FALLING, CHANGE, LOW.
- **ISR rules**
  Short; no `delay()`; `millis()` frozen. Shared variables `volatile`; copy multi-byte ones with interrupts off.
:::

::flashcards

## What's Next

So far every output has been on or off. **[PWM and Servos](/electronics/pwm_and_servos/)** opens the Motion topic with outputs in between: an LED at any brightness, a fan at any speed, and a servo at any angle.

## Further Reading

**Arduino Reference**

- [millis()](https://docs.arduino.cc/language-reference/en/functions/time/millis/) — the return type, the wrap, and the 1.024 ms step
- [delay()](https://docs.arduino.cc/language-reference/en/functions/time/delay/) — what stops and what carries on
- [micros()](https://docs.arduino.cc/language-reference/en/functions/time/micros/) — resolution by board
- [attachInterrupt()](https://docs.arduino.cc/language-reference/en/functions/external-interrupts/attachInterrupt/) — interrupt pins by board, the modes, and the ISR rules
- [volatile](https://docs.arduino.cc/language-reference/en/variables/variable-scope-qualifiers/volatile/) — why, and reading multi-byte values safely

**Examples and Notes**

- [Blink Without Delay](https://docs.arduino.cc/built-in-examples/digital/BlinkWithoutDelay/) — Arduino's original example of the millis() pattern
- [Nick Gammon: Interrupts](https://gammon.com.au/interrupts) — a long, careful look at interrupts on the Uno's processor, linked from Arduino's reference

**Related Articles**

- [Pull-up and Pull-down Resistors](/electronics/pull_resistors/) — `INPUT_PULLUP` and debouncing
- [Blink an LED](/electronics/blink_an_led/) — the `delay()` sketch this one replaces
- [Serial Communication](/electronics/serial_communication/) — what `Serial.println()` sends, and the RX pin
