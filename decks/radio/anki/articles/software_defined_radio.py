"""Flashcards for radio/software_defined_radio.md.

Concept cards only, from rtl-sdr.com's About RTL-SDR and Wikipedia (I/Q, waterfall plot): what makes a
radio software-defined, I/Q, sample rate and bandwidth, bits and dynamic range, the waterfall, the RTL-SDR,
and section 9(2).
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="software_defined_radio",
    title="Software-Defined Radio",
    topic="Digital Modes & SDR",
    summary="Tuning and sampling a slice of spectrum, I/Q, sample rate and bits, the waterfall, and an RTL-SDR as a first receiver.",
    status="published",
)


def cards():
    yield Card("sdr", "What makes a radio <i>software-defined</i>?",
               "The hardware only <b>tunes a slice and samples it</b>; filtering, demodulation and display are done in "
               "<b>software</b>.")
    yield Card("front", "Which part of a superheterodyne does an SDR keep in hardware?",
               "The <b>front end</b>: the tuner amplifies and mixes a slice down. Everything after the ADC is a program.")
    yield Card("iq", "What are I/Q samples, and what do they add?",
               "Paired readings a <b>quarter-cycle apart</b> (in-phase and quadrature). They carry <b>phase</b> as well "
               "as strength, so signals above and below the tuned frequency can be told apart.")
    yield Card("bandwidth", "With I/Q sampling, how wide a slice does a sample rate show?",
               "<b>As wide as the sample rate</b>, centred on the tuned frequency: 2.4 MS/s shows 2.4 MHz, 1.2 MHz "
               "either side.")
    yield Card("rate", "The RTL-SDR's sample-rate limits?",
               "<b>3.2 MS/s</b> maximum, but it drops samples; <b>2.56 MS/s</b> is the highest without. Dropped samples "
               "spoil decoding.")
    yield Card("bits", "What does the RTL-SDR's 8-bit ADC limit?",
               "<b>Dynamic range</b> (256 steps, about 7 effective bits): a strong signal in the slice can bury a weak "
               "one. 12-bit SDRs do better.")
    yield Card("waterfall", "How does a waterfall display show a band?",
               "Frequency across, <b>time scrolling down</b>, strength as brightness or colour. The spectrum above it "
               "shows only now.")
    yield Card("shapes", "On a waterfall, how do packet bursts and a voice conversation look different?",
               "Packets: <b>short dots</b>. A conversation on a repeater: <b>bars</b> as long as each transmission.")
    yield Card("rtlsdr", "What is an RTL-SDR, and what range do the common tuners cover?",
               "A former digital-TV USB dongle (RTL2832U chip) used as a receiver, about US$30. R820T/R860/R828D: "
               "<b>24 to 1,766 MHz</b>. It <b>can't transmit</b>.")
    yield Card("hf", "Can a standard RTL-SDR receive the HF bands?",
               "Not on its own: the common tuners start at <b>24 MHz</b>. HF needs added hardware (RTL-SDR Blog V3/V4) "
               "or an upconverter.")
    yield Card("law", "In Canada, what does section 9(2) of the Radiocommunication Act restrict for a listener?",
               "Listening needs no certificate, but <b>intercepting and divulging or making use of</b> a radiocommunication "
               "without permission is an offence. Broadcasting is exempt.")
