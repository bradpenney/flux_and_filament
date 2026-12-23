"""Flashcards for stepper_motors.md (Stepper Motors).

Concept cards from Wikipedia's Stepper motor article and Pololu's A4988 carrier page: the full-step
sequence, 1.8 degrees, open loop, holding and detent torque, finding coil pairs, STEP and DIR, microstepping,
higher voltage with a current limit, VREF, torque against speed, lost steps, and the hot-plug warning.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="stepper_motors",
    title="Stepper Motors",
    topic="Motion",
    summary="Coils switched in turn, the A4988's STEP and DIR, microstepping, setting the current limit, and why steps get lost.",
    status="published",
)


def cards():
    yield Card("sequence", "What's the full-step driving pattern for a two-coil bipolar stepper?",
               "<b>A+, B+, A−, B−</b>, repeated. Reverse the order to reverse the direction.")
    yield Card("angle", "Step angle and steps per turn of the common hybrid stepper?",
               "<b>1.8°</b>, <b>200 steps</b> a turn.")
    yield Card("open", "How does a controller know where a stepper's shaft is?",
               "It <b>doesn't measure it</b>: it counts the steps it has sent. A lost step goes unnoticed until the "
               "machine homes.")
    yield Card("holding", "Holding torque vs detent torque?",
               "<b>Holding</b>: powered and stopped, the energized coil holds the rotor. <b>Detent</b>: unpowered, the "
               "magnets give a weaker, notchy hold.")
    yield Card("pairs", "How do you find a stepper's coil pairs with a multimeter?",
               "Resistance: two wires of the <b>same coil</b> read low; wires of <b>different coils</b> read open.")
    yield Card("stepdir", "What do STEP and DIR do on a driver like the A4988?",
               "Each <b>STEP</b> pulse moves one (micro)step; the <b>DIR</b> level sets which way.")
    yield Card("micro", "How does a driver microstep, and why bother?",
               "It <b>shares current between the coils</b> to hold positions between full steps: smoother motion "
               "and much less resonance. A4988: down to 1/16.")
    yield Card("micro-count", "A 1.8° motor at 1/16 microstepping: pulses per turn?",
               "200 × 16 = <b>3,200</b>.")
    yield Card("voltage", "Why run a stepper from more than its rated voltage?",
               "The coil's <b>inductance</b> resists changes in current; a higher voltage changes it faster, for more "
               "torque at speed. The driver <b>limits the current</b> so the coils don't overheat.")
    yield Card("vref", "Pololu A4988 carrier: VREF for a 1 A current limit?",
               "VREF = 8 × I × R<sub>CS</sub> = 8 × 1 × 0.068 Ω ≈ <b>0.54 V</b>.")
    yield Card("torque", "Why does a stepper lose torque as it speeds up?",
               "Each coil has <b>less time to reach full current</b>, and the spinning rotor's <b>back-EMF</b> opposes "
               "the drive.")
    yield Card("lost", "What happens when the load needs more torque than the motor has?",
               "The rotor <b>slips and steps are lost</b>; the controller keeps counting, so every position after is "
               "off.")
    yield Card("hotplug", "What does Pololu warn about connecting a stepper?",
               "Connecting or disconnecting it <b>while the driver is powered can destroy the driver</b>.")
