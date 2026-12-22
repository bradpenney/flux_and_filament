"""Flashcards for docs/curing_interference.md.

Concept cards follow the article's order: filters named for what they pass, the
source-side fixes, the victim-side fix for each mechanism, and the order of working a
complaint through. The one calculation the article teaches is the open quarter-wave
stub, (300 ÷ f) ÷ 4 × velocity factor, computed exactly with fractions and checked
against 75 ÷ f.

Learning cards in the site's words, never ISED bank questions.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, variants

ARTICLE = Article(
    slug="curing_interference",
    title="Curing Interference",
    topic="Station & Safety",
    summary=(
        "Low-pass, high-pass, band-pass, and notch filters, ferrite chokes, the quarter-wave stub, "
        "and working a complaint through with a neighbour and ISED."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "named-for-pass",
        "How are filters named, and what does a low-pass filter stop?",
        "For what they <b>let through</b>. A low-pass filter passes frequencies below its cutoff and "
        "stops the <b>high</b> ones; a high-pass does the reverse.",
    )
    yield Card(
        "band-pass-notch",
        "What do band-pass, band-reject and notch filters do?",
        "<b>Band-pass</b> passes one range and attenuates above and below it. <b>Band-reject</b> stops "
        "one range and passes the rest. A <b>notch</b> is a very narrow band-reject: ideally it removes "
        "one frequency and passes all others.",
    )
    yield Card(
        "lc-layout",
        "Why does a series inductor with shunt capacitors make a low-pass filter?",
        "An inductor's reactance rises with frequency and a capacitor's falls, so high frequencies are "
        "<b>blocked in line and shorted to ground</b>. Swap every L for a C and the same layout is a "
        "high-pass filter.",
    )
    yield Card(
        "impedance",
        "Why must a filter match the impedance of the line it's inserted in?",
        "To avoid <b>reflections</b>. A mismatched filter reflects power and neither filters as designed "
        "nor passes the wanted signal cleanly: 50 Ω for amateur coax, 75 Ω for TV.",
    )
    yield Card(
        "lpf-placement",
        "Where does a transmitter's low-pass filter go, and what does it cure?",
        "In the <b>50 Ω line directly after the transmitter</b>, before any tuner. With its cutoff just "
        "above 30 MHz it passes every HF band and attenuates the VHF <b>harmonics</b>, and only "
        "harmonics: overload comes from your fundamental, which it passes.",
    )
    yield Card(
        "ferrite",
        "How does a ferrite on a cable stop RF without stopping the signal in it?",
        "The wanted signal is <b>differential</b>: out on one wire, back on the other, so its fields "
        "cancel in the core. Picked-up RF is <b>common mode</b>, the same way on every wire, so its "
        "fields add and meet a high impedance. More turns, more choking.",
    )
    yield Card(
        "ac-line",
        "What kind of filter is an AC line filter?",
        "A <b>low-pass</b> filter: it passes 60 Hz power and stops RF in both directions.",
    )
    yield Card(
        "receiver-filters",
        "Which filter suits each receiver problem: other services on nearby bands, several bands at one site, one strong signal very close, VHF leaking into a cheap SDR's HF reception?",
        "<b>Band-pass</b> for the amateur band; <b>band-pass</b> per receiver's band; <b>notch</b>; "
        "<b>low-pass</b>.",
    )
    yield Card(
        "audio-fixes",
        "What cures audio rectification in a stereo, and why does each work?",
        "<b>Ferrite cores</b> with the leads wound through, <b>shorter leads</b> (cut, not coiled), and "
        "shielded cable or an audio filter. Each stops the leads acting as antennas.",
    )
    yield Card(
        "phone-filter",
        "Where does a telephone RFI filter go, and why there?",
        "<b>At the telephone itself</b>: the cord between the line's entry point and the phone is an "
        "antenna, so the filter has to come after the last wire that could pick up RF.",
    )
    yield Card(
        "never-open",
        "Who installs the filters on a neighbour's equipment?",
        "<b>The owner</b>, or a technician they choose. Never open someone else's equipment: plug-in "
        "filters and clip-on ferrites exist so nobody has to.",
    )
    yield Card(
        "order",
        "In what order should an interference complaint be worked through?",
        "<b>Your own home first</b>, then make your station clean (low-pass filter, covers, ferrites, a "
        "log), then <b>listen and test together</b>, then filters at their end. ISED comes last, for "
        "harmful interference; EMCAB-2 decides responsibility.",
    )


# ------------------------------------------------------------------ problem maker

def make_stub(rng):
    f = rng.choice((F(71, 10), F(142, 10), F(212, 10), F(284, 10)))  # MHz
    vf = F(66, 100)
    quarter = F(300) / f / 4
    length = quarter * vf
    assert close(float(length), float(F(75) / f * vf))  # second check: λ/4 = 75 ÷ f
    return (
        f"How long an open quarter-wave stub of solid-polyethylene coax (velocity factor 0.66) notches {float(f):g} MHz?",
        f"λ = 300 ÷ {float(f):g} = {float(F(300) / f):.2f} m; a quarter is {float(quarter):.3f} m; "
        f"× 0.66 = <b>{float(length):.2f} m</b>. Cut a little long and trim with an analyzer.",
    )


# 12 concept cards + 1 problem = 13 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("stub", 1, make_stub),)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
