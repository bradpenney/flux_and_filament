"""Flashcards for radio/digital_modes.md.

Concept cards only: digital as agreed values, sound-card modes through SSB, the widths of RTTY, PSK31 and
FT8 (Wikipedia; WSJT-X User Guide 18.2.3), clean audio and splatter, packet radio, digipeaters and ARQ.

Learning cards in the site's words, never ISED bank questions.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="digital_modes",
    title="Digital Modes",
    topic="Digital Modes & SDR",
    summary="Digital as agreed values, sound-card modes through SSB, RTTY, PSK31 and FT8 widths, splatter, packet radio, digipeaters and ARQ.",
    status="published",
)


def cards():
    yield Card(
        "digital",
        "What makes data <i>digital</i>, as opposed to analog?",
        "It's encoded as <b>discrete, pre-agreed values</b>. Analog is a quantity that can take any value. Any analog "
        "information, voice and pictures included, can be sampled into digital data.",
    )
    yield Card(
        "soundcard",
        "How does a sound-card digital mode get on the air, and what sets its RF width?",
        "A computer makes <b>audio tones</b>, fed into an SSB transceiver on <b>USB</b>. SSB moves the audio up "
        "beside the dial frequency, so the RF signal is <b>as wide as the audio</b>.",
    )
    yield Card(
        "rtty",
        "RTTY: how is it sent, and how far from a contact in progress should you set up?",
        "Two tones, mark and space, typically <b>170 Hz apart</b>, needing about 250 Hz of receiver. Leave "
        "<b>250 to 500 Hz</b> centre to centre.",
    )
    yield Card(
        "psk31",
        "PSK31: what is it, and how closely can its signals be packed?",
        "Keyboard chat at about typing speed, sent by <b>reversing the phase</b> of one tone at 31.25 baud. Signals can "
        "sit <b>under 100 Hz apart</b>: at least twenty in one voice channel.",
    )
    yield Card(
        "ft8-width",
        "Why can dozens of FT8 contacts run in the space of one SSB voice signal?",
        "An FT8 signal is only <b>50 Hz</b> wide (8 tones at 6.25 baud). A 2,500 Hz passband holds about fifty side by side.",
    )
    yield Card(
        "ft8-weak",
        "Of FT8, PSK31, RTTY and CW, which copies the weakest signals, and why?",
        "<b>FT8</b>, down to about 20 dB below the noise in 2,500 Hz. It's slow (12.64 s for a 77-bit message) and "
        "carries strong <b>forward error correction</b>.",
    )
    yield Card(
        "ft8-time",
        "Why does an FT8 station's clock matter?",
        "Everyone transmits in fixed <b>15-second periods</b>; a clock off by more than a second or two stops decoding.",
    )
    yield Card(
        "audio",
        "How should the transmit audio be set for a sound-card mode?",
        "<b>Below the level where ALC starts acting</b>, with speech compression and processing off. The transmitter "
        "must stay linear.",
    )
    yield Card(
        "splatter",
        "What does too much sound-card audio cause, and how do you check for it?",
        "<b>Splatter</b>: out-of-channel emissions onto nearby stations. Ask a local station to confirm your signal is "
        "<b>free of splatter</b>; decoding fine proves only that it's readable.",
    )
    yield Card(
        "digipeater",
        "What does a digipeater retransmit?",
        "Only the packets <b>marked for it</b>: an AX.25 packet's address field lists the digipeaters to pass through, "
        "and each one notes that it has repeated it.",
    )
    yield Card(
        "network",
        "What is a <i>network</i> in packet radio?",
        "Packet stations connected through digipeaters and nodes so data can travel <b>farther than any one station "
        "reaches</b>.",
    )
    yield Card(
        "arq",
        "What is ARQ, and why does the exam count it as error correction?",
        "<b>Automatic repeat request</b>: an unacknowledged packet is <b>sent again</b> after a timeout. The check "
        "detects the error; resending corrects it.",
    )
    yield Card(
        "emergency",
        "What feature makes packet radio useful for emergency traffic?",
        "<b>Reliable messaging</b>: every message is either acknowledged or reported as failed, never silently lost.",
    )
