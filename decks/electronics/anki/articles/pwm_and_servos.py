"""Flashcards for pwm_and_servos.md (PWM and Servos).

Concept cards from Arduino's analogWrite() reference and Servo library docs, and Wikipedia's servo control
article: duty cycle and average, analogWrite's range, pins and frequencies, driving a fan through a MOSFET,
what's inside a servo, pulse width, the Servo library, and powering servos.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="pwm_and_servos",
    title="PWM and Servos",
    topic="Motion",
    summary="Duty cycle and analogWrite(), dimming an LED, a fan's speed through a transistor, and why a servo reads pulse width.",
    status="published",
)


def cards():
    yield Card("pwm", "What is PWM, and what does its duty cycle set?",
               "A pin <b>switched on and off quickly</b>. The duty cycle, the share of each cycle spent on, sets the "
               "<b>average</b> voltage: 25% of 5 V averages 1.25 V.")
    yield Card("range", "What range does analogWrite() take?",
               "<b>0 to 255</b>: 0 always off, 255 always on, 128 about half.")
    yield Card("pins", "On an Uno, which pins do PWM, and how fast?",
               "<b>3, 5, 6, 9, 10, 11</b> (marked ~). <b>490 Hz</b>, except pins 5 and 6 at <b>980 Hz</b>.")
    yield Card("period", "How long is one PWM cycle at 490 Hz?",
               "1 ÷ 490 ≈ <b>2.04 ms</b>.")
    yield Card("analog", "Does analogWrite() use the analog pins?",
               "<b>No.</b> It switches a digital PWM pin; it has nothing to do with A0–A5 or analogRead().")
    yield Card("fan", "How does PWM set a 12 V fan's speed from an Arduino?",
               "The pin drives a <b>MOSFET's gate</b>; the transistor switches the fan's own supply fully on and off, "
               "with a <b>flyback diode</b> across the fan.")
    yield Card("inside", "What's inside a hobby servo?",
               "A motor, <b>reduction gears</b>, and a <b>potentiometer</b> on the output shaft that measures its "
               "position for the control circuit.")
    yield Card("width", "What sets a servo's position?",
               "The <b>pulse width</b>, about 1 to 2 ms (1.5 ms neutral), sent about every 20 ms. Not the duty cycle.")
    yield Card("why-not", "Why can't analogWrite() drive a servo?",
               "Its cycle is only <b>2.04 ms</b>, so it can't make a 1 to 2 ms pulse once every 20 ms. Use the "
               "<b>Servo library</b>.")
    yield Card("library", "What does Servo.write(angle) send by default?",
               "A pulse from <b>544 µs</b> at 0° to <b>2,400 µs</b> at 180°. writeMicroseconds() sets the width "
               "directly.")
    yield Card("pins910", "What does the Servo library do to PWM on most boards?",
               "It disables analogWrite() on <b>pins 9 and 10</b>, whether or not a servo is on them.")
    yield Card("power", "When does a servo need its own power supply?",
               "For <b>more than one or two</b> servos. Connect the supply's ground to the Arduino's ground.")
