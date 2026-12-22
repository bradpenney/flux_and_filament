"""Flashcards for vacuum_tubes.md (Vacuum Tubes).

Concept cards only: the article teaches how tubes work and where they survive, not a
calculation. They follow its two ideas (thermionic emission across a vacuum makes a
diode; a grid controls the stream, making an amplifier), then the electrodes, the
vacuum, multi-grid tubes, the FET comparison, why tubes are still made, and safety.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="vacuum_tubes",
    title="Vacuum Tubes",
    topic="Components",
    summary=(
        "Thermionic emission, the vacuum diode, the triode's grid and amplification factor, tetrodes and "
        "pentodes, how a tube compares with a FET, why tubes are still made, and their lethal voltages."
    ),
    status="published",
)


def cards():
    yield Card(
        "electrodes",
        "Name a triode's parts, from the inside out, and what each does.",
        "<b>Heater</b> (warms the cathode), <b>cathode</b> (emits electrons), <b>grid</b> (a mesh close to "
        "the cathode that controls them), <b>plate</b> or anode (the most positive, collects them), all in an "
        "evacuated <b>envelope</b>.",
    )
    yield Card(
        "thermionic",
        "What is thermionic emission?",
        "Electrons escaping a surface <b>heated</b> enough that some have the energy to leave, like steam from "
        "a pot. Edison noticed it in 1883. It's why a tube needs a heater and a warm-up.",
    )
    yield Card(
        "tube-diode",
        "Why does a two-electrode tube conduct only one way?",
        "Electrons cross only when the <b>plate is positive</b>; a negative plate repels them. The cold plate "
        "can't emit electrons of its own, so nothing can flow back. Fleming's 1904 valve.",
    )
    yield Card(
        "vacuum",
        "Why must a tube's envelope hold a vacuum?",
        "Air would <b>scatter</b> the electrons, the plate voltage would <b>ionize</b> the gas (early gassy tubes "
        "glowed blue past about 60 V), and the hot filament would <b>burn out</b>.",
    )
    yield Card(
        "grid",
        "How does a triode's grid control the plate current?",
        "Held <b>slightly negative</b>, close to the cathode, it repels some electrons and lets the rest through. "
        "More negative, less current; negative enough, <b>cut off</b>. De Forest's Audion, patented 1907.",
    )
    yield Card(
        "grid-current",
        "Which electrodes carry a triode's output current, and why does the grid draw almost none?",
        "The <b>cathode and the plate</b>. The grid is kept negative, so it repels electrons rather than "
        "collecting them: it steers the stream without being part of it.",
    )
    yield Card(
        "mu",
        "What is a tube's amplification factor, μ?",
        "How much more effective the grid is than the plate: <b>1 V on the grid</b> moves the plate current as "
        "much as <b>μ volts on the plate</b>. The 12AX7's is about 100.",
    )
    yield Card(
        "names",
        "What do diode, triode, tetrode and pentode count?",
        "<b>Electrodes</b>: cathode, plate and zero to three grids. Two, three, four, five. The screen grid "
        "(tetrode) and suppressor grid (pentode) refine the triode for higher frequencies.",
    )
    yield Card(
        "fet-cousin",
        "Which semiconductor behaves most like a triode, and why?",
        "A <b>field-effect transistor</b>, especially a JFET: both are <b>voltage-controlled</b> by an electrode "
        "that draws almost no current, and a more negative grid or gate pinches the current off. Cathode, grid, "
        "plate ↔ source, gate, drain.",
    )
    yield Card(
        "cost",
        "What does a tube cost that a transistor doesn't?",
        "<b>Heater power</b> before any signal (nearly 2 W for a 12AX7), <b>hundreds of volts</b>, a warm-up, a "
        "breakable envelope, and a <b>limited life</b> as the cathode loses emission.",
    )
    yield Card(
        "survivors",
        "Where are vacuum tubes still used?",
        "<b>High-power radio transmitters</b> and RF heating, <b>guitar and hi-fi amplifiers</b> (the 12AX7 is "
        "still made for them), the <b>magnetron</b> in every microwave oven, and restored old equipment.",
    )
    yield Card(
        "safety",
        "Why is unplugging tube equipment not enough to make it safe to open?",
        "Its plate supply runs at <b>hundreds of volts</b>, and the filter capacitors can <b>stay charged long "
        "after switch-off</b>. Don't open it unless trained to discharge and verify the supply.",
    )
