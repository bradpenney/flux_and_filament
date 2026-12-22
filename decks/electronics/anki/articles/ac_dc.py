"""Flashcards for ac_dc.md (AC vs DC).

Concept cards follow the article's two ideas (alternating current reverses, with a
frequency and a sine shape from the generator; RMS gives AC one honest number), then
why the grid is AC, phase in a resistor and other waveforms. Problem cards are
generated: peak from RMS, RMS from peak for a sine, and the period of a frequency.
Values are computed in floating point (√2 is irrational) and checked by converting back.
"""

import math
from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, sig, variants

ARTICLE = Article(
    slug="ac_dc",
    title="AC vs DC",
    topic="Circuit Foundations",
    summary=(
        "Direct and alternating current, frequency and period, the generator's sine wave, why the "
        "grid is AC, and RMS: why a 120 V outlet peaks near 170 V."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "ac",
        "What is the difference between DC and AC?",
        "<b>DC</b> flows one way with a fixed polarity, like a battery's. <b>AC</b> reverses direction "
        "at a regular rate: its voltage rises to a peak, falls through zero, reverses, and returns.",
    )
    yield Card(
        "hertz",
        "What is a hertz, and how are frequency and period related?",
        "<b>One cycle per second.</b> Period is the time one cycle takes: <b>period = 1 ÷ frequency</b>. "
        "Canadian mains is 60 Hz, a period of about 16.7 ms.",
    )
    yield Card(
        "zero-crossings",
        "How many times a second does 60 Hz mains pass through zero volts?",
        "<b>120.</b> Each cycle crosses zero twice, once on the way down and once on the way back up.",
    )
    yield Card(
        "generator",
        "Why is mains power a sine wave?",
        "It's what a <b>generator</b> makes. A loop turning in a magnetic field cuts no field lines at "
        "0° and the most at 90°, so its voltage follows the <b>sine of its angle</b>: one turn, one cycle.",
    )
    yield Card(
        "why-ac",
        "Why does the grid use AC?",
        "Long lines waste far less power at high voltage, and a <b>transformer</b> steps voltage up "
        "and down efficiently, but only works with a current that keeps changing. (Some very long "
        "lines now carry high-voltage DC.)",
    )
    yield Card(
        "rms",
        "What is an RMS voltage?",
        "The <b>steady DC voltage that would heat a resistor just as much</b>: the square root of the "
        "mean of the squared voltage. For a sine wave, RMS = peak ÷ √2 ≈ <b>0.707 × peak</b>.",
    )
    yield Card(
        "120-170",
        "A Canadian outlet is called 120 V. What does it actually peak at?",
        "<b>About 170 V</b> (120 × 1.414), and about 340 V from peak to peak. The 120 is the RMS "
        "value; AC voltages are quoted as RMS unless labelled otherwise, and mains parts must be "
        "rated for the peak.",
    )
    yield Card(
        "in-phase",
        "In a resistor on AC, how do voltage and current line up?",
        "They're <b>in phase</b>: they rise, peak and cross zero together, because Ohm's Law holds "
        "moment by moment. With RMS values the usual formulas carry straight over.",
    )
    yield Card(
        "waveforms",
        "What is the RMS of a square wave, and of a triangle wave, in terms of the peak?",
        "A square wave sits at its peak the whole time, so <b>RMS = peak</b>. A triangle wave's RMS "
        "is about <b>0.577 × peak</b>. A sine's is 0.707 × peak.",
    )
    yield Card(
        "true-rms",
        "What does a true-RMS multimeter do that an ordinary one doesn't?",
        "An ordinary meter often <b>calculates RMS by assuming a sine wave</b>. A true-RMS meter "
        "measures it properly for <b>any waveform</b>.",
    )


# ------------------------------------------------------------------ problem makers

ROOT2 = math.sqrt(2)


def make_peak(rng):
    rms = rng.choice((12, 24, 120, 230, 240))
    peak = rms * ROOT2
    assert close(peak / ROOT2, rms)
    return (
        f"An AC sine wave is {rms} V RMS. What is its peak voltage?",
        f"V<sub>peak</sub> = V<sub>RMS</sub> × √2 ≈ {rms} × 1.414 ≈ <b>{sig(peak)} V</b>",
    )


def make_rms(rng):
    peak = rng.choice((5, 10, 15, 20, 50, 170))
    rms = peak / ROOT2
    assert close(rms * ROOT2, peak)
    return (
        f"A sine wave peaks at {peak} V. What is its RMS voltage? What would it be for a square wave "
        f"with the same peak?",
        f"Sine: V<sub>RMS</sub> = V<sub>peak</sub> ÷ √2 ≈ {peak} × 0.707 ≈ <b>{sig(rms)} V</b>. "
        f"Square: <b>{peak} V</b>, because it spends all its time at its peak.",
    )


def make_period(rng):
    hz, label = rng.choice(((50, "50 Hz"), (60, "60 Hz"), (1000, "1 kHz"), (440, "440 Hz"),
                            (7_040_000, "7.040 MHz"), (14_200_000, "14.2 MHz")))
    t = F(1, hz)
    assert close(t * hz, 1)
    eq = "=" if F(sig(t)) == t else "≈"  # exact periods (20 ms, 1 ms) take "="
    return (
        f"What is the period of a {label} signal?",
        f"Period = 1 ÷ frequency = 1 ÷ {label} {eq} <b>{si(t, 's')}</b>",
    )


# 10 concept cards + 3 problems = 13 cards.
PROBLEMS = (
    ("peak-from-rms", 1, make_peak),
    ("rms-from-peak", 1, make_rms),
    ("period", 1, make_period),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
