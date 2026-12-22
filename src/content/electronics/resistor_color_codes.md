---
date: "2026-07-03 09:00"
title: "Resistor Colour Codes: Reading a Resistor's Value"
description: "A resistor has no printed numbers — just coloured stripes. Learn what each band means and how to decode any resistor's value and tolerance on sight."
heading: "Resistor Colour Codes"
level: Beginner
section: electronics
deck:
  file: /downloads/electronics/resistor_color_codes.apkg
  cards: 13
  blurb: "Reading a resistor's value and tolerance from its bands: the four-band order, the colour key, gold and silver, which end to start from, five-band precision parts and the E12 series."
  detail: "9 concept cards and 4 practice problems. They join your *Flux & Filament* deck under *Electronics*, in *Components*, beside the cards from any other article you've added."
---

<!-- Converted from exploring_electronics/docs/resistor_color_codes.md by tools/convert.py. -->

:::about
This article is in the **Components** topic. It builds on [Resistance and Conductance](/electronics/resistance/) and decodes the exact resistors wired in [Series and Parallel Circuits](/electronics/series_and_parallel/), [Digital Pins](/electronics/digital_io/), and [Pull-up and Pull-down Resistors](/electronics/pull_resistors/).
:::

Every circuit in this section names its resistors' values (220 Ω, 10 kΩ), but pick up the actual component and there's no "220" printed anywhere. No digits at all: just four coloured stripes around a small tan cylinder.

Those stripes are the value, written in a code that has been standard since the 1920s. This article teaches you to pick up any resistor, read its bands, and know its value and tolerance without looking anything up.

<figure>
  <img src="/images/electronics/resistors_pile.jpg" alt="A large pile of through-hole resistors of many values scattered across a green cutting mat, each showing its own sequence of coloured bands." width="600" loading="lazy">
  <figcaption>A typical parts bin: hundreds of resistors, every value marked only in bands.</figcaption>
</figure>

## Why Colours Instead of Print

A resistor is often only a few millimetres long. Digits printed at that size are hard to read, and a number printed on one side of a cylinder disappears when the part rolls over. A band wrapped all the way round is readable from any angle.

So resistors carry their value as a sequence of coloured bands, wrapped around the body like rings on a finger. The scheme is standardized internationally (IEC 60062), which is why a resistor bought today reads exactly the same way as one manufactured decades ago.

## The Four Bands

The common resistor has four bands, and each one answers a specific question, always in the same order: two digits, then a multiplier, then a tolerance.

<figure>
  <img src="/images/electronics/resistor_color_codes/resistor_bands.svg" alt="A resistor with four colour bands — red, red, brown, gold — each labelled with the value it represents: 2, 2, times 10, plus or minus 5 percent. An arrow above shows the reading direction, left to right. Below the resistor: 22 times 10 equals 220 ohms, plus or minus 5 percent." width="560" loading="lazy">
  <figcaption>Red-red-brown-gold: the 220 Ω resistor from Digital Pins and Blink an LED. Two digits, a multiplier, and a tolerance.</figcaption>
</figure>

- **Band 1:** first significant digit
- **Band 2:** second significant digit
- **Band 3:** multiplier (how many zeros to add, or formally, ×10 to that power)
- **Band 4:** tolerance (how far the actual value may stray from the marked one)

Put the first two digits together, apply the multiplier, and you have the resistance. `22` with a `×10` multiplier is `220`: the resistor reads **220 Ω**. The tolerance band separately tells you how much to trust that number: **gold** means the true value is guaranteed to be within **±5%** of 220 Ω, so anywhere from 209 Ω to 231 Ω.

## The Colour-to-Number Key

Ten colours stand for the ten digits, 0 through 9. The same colours, in the third position, mean "multiply by 10 to this power" instead:

| Colour | Digit | Multiplier |
|---|---|---|
| Black | 0 | ×1 |
| Brown | 1 | ×10 |
| Red | 2 | ×100 |
| Orange | 3 | ×1,000 |
| Yellow | 4 | ×10,000 |
| Green | 5 | ×100,000 |
| Blue | 6 | ×1,000,000 |
| Violet | 7 | ×10,000,000 (rare) |
| Grey | 8 | ×100,000,000 (rare) |
| White | 9 | ×1,000,000,000 (rare) |
| Gold | (none) | ×0.1 |
| Silver | (none) | ×0.01 |

The order of the ten digit colours is the one thing to commit to memory, because it turns every resistor into a number on sight instead of a trip to the chart. A common mnemonic takes the first letter of each word: **B**etter **B**e **R**ight **O**r **Y**our **G**reat **B**ig **V**enture **G**oes **W**est, for **B**lack, **B**rown, **R**ed, **O**range, **Y**ellow, **G**reen, **B**lue, **V**iolet, **G**rey, **W**hite. The two B-words come in the same order as the colours: black (darkest) before brown.

The **tolerance band** uses a separate, shorter set of colours:

| Colour | Tolerance |
|---|---|
| Brown | ±1% |
| Red | ±2% |
| Gold | ±5% |
| Silver | ±10% |
| *(no band)* | ±20% |

**Gold and silver are never digits.** In the multiplier band they mean ×0.1 and ×0.01, for resistors under 10 Ω: yellow-violet-gold-gold is 47 × 0.1 = 4.7 Ω ±5%. Everywhere else they mark the tolerance band, and that's the clue to which end to start reading from, covered in [Which End Do You Start From?](#which-end-do-you-start-from) below.

## Reading It Yourself

Take the resistor from the diagram above: **Red, Red, Brown, Gold.**

1. **Band 1 (Red) = 2**, the first digit.
2. **Band 2 (Red) = 2**, the second digit. Together so far: `22`.
3. **Band 3 (Brown) = ×10**, so $$22 \times 10 = 220$$.
4. **Band 4 (Gold) = ±5%**: the true value is within 5% of 220 Ω.

Result: **220 Ω ±5%**, the current-limiting resistor in front of every LED in this section.

Try a second one: **Brown, Black, Orange, Gold**, the pull resistor from [Pull-up and Pull-down Resistors](/electronics/pull_resistors/).

1. **Brown = 1**, **Black = 0** → digits `10`.
2. **Orange = ×1,000** → $$10 \times 1{,}000 = 10{,}000$$.
3. **Gold = ±5%**.

Result: **10,000 Ω, or 10 kΩ, ±5%**, the pull-down that holds that input pin at a steady LOW.

## Which End Do You Start From?

A resistor's bands aren't centred: they're clustered toward one end, with the tolerance band set apart near the other. That gap gives the reading direction. **Start from the end where the bands are bunched together**; the lone band, usually gold or silver, is the last one, the tolerance.

If the gap is hard to see, start from the clustered end: the digit bands sit close together, and the tolerance band stands apart. Gold or silver at one end confirms it, since neither can be a first digit, so you read *away* from that end. (Gold also appears as the ×0.1 multiplier, but then it sits inside the cluster, next to the tolerance band.)

### Five Bands: Precision Resistors

Precision resistors (±1% and ±2%) need a third digit, so they carry five bands: three digits, a multiplier, and a tolerance. Brown-black-black-brown-brown is 100 × 10 = 1,000 Ω ±1%. Their bodies are often blue rather than tan, and the tolerance band is brown or red, so on these the gap between bands matters more than looking for gold.

::colourcalc

## Why Only Certain Values Exist

Real resistors come in values like 220 Ω, 330 Ω, and 470 Ω, and never 250 Ω. Manufacturers make standard steps per decade, the **E-series**, spaced so each value's tolerance band reaches roughly to the next. The common **E12 series** has 12 steps: 10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82, then the same again ×10. That's why the LED resistor in this section is 220 Ω rather than a rounder 250: 220 is a value you can buy. [Resistance and Conductance](/electronics/resistance/#why-only-certain-values-exist) explains the spacing and the finer E24 and E96 series.

## Safety

The bands carry one number, and it's easy to read more into them than they say.

:::warning[Colour bands tell you the resistance, not the power rating]
Two resistors can have identical bands and still be rated for very different power. A resistor's power rating (¼ W, ½ W, 1 W…) is almost never colour-coded; it's implied by physical size or given in the datasheet. Before reusing a salvaged resistor, confirm its power rating: an undersized resistor overheats even at the "correct" resistance ([Ohm's Law and Power](/electronics/ohms_law/#power-ratings) shows how to check).
:::

## Practice

::::question[1. Decode this resistor]{collapsed}
A resistor has the bands **Yellow, Violet, Red, Gold**. What's its value and tolerance?

:::tip[Solution]{collapsed}
Yellow = 4, Violet = 7 → digits `47`. Red = ×100 → $$47 \times 100 = 4{,}700$$. Gold = ±5%.

**4,700 Ω, or 4.7 kΩ, ±5%.**
:::
::::

::::question[2. Decode this one too]{collapsed}
**Brown, Black, Red, Gold.**

:::tip[Solution]{collapsed}
Brown = 1, Black = 0 → digits `10`. Red = ×100 → $$10 \times 100 = 1{,}000$$. Gold = ±5%.

**1,000 Ω, or 1 kΩ, ±5%.**
:::
::::

::::question[3. Working backwards]{collapsed}
You need a 330 Ω resistor with ±5% tolerance. What four bands do you look for?

:::tip[Solution]{collapsed}
330 splits into digits `33` with a ×10 multiplier: $$33 \times 10 = 330$$. Orange = 3, so the first two bands are **Orange, Orange**. The multiplier ×10 is **Brown**. ±5% tolerance is **Gold**.

**Orange, Orange, Brown, Gold.**
:::
::::

::::question[4. Which end?]{collapsed}
You pick up a resistor and see bands in this order from left to right: **Gold, Brown, Black, Red**. Did you read it correctly?

:::tip[Solution]{collapsed}
No, it's backwards. Gold can't be a first digit, so a gold band at the end marks the tolerance. Flip your reading direction: **Red, Black, Brown, Gold** → digits `20`, ×10 multiplier → $$20 \times 10 = 200$$. **200 Ω ±5%.**
:::
::::

## Quick Recap

:::recap
- **Four Bands, One Order**
  1st digit → 2nd digit → multiplier → tolerance. Precision parts add a third digit for five bands.
- **The Colour Key**
  Black through white map to digits 0–9, and the same colours in the multiplier band mean "×10 to that power." Gold and silver are never digits: they're tolerance, or ×0.1 and ×0.01 as multipliers.
- **Find the Start**
  The tolerance band sits apart from the other three. Read starting from the clustered end, away from the isolated gold or silver band.
- **Not Every Value Exists**
  Resistors are manufactured in standardized **E-series** steps (10, 12, 15, 18, 22…). That's why circuits use 220 Ω or 4.7 kΩ rather than round numbers like 250.
:::

::flashcards

## What's Next

Every resistor in this section, from the 220 Ω in [Digital Pins](/electronics/digital_io/) and [Blink an LED](/electronics/blink_an_led/) to the 10 kΩ in [Pull-up and Pull-down Resistors](/electronics/pull_resistors/), now has bands you can read yourself.

The bands tell you the value. **[Resistor Types](/electronics/resistor_types/)** covers what they don't: what's inside each kind of resistor, what a temperature coefficient means, and how potentiometers and trimmers make a resistance adjustable.

## Further Reading

**Fundamentals**

- [Resistors: Decoding Resistor Markings — SparkFun](https://learn.sparkfun.com/tutorials/resistors/decoding-resistor-markings) — colour bands on 4-, 5- and 6-band resistors, and the codes printed on surface-mount parts

**Related Articles**

- [Resistance and Conductance](/electronics/resistance/) — what the value means, and why tolerance and the E-series exist
- [Pull-up and Pull-down Resistors](/electronics/pull_resistors/) — sizing a resistor for a job, the companion skill to reading one you already have
