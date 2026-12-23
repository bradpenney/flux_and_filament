"""Flashcards for router_bits.md (Materials and Cutting).

Concept cards: flutes, shank and collet, the three spirals and how to choose, flute count, the three tips,
stick-out and diameter, holding a bit, rated speed. Problem cards are generated: a V-bit's groove width
from its angle and depth, and how much further a bit bends when stick-out or diameter changes.
"""

import math
from fractions import Fraction

from exploring_toolkit.anki import Article, Card, variants

ARTICLE = Article(
    slug="router_bits",
    title="Router Bits",
    topic="Materials and Cutting",
    summary=(
        "Upcut, downcut and compression spirals and which face each keeps clean, flat, ball and V tips, a V-bit's "
        "width from its depth, and why stick-out and diameter decide how far a bit bends."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "flute",
        "What is a flute on a router bit?",
        "One <b>helical groove</b> up the bit, with a <b>cutting edge</b> along it. The edge cuts; the groove carries "
        "the chips away. More flutes means more edges per revolution and less room for chips in each.",
    )
    yield Card(
        "collet",
        "What is a collet, and what has to match it?",
        "The <b>slotted sleeve</b> in the router's nose that squeezes the bit's shank when its nut is tightened. The "
        "<b>shank diameter must match the collet</b>: a 1/8-inch bit needs a 1/8-inch collet.",
    )
    yield Card(
        "upcut",
        "What does an upcut spiral do, and what does it cost?",
        "It <b>lifts chips up and out</b> of the cut, like a twist drill, so it clears deep cuts well. The upward "
        "pull lifts fibres too, so the <b>top edge can fuzz or tear</b>.",
    )
    yield Card(
        "downcut",
        "What does a downcut spiral do, and what does it cost?",
        "It <b>pushes fibres and chips down</b>: a crisp top edge, and small parts held down. The chips <b>pack "
        "into the cut</b> instead of leaving it, so it suits shallow cuts better than deep slots.",
    )
    yield Card(
        "compression",
        "How does a compression bit keep both faces clean, and when does it fail to?",
        "<b>Upcut flutes at the tip, downcut above</b>, pushing fibres toward the middle of the board. It only works "
        "once the cut <b>reaches the downcut flutes</b>: a shallow first pass makes it act like an upcut.",
    )
    yield Card(
        "choose",
        "What question picks between upcut, downcut and compression?",
        "<b>Which face will anyone look at?</b> Top face only, shallow cut: downcut. Deep cut that has to clear "
        "chips: upcut. Both faces of a through-cut: compression, first pass deep enough.",
    )
    yield Card(
        "tips",
        "What do a flat end, a ball nose and a V-bit each cut?",
        "<b>Flat end</b>: flat-bottomed pockets and straight walls. <b>Ball nose</b>: smoothly curved 3D surfaces, "
        "in closely spaced passes. <b>V-bit</b>: V-grooves, lettering and chamfers.",
    )
    yield Card(
        "vbit",
        "Why is a V-bit's line width not fixed?",
        "A cone cut deeper leaves a wider groove: <b>width = 2 × depth × tan(angle ÷ 2)</b>. Depth and line width "
        "are one setting, so an error in Z zero changes every line's width.",
    )
    yield Card(
        "deflection",
        "How does a bit's bending depend on stick-out and diameter?",
        "A bit is a cantilever: under one side force, deflection goes as <b>stick-out cubed</b> and <b>1 ÷ "
        "diameter to the fourth</b>. Twice the stick-out: 8 times the bend. Half the diameter: 16 times.",
    )
    yield Card(
        "install",
        "How do you install a bit in a DeWalt DWP611?",
        "Clean the shank, insert it <b>as far as it will go, then pull it out about 1.6 mm</b> (1/16 inch), and "
        "tighten with the spindle lock. Never tighten the collet without a bit in it.",
    )
    yield Card(
        "rated",
        "Why does a router bit's rated speed matter?",
        "A bit run faster than its rated speed <b>can break and fly apart</b>. Its rating must be at least the "
        "router's top speed: the DWP611 manual asks for bits rated for 27,000 RPM.",
    )


def make_vbit(rng):
    angle = rng.choice((60, 90))
    depth = rng.choice((Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2), Fraction(5, 2)))
    width = 2 * float(depth) * math.tan(math.radians(angle / 2))
    check = float(depth) / math.cos(math.radians(angle / 2)) * math.sin(math.radians(angle / 2)) * 2
    assert abs(width - check) < 1e-9
    d = f"{float(depth):g}"
    return (
        f"A {angle}° V-bit cuts {d} mm deep. How wide is the groove at the surface?",
        f"width = 2 × depth × tan({angle // 2}°) = 2 × {d} × {math.tan(math.radians(angle / 2)):.3f} = "
        f"<b>{width:.2f} mm</b>.",
    )


def make_bend(rng):
    if rng.random() < 0.5:
        a, b = rng.choice(((15, 30), (20, 30), (30, 20), (20, 40), (25, 15)))
        ratio = Fraction(b, a) ** 3
        q = f"A bit sticks {a} mm out of the collet. You change it to {b} mm. How many times as far does it bend under the same side force?"
        why = f"Deflection goes as stick-out cubed: ({b} ÷ {a})³"
    else:
        a, b = rng.choice((("1/4", "1/8"), ("1/8", "1/4")))
        ratio = (Fraction(a) / Fraction(b)) ** 4
        q = f"You swap a {a}-inch bit for a {b}-inch bit at the same stick-out. How many times as far does it bend under the same side force?"
        why = f"Deflection goes as 1 ÷ diameter to the fourth: ({a} ÷ {b})⁴"
    shown = f"{ratio}" if ratio.denominator == 1 else f"{ratio} ≈ {float(ratio):.2f}"
    return q, f"{why} = <b>{shown}</b> times as far."


# 11 concept cards + 2 problems = 13 cards.
PROBLEMS = (
    ("vbit-width", 1, make_vbit),
    ("bend-ratio", 1, make_bend),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
