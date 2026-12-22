"""Flashcards for series_and_parallel.md (Series and Parallel Circuits).

Concept cards follow the article's comparison (one path or many; what current,
voltage and resistance do in each; what a failure does), then reducing a network and
sharing power ratings. Problem cards are generated and exact, with E12 values and
hobby supplies: voltage division in series, current in parallel branches, two in
parallel by product over sum, and reducing a series-parallel network.
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, variants

ARTICLE = Article(
    slug="series_and_parallel",
    title="Series and Parallel Circuits",
    topic="Circuit Foundations",
    summary=(
        "One path or several: what current, voltage and resistance do in series and in parallel, "
        "the shortcuts, reducing a network from the inside out, and sharing power ratings."
    ),
    status="published",
)


def concept_cards():
    yield Card(
        "difference",
        "What is the fundamental difference between a series and a parallel circuit?",
        "In <b>series</b>, current has <b>exactly one path</b>. In <b>parallel</b>, it has <b>several</b>, "
        "and any one path completing is enough.",
    )
    yield Card(
        "series-rules",
        "In a series circuit, what do current, voltage and resistance do?",
        "The <b>same current</b> flows through every part; the <b>voltage divides</b>, each part's "
        "share in proportion to its resistance; the <b>resistances add</b>.",
    )
    yield Card(
        "parallel-rules",
        "In a parallel circuit, what do voltage, current and resistance do?",
        "Every branch sees the <b>same voltage</b>; the <b>currents add</b> at the supply; the total "
        "resistance <b>falls</b> with each branch, always below the smallest one.",
    )
    yield Card(
        "failure",
        "Why does an old string of Christmas lights go dark when one bulb dies, but a house's lamps don't?",
        "The string is in <b>series</b>: one open bulb breaks the only path. A house is wired in "
        "<b>parallel</b>: a failed branch stops only itself.",
    )
    yield Card(
        "shortcuts",
        "What are the two shortcuts for resistors in parallel?",
        "<b>n identical resistors</b> give R ÷ n. <b>Exactly two</b> give their <b>product over their "
        "sum</b>: 300 Ω and 600 Ω make 180,000 ÷ 900 = 200 Ω.",
    )
    yield Card(
        "reduce",
        "How do you find the current in a network of series and parallel resistors?",
        "Collapse each group <b>from the inside out</b> into one resistance, find the total current, then "
        "work back out. Check that voltages add around the loop and currents add at each junction.",
    )
    yield Card(
        "identical-power",
        "Two identical 1 W resistors, in series or in parallel. What can the pair dissipate?",
        "<b>2 W either way.</b> Identical resistors share the heat equally, so n of them handle n times "
        "one's power. Only the resistance differs.",
    )
    yield Card(
        "unequal-power",
        "With unequal resistors, which runs hottest in series, and which in parallel?",
        "In <b>series</b> (same current, P = I²R) the <b>largest</b>. In <b>parallel</b> (same voltage, "
        "P = V² ÷ R) the <b>smallest</b>. Check each against its own rating; the first to reach its limit "
        "sets the group's.",
    )
    yield Card(
        "parallel-current",
        "Why must you add up the current before adding parallel loads?",
        "Every branch <b>draws its own current</b>, and they add at the supply. Too many branches and the "
        "total exceeds what the supply, the wiring or the breaker can take.",
    )


# ------------------------------------------------------------------ problem makers

E12 = (100, 120, 150, 180, 220, 270, 330, 390, 470, 560, 680, 820)


def pick(rng, scales=(1, 10)):
    return F(rng.choice(E12) * rng.choice(scales))


def make_series(rng):
    v = F(rng.choice((5, 9, 12)))
    r1, r2 = pick(rng), pick(rng)
    i = v / (r1 + r2)
    v1, v2 = i * r1, i * r2
    assert close(v1 + v2, v)
    return (
        f"A {si(v, 'V')} supply drives {si(r1, 'Ω')} and {si(r2, 'Ω')} in series. What current flows, "
        f"and what voltage is across each?",
        f"R<sub>total</sub> = {si(r1 + r2, 'Ω')}, so I = {si(v, 'V')} ÷ {si(r1 + r2, 'Ω')} = "
        f"<b>{si(i, 'A')}</b>. V<sub>1</sub> = <b>{si(v1, 'V')}</b>, V<sub>2</sub> = <b>{si(v2, 'V')}</b>; "
        f"check: they add to {si(v, 'V')}.",
    )


def make_parallel_current(rng):
    v = F(rng.choice((5, 9, 12)))
    n = rng.choice((2, 3, 4))
    r = pick(rng, (1, 10))
    i = v / r
    total = n * i
    assert close(total, v / (r / n))  # the same from R ÷ n
    return (
        f"{n} identical {si(r, 'Ω')} resistors are in parallel across {si(v, 'V')}. What current flows "
        f"through each, and from the supply?",
        f"Each sees the full {si(v, 'V')}: I = {si(v, 'V')} ÷ {si(r, 'Ω')} = <b>{si(i, 'A')}</b> each, "
        f"<b>{si(total, 'A')}</b> in total. Check: {si(r, 'Ω')} ÷ {n} = {si(r / n, 'Ω')}, and "
        f"{si(v, 'V')} ÷ {si(r / n, 'Ω')} is the same.",
    )


def make_two_parallel(rng):
    r1, r2 = pick(rng), pick(rng)
    if r1 == r2:
        return make_two_parallel(rng)
    r = r1 * r2 / (r1 + r2)
    assert close(1 / r, 1 / r1 + 1 / r2)
    return (
        f"What is the combined resistance of {si(r1, 'Ω')} and {si(r2, 'Ω')} in parallel?",
        f"Product over sum: ({si(r1, 'Ω')} × {si(r2, 'Ω')}) ÷ ({si(r1, 'Ω')} + {si(r2, 'Ω')}) = "
        f"<b>{si(r, 'Ω')}</b>, below the smaller of the two.",
    )


def make_network(rng):
    v = F(rng.choice((9, 12)))
    rs = pick(rng)
    ra, rb = pick(rng), pick(rng)
    rp = ra * rb / (ra + rb)
    total = rs + rp
    i = v / total
    vp = i * rp
    ia, ib = vp / ra, vp / rb
    assert close(ia + ib, i) and close(i * rs + vp, v)
    return (
        f"A {si(v, 'V')} battery feeds {si(rs, 'Ω')} in series with {si(ra, 'Ω')} and {si(rb, 'Ω')} in "
        f"parallel. What is the total resistance, and how much current flows from the battery?",
        f"The parallel pair: {si(rp, 'Ω')}. Add the series part: <b>{si(total, 'Ω')}</b>. "
        f"I = {si(v, 'V')} ÷ {si(total, 'Ω')} = <b>{si(i, 'A')}</b>, splitting {si(ia, 'A')} and "
        f"{si(ib, 'A')} between the branches.",
    )


# 9 concept cards + 4 problems = 13 cards.
PROBLEMS = (
    ("series-division", 1, make_series),
    ("parallel-current", 1, make_parallel_current),
    ("two-in-parallel", 1, make_two_parallel),
    ("reduce-network", 1, make_network),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
