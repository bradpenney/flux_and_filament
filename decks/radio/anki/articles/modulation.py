"""Flashcards for docs/modulation.md.

Concept cards follow the article: what modulation is, sidebands, each mode's shape
and width, and what goes wrong. Problem cards are the article's calculations: AM
bandwidth (twice the highest audio), where an SSB tone lands (dial ± audio), and
Carson's rule for FM, 2 × (deviation + highest audio), all in exact whole hertz.

Learning cards in the site's words, never ISED bank questions.
"""

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="modulation",
    title="Modulation",
    topic="Radio Fundamentals",
    summary="CW, AM, SSB, and FM: how each changes the carrier, sidebands and bandwidth, and what overmodulation, overdeviation, and chirp sound like.",
    status="published",
)


def concept_cards():
    yield Card(
        "what",
        "What is modulation, and what does each mode change?",
        "Changing a carrier so it carries information. <b>CW</b> switches it on and off; <b>AM</b> and "
        "<b>SSB</b> vary its amplitude; <b>FM</b> varies its frequency.",
    )
    yield Card(
        "sidebands",
        "Where is the information in a modulated signal, and what sets its bandwidth?",
        "In the <b>sidebands</b> that modulation creates either side of the carrier. Their spread sets the "
        "bandwidth.",
    )
    yield Card(
        "order",
        "Put CW, SSB voice and FM voice in order from narrowest to widest.",
        "<b>CW</b> (a few hundred hertz), <b>SSB</b> (2–3 kHz), <b>FM</b> (about 16 kHz at 5 kHz deviation).",
    )
    yield Card(
        "ssb",
        "What does SSB leave out, and what does that cost?",
        "The <b>carrier and one sideband</b>, so it's narrow and efficient. It's rated in PEP, needs linear "
        "amplifiers, and must be tuned accurately or voices sound high or low.",
    )
    yield Card(
        "lsb-usb",
        "Where does the RF sit relative to the dial on LSB and on USB?",
        "<b>LSB</b> lies <b>below</b> the dial frequency (dial − audio); <b>USB</b> lies <b>above</b> it (dial + audio).",
    )
    yield Card(
        "fm",
        "What does FM do well, and what is the capture effect?",
        "<b>Clean audio from weak signals</b>: a good signal-to-noise ratio at low levels. With two FM signals "
        "on one frequency, the receiver <b>demodulates only the stronger</b> and suppresses the other, rather "
        "than mixing them as AM does.",
    )
    yield Card(
        "faults",
        "What causes overmodulation on AM/SSB, overdeviation on FM, and chirp on CW?",
        "<b>Too much microphone gain</b> or drive (splatter); <b>speaking too loudly</b> into an FM mic (loud, "
        "distorted, wide); a <b>supply voltage that sags</b> as the key loads it, pulling the oscillator.",
    )


def make_am(rng):
    audio = rng.choice((2_500, 3_000, 4_000, 5_000))
    bw = 2 * audio
    assert bw - audio == audio
    return (
        f"An AM signal's highest audio frequency is {audio / 1000:g} kHz. How wide is it?",
        f"A sideband {audio / 1000:g} kHz each side of the carrier: <b>{bw / 1000:g} kHz</b>.",
    )


def make_ssb(rng):
    dial = rng.choice((3_750_000, 7_100_000, 14_250_000, 21_300_000))
    tone = rng.choice((800, 1_000, 1_500, 2_000))
    side = "LSB" if dial < 10_000_000 else "USB"
    rf = dial - tone if side == "LSB" else dial + tone
    assert abs(rf - dial) == tone
    return (
        f"You're on {side} at {dial / 1000:,.0f} kHz and send a single {tone:,} Hz tone. Where is the RF?",
        f"{side} {'subtracts' if side == 'LSB' else 'adds'} the audio frequency: <b>{rf / 1000:,.1f} kHz</b>.",
    )


def make_carson(rng):
    dev = rng.choice((2_500, 5_000))
    audio = rng.choice((3_000, 3_500))
    bw = 2 * (dev + audio)
    assert bw == 2 * dev + 2 * audio
    return (
        f"About how wide is an FM signal with {dev / 1000:g} kHz deviation and audio up to {audio / 1000:g} kHz?",
        f"Carson's rule: 2 × (deviation + highest audio) = 2 × ({dev / 1000:g} + {audio / 1000:g}) = <b>{bw / 1000:g} kHz</b>.",
    )


# 7 concept cards + 3 problems = 10 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("am-width", 1, make_am), ("ssb-tone", 1, make_ssb), ("carson", 1, make_carson))


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
