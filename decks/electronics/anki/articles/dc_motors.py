"""Flashcards for dc_motors.md (DC Motors and H-Bridges).

Concept cards from Wikipedia (Brushed DC electric motor, H-bridge), TI's DRV8833 datasheet and Pololu's
carrier page: the commutator, back-EMF, speed and torque, stall current, the H-bridge's states, shoot-through,
the DRV8833's logic table and PWM modes, and its current limits.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="dc_motors",
    title="DC Motors and H-Bridges",
    topic="Motion",
    summary="Back-EMF and stall current, the four switches that reverse a motor, brake and coast, and a DRV8833 driven with PWM.",
    status="published",
)


def cards():
    yield Card("commutator", "What does a brushed DC motor's commutator do?",
               "It <b>reverses the current</b> through the coil as it turns, so the coil keeps being pushed round.")
    yield Card("reverse", "How do you reverse a brushed DC motor?",
               "<b>Reverse the voltage</b> across it.")
    yield Card("backemf", "What is a motor's back-EMF?",
               "The voltage the <b>spinning motor generates</b>, opposing the supply. Faster spin, more back-EMF, less "
               "current.")
    yield Card("speed-torque", "What sets a DC motor's speed, and what sets its torque?",
               "Speed follows <b>voltage</b> (after the winding's resistance); torque follows <b>current</b>.")
    yield Card("stall", "Why does a stalled motor draw the most current?",
               "No spin, <b>no back-EMF</b>: only the winding's resistance limits it, current = V ÷ R.")
    yield Card("stall-calc", "A 6 V motor stalls at 800 mA. Its winding resistance?",
               "6 ÷ 0.8 = <b>7.5 Ω</b>.")
    yield Card("hbridge", "In an H-bridge with S1, S2 on the left and S3, S4 on the right, which pairs drive the motor?",
               "The <b>diagonals</b>: S1 + S4 one way, S3 + S2 the other.")
    yield Card("brake-coast", "Brake vs coast in an H-bridge?",
               "<b>Brake</b>: motor terminals joined (both low switches), a sudden stop. <b>Coast</b>: all open, it "
               "runs down by friction.")
    yield Card("shoot", "What is shoot-through?",
               "Both switches on <b>one side</b> closed: the supply shorted to ground.")
    yield Card("drv-table", "DRV8833 inputs: what do 1/0, 0/1, 1/1 and 0/0 do?",
               "<b>1/0</b> forward, <b>0/1</b> reverse, <b>1/1</b> brake, <b>0/0</b> coast.")
    yield Card("pwm-modes", "Two ways to PWM a DRV8833 forward?",
               "PWM on IN1, IN2 low: drive and <b>coast</b> (fast decay). IN1 high, PWM on IN2: drive and "
               "<b>brake</b> (slow decay), duty inverted.")
    yield Card("ratings", "DRV8833 carrier ratings?",
               "<b>2.7–10.8 V</b>, about <b>1.2 A</b> per motor continuous, 2 A peak; it overheats near 1.5 A without "
               "cooling.")
