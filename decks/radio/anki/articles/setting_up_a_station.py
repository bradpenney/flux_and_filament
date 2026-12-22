"""Flashcards for docs/setting_up_a_station.md.

Concept cards only: the HF chain and why each box sits where it does, and the
operator-end controls (microphones, speech processor, VOX and T/R switching, keyer,
noise blanker, DSP noise reduction). The article teaches no calculation.

Learning cards in the site's words, never ISED bank questions.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="setting_up_a_station",
    title="Setting Up a Station",
    topic="Station & Safety",
    summary="The HF chain from transceiver to antenna switch and dummy load, microphones and speech processors, VOX, keyers, and the receiver's noise tools.",
    status="published",
)


def cards():
    yield Card(
        "chain",
        "In what order does a typical HF station run, from radio to antenna?",
        "<b>Transceiver, low-pass filter, SWR meter, antenna tuner, antenna switch</b>, then an antenna or the dummy "
        "load. Each box has one job, and its place follows from it.",
    )
    yield Card(
        "lpf-place",
        "Where does the low-pass filter go, with and without an external amplifier, and why?",
        "<b>As close as possible to the transmitter's output</b>, or to the <b>amplifier's output</b> if there is one: it "
        "has to follow the last stage that can make harmonics, before they reach a cable that can radiate.",
    )
    yield Card(
        "swr-place",
        "Why does the SWR meter sit right after the low-pass filter, on the radio side of the tuner?",
        "So it reads <b>the match the tuner is making</b>, as the transmitter sees it. You adjust the tuner while "
        "watching it.",
    )
    yield Card(
        "tuner",
        "What does the antenna tuner let you do, and why does a solid-state rig need it retuned on a frequency change?",
        "Use an antenna <b>on a band it wasn't designed for</b>. The antenna's impedance changes with frequency, and a "
        "solid-state final <b>cuts its power</b> when the match is poor.",
    )
    yield Card(
        "dummy-load",
        "What is a dummy load, and what is it for?",
        "A non-inductive resistor, usually 50 Ω, that <b>turns RF into heat instead of radiating it</b>: for testing and "
        "setting up without putting a signal on the air.",
    )
    yield Card(
        "microphones",
        "How do dynamic and electret microphones work, and what do you set before using a new one?",
        "<b>Dynamic</b>: a diaphragm moves a coil in a magnet, built like a loudspeaker. <b>Electret</b>: a charged "
        "capacitor plate, needing a bias voltage. Set the <b>microphone gain</b> first, against the ALC meter.",
    )
    yield Card(
        "processor",
        "What does a speech processor change on a fully modulated SSB signal?",
        "The <b>average power</b>, not the peak: quiet syllables are lifted toward it, so the voice is <b>easier to "
        "understand</b>. Too much distorts and splatters.",
    )
    yield Card(
        "vox-tr",
        "What do T/R switching and VOX do?",
        "<b>T/R switching</b> lets one antenna serve both receive and transmit. <b>VOX</b> transmits automatically when "
        "you speak, and returns to receive when you stop.",
    )
    yield Card(
        "keyer",
        "How does an electronic keyer help you send good Morse?",
        "It <b>times the dits and dahs</b> and the spaces between them (a dah is three dits); you choose the letters "
        "and the speed.",
    )
    yield Card(
        "noise",
        "Which receiver noise tool suits an electric fence's ticking, and which suits steady hiss?",
        "<b>Noise blanker</b> for short, strong pulses: it blanks each one. <b>DSP noise reduction</b> for steady noise: "
        "it analyses noise and signal and partly removes the noise.",
    )
