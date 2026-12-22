"""Flashcards for docs/sun_and_propagation.md.

Concept cards only: the article teaches the solar cycle, the solar-flux index,
sudden ionospheric disturbances, geomagnetic storms and the K and A indices, and the
unusual modes, with no calculation a reader is asked to do.

Learning cards in the site's words, never ISED bank questions.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="sun_and_propagation",
    title="The Sun and Propagation",
    topic="Propagation",
    summary="The 11-year cycle and solar flux, sudden ionospheric disturbances, geomagnetic storms and the K and A indices, and sporadic E, aurora, and meteor scatter.",
    status="published",
)


def cards():
    yield Card(
        "sunspots",
        "What do more sunspots do to HF conditions?",
        "<b>More ionization</b> and a higher MUF: at the top of the cycle, frequencies up to 40 MHz and above "
        "open for long distance.",
    )
    yield Card(
        "cycle",
        "How long is the solar cycle, and what does it drive?",
        "About <b>11 years</b> from minimum to minimum: the major cause of year-to-year changes in HF "
        "propagation.",
    )
    yield Card(
        "flux",
        "What is the solar-flux index, and where is it measured?",
        "The sun's radio output measured at one frequency, <b>10.7 cm (2,800 MHz)</b>, at "
        "<b>Penticton, B.C.</b> It tracks the sunspot number closely.",
    )
    yield Card(
        "sid",
        "What is a sudden ionospheric disturbance, and what should you try during one?",
        "A flare's X-rays, arriving in about 8 minutes, charge up the <b>D region on the sunlit side</b>, "
        "absorbing HF hardest at the low end. <b>Try a higher band.</b>",
    )
    yield Card(
        "storm",
        "What causes a geomagnetic storm, and where does it hurt HF most?",
        "A <b>coronal mass ejection</b> (or a fast solar-wind stream) hitting Earth's field, arriving 15 hours "
        "to days after it leaves. HF suffers most at <b>auroral latitudes</b>, over much of Canada.",
    )
    yield Card(
        "pca",
        "What is polar cap absorption?",
        "Energetic protons, steered down near the magnetic poles, ionize the lowest ionosphere and "
        "<b>absorb HF in polar regions</b> for days to weeks.",
    )
    yield Card(
        "k-a",
        "What do the K and A indices measure?",
        "<b>K</b>: disturbance of Earth's field over three hours, 0–9; 5 or more is a storm. <b>A</b>: the same "
        "activity on a linear scale; Ap is the daily mean.",
    )
    yield Card(
        "sporadic-e",
        "What is sporadic E, and which band shows it most?",
        "Dense patches of ionization at E-region height that return VHF signals; most often on <b>6 m</b>.",
    )
    yield Card(
        "aurora",
        "How do you work auroral propagation from the northern hemisphere?",
        "Point a directional antenna <b>north</b> and use <b>CW</b>: the moving aurora distorts everything, and "
        "CW stays readable.",
    )
    yield Card(
        "meteor",
        "Where is meteor scatter most effective, and what makes it work?",
        "<b>30–100 MHz, 6 m</b> especially: brief trails of ionization left by meteors reflect VHF signals.",
    )
