"""Flashcards for millis_and_interrupts.md (millis() and Interrupts).

Cards from Arduino's language reference: delay(), millis(), micros(), int, attachInterrupt() and volatile, and
the Blink Without Delay example. The wrap figure is 2^32 ms / 86,400,000 ms a day.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="millis_and_interrupts",
    title="millis() and Interrupts",
    topic="Microcontrollers",
    summary="Why delay() stops a sketch hearing anything, the millis() pattern, the 49.7-day wrap, and interrupts.",
    status="published",
)


def cards():
    yield Card("delay", "What does a sketch do while it's inside delay()?",
               "Nothing of its own: no inputs read, no code runs. Interrupts, PWM and incoming serial data carry on.")
    yield Card("millis", "What does millis() return, and as what type?",
               "Milliseconds since the sketch started, as an <b>unsigned long</b>.")
    yield Card("pattern", "The non-blocking timing test, written correctly?",
               "<code>if (now - previous &gt;= interval)</code>, then <code>previous = now</code>.")
    yield Card("int", "Why not store millis() in an int on an Uno?",
               "An Uno <code>int</code> is 16 bits, max <b>32,767</b>: millis() passes it after 32.8 s.")
    yield Card("wrap", "When does millis() wrap to 0?",
               "After 2<sup>32</sup> ms, about <b>49.7 days</b>.")
    yield Card("wrap-safe", "Why does <code>now - previous</code> survive the wrap but <code>now &gt;= previous + interval</code> not?",
               "Unsigned subtraction wraps the same way the counter does, giving the true gap; the sum itself wraps "
               "to a small number, so the test passes at once.")
    yield Card("micros", "micros(): resolution and wrap on a 16 MHz Uno?",
               "Steps of <b>4 µs</b>; wraps after about <b>71.6 minutes</b>.")
    yield Card("isr", "What is an interrupt service routine (ISR)?",
               "A function the processor runs the moment a watched pin changes, then returns to where it was.")
    yield Card("pins", "Which Uno pins can trigger attachInterrupt()?",
               "Pins <b>2 and 3</b>, via <code>digitalPinToInterrupt(pin)</code>.")
    yield Card("modes", "The four attachInterrupt() modes on an Uno?",
               "<b>RISING</b>, <b>FALLING</b>, <b>CHANGE</b>, <b>LOW</b>.")
    yield Card("isr-rules", "Inside an ISR, what happens to millis() and delay()?",
               "millis() <b>doesn't advance</b>; delay() <b>doesn't work</b>. Keep the ISR short.")
    yield Card("volatile", "Why mark an ISR's shared variable volatile, and how do you read a 4-byte one safely?",
               "So the compiler re-reads it from memory every time. Copy it with <code>noInterrupts()</code> ... "
               "<code>interrupts()</code> around the read, since the 8-bit chip reads it in pieces.")
