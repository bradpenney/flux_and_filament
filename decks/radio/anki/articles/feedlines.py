"""Flashcards for docs/feedlines.md.

Concept cards follow the article's two ideas (impedance from geometry; loss grows
with length and frequency) plus connectors and the balun. Problem cards: line loss
scaled by length from the article's Belden figures (dB per 30 m), with the power left
checked against 10^(−dB/10) a second way, and a physical length from the velocity
factor.

Learning cards in the site's words, never ISED bank questions.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, variants

ARTICLE = Article(
    slug="feedlines",
    title="Feedlines",
    topic="Antennas & Feedlines",
    summary="Coax and open-wire line, characteristic impedance from geometry, velocity factor, loss in dB per length, connectors, and baluns.",
    status="published",
)


def concept_cards():
    yield Card(
        "z0",
        "What sets a feedline's characteristic impedance, and does length change it?",
        "<b>Geometry</b>: for coax, the <b>ratio</b> of the conductor diameters and the dielectric; for open "
        "wire, the spacing and wire diameter. <b>Not length</b>: cut a 52 Ω line in half and both pieces are 52 Ω.",
    )
    yield Card(
        "vf",
        "What is velocity factor, and what sets it?",
        "The fraction of free-space speed a signal travels at in the cable, set mainly by the "
        "<b>dielectric</b>: about 1 ÷ √εᵣ, so <b>0.66</b> for solid polyethylene; foam is faster.",
    )
    yield Card(
        "loss",
        "How does feedline loss change with length and with frequency?",
        "It's in <b>dB per unit length</b>, so double the length doubles the loss in dB. It also <b>rises "
        "with frequency</b>: thin coax that's fine on HF is poor at UHF. Open wire is lowest on HF.",
    )
    yield Card(
        "coax-vs-open",
        "Why can coax run along a metal fence when open-wire line can't?",
        "Coax keeps its field <b>inside the shield</b>; open-wire line's field surrounds it, so nearby metal "
        "upsets it.",
    )
    yield Card(
        "connectors",
        "Where are PL-259, N, BNC and SMA connectors used?",
        "<b>PL-259</b> on HF rigs; <b>N</b> where moisture resistance matters; <b>BNC</b> for low power and "
        "test gear; <b>SMA</b> on handhelds.",
    )
    yield Card(
        "balun",
        "Why does a dipole fed with coax need a balun, and where does it go?",
        "The dipole is balanced and coax unbalanced, so without one a <b>common-mode current</b> runs on "
        "the outside of the shield and the feedline radiates. The balun goes <b>at the feed point</b>, "
        "between coax and antenna; a choke balun is coax wound through ferrite.",
    )


# Belden figures from the article: dB per 30 m (100 ft).
LOSS = {("RG-58", 10): F(11, 10), ("RG-213", 10): F(55, 100), ("RG-58", 100): F(38, 10),
        ("RG-213", 100): F(19, 10)}


def make_loss(rng):
    (cable, mhz), per30 = rng.choice(sorted(LOSS.items()))
    length = rng.choice((15, 45, 60))
    db = per30 * F(length, 30)
    left = 100 * 10 ** (-float(db) / 10)
    assert close(left, 100 / 10 ** (float(per30) * length / 300))
    return (
        f"{cable} loses {float(per30):g} dB per 30 m at {mhz} MHz. How much of 100 W is left after {length} m?",
        f"Loss scales with length: {float(per30):g} × {length} ÷ 30 = {float(db):g} dB, so about <b>{left:.0f} W</b> "
        f"reaches the far end.",
    )


def make_physical(rng):
    f = rng.choice((F(71, 10), F(142, 10), F(212, 10), F(146)))
    vf = F(66, 100)
    half = F(150) / f
    phys = half * vf
    assert close(float(phys / vf * f), 150)
    return (
        f"How long is an electrical half-wavelength at {float(f):g} MHz in coax with a velocity factor of 0.66?",
        f"Free-space half wave = 150 ÷ {float(f):g} = {float(half):.3g} m; × 0.66 = <b>{float(phys):.3g} m</b> of cable.",
    )


# 6 concept cards + 2 problems = 8 cards. Variant counts may only rise after a deck ships.
PROBLEMS = (("loss", 1, make_loss), ("physical-length", 1, make_physical))


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
