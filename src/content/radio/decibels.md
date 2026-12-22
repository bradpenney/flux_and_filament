---
date: "2026-10-09 02:30"
title: "Decibels: Ratios You Can Add"
description: "Why radio counts gain and loss in decibels: 3 dB doubles power, 10 dB is ten times, gains in a chain add, an S-unit is 6 dB, and antenna gain is in dBi or dBd."
heading: "Decibels: Ratios You Can Add"
level: Beginner
deck:
  file: /downloads/radio/decibels.apkg
  cards: 13
  blurb: "Decibels as ratios, the +3 dB and +10 dB anchors, gains and losses that add, dBm, S-units, and antenna gain in dBi and dBd."
  detail: "7 concept cards and 6 practice problems. They join your *Flux & Filament* deck under *Radio*, in *Radio Fundamentals*, beside the cards from any other article you've added."
section: radio
---

<!-- Converted from exploring_radio/docs/decibels.md by tools/convert.py. -->

:::about
The second article in the **[Radio Fundamentals](/radio/radio_fundamentals/)** topic, after [What Is a Radio Wave?](/radio/what_is_a_radio_wave/). Covers Basic exam section B-005 (Basic Electronics and Theory), topic B-005-008, plus the S-meter questions in B-002-006 and the dBi questions in B-006. Before this: [Ohm's Law and Power](/electronics/ohms_law/).
:::

A transmitter makes 100 watts. The coax loses some of it, an amplifier adds some, the antenna focuses it, the path to a distant station loses almost all of it, and that station's receiver picks up a faint signal of a few hundred-billionths of a milliwatt. Writing that chain in watts means multiplying and dividing numbers that span twelve powers of ten. Writing it in decibels means adding and subtracting small numbers.

Two ideas make that work:

1. **A decibel is a ratio, not an amount.** It says how many times bigger or smaller one power is than another, on a scale where equal steps are equal multiplications.
2. **On that scale, multiplying becomes adding.** Gains and losses in a chain simply add up in dB. Two anchors, +3 dB doubles power and +10 dB multiplies it by ten, are enough to work out most decibel problems by hand. Two fixed values, 2.15 dB for a dipole and 6 dB per S-unit, cover the rest.

Ratios of power come straight from [Ohm's Law and Power](/electronics/ohms_law/) in the Electronics section; everything here is about comparing those powers.

## Idea One: A Ratio, Not an Amount

The decibel compares two powers. The definition is ten times the base-10 logarithm of their ratio:

$$
\text{dB} = 10 \log_{10} \frac{P_2}{P_1}
$$

The logarithm counts powers of ten. A ratio of 10 is one power of ten, so 10 dB; a ratio of 100 is two, so 20 dB; a ratio of 1,000 is 30 dB. A ratio of 2 works out to 3.01 dB, which everyone rounds to 3. So "10 dB of gain" doesn't say how many watts you have; it says you have ten times as many as you started with, whatever that was.

<figure>
  <img src="/images/radio/decibels/ruler.svg" alt="A decibel ruler from minus 10 to plus 30 dB with the matching power ratios: minus 10 dB divides by 10, minus 6 dB divides by 4, minus 3 dB divides by 2, 0 dB is the same, plus 3 dB doubles, plus 6 dB is 4 times, plus 10 dB is 10 times, plus 13 dB is 20 times, plus 20 dB is 100 times and plus 30 dB is 1,000 times. Losses are negative dB, gains positive." width="760" loading="lazy">
  <figcaption>Every step to the right multiplies the power; every step to the left divides it.</figcaption>
</figure>

- **Gains are positive, losses negative.** +3 dB doubles the power; −3 dB halves it. 0 dB means no change.
- **The two anchors.** +3 dB is ×2 and +10 dB is ×10. Everything else on the ruler is built from them, because adding decibels multiplies ratios: 6 dB is 3 + 3, so ×2 × 2 = ×4. 9 dB is 3 + 3 + 3, so ×8. 13 dB is 10 + 3, so ×20. 20 dB is 10 + 10, so ×100.
- **Why radio uses it.** Real signals span enormous ranges. A transmitter's 100 W and a strong received signal on HF, one reading S9 on the receiver's signal-strength meter (explained below), differ by about 123 dB, a number you can hold in your head.

### When the Decibel Has a Reference

A decibel on its own is a ratio. Add a fixed reference and it becomes an amount. The most common is **dBm**, decibels relative to one milliwatt: 0 dBm is 1 mW, +30 dBm is 1 W, and +50 dBm is 100 W. Receivers deal in negative dBm. The [S-meter standard](https://en.wikipedia.org/wiki/S_meter) of the International Amateur Radio Union (IARU) Region 1, its branch for Europe, Africa and the Middle East, described below, puts S9 on the HF bands at −73 dBm, about 50 billionths of a milliwatt: a strong signal next to the faint one in the opening example.

Voltages compare differently. Power goes as the square of voltage, so the decibel for a voltage ratio uses 20 instead of 10: doubling the voltage is 6 dB, because it quadruples the power.

## Idea Two: Chains Add Up

A station is a chain: transmitter, maybe an amplifier, a feedline, an antenna. In watts, each stage multiplies or divides. In decibels, each stage adds or subtracts.

<figure>
  <img src="/images/radio/decibels/chain.svg" alt="Two signal chains. A 2 watt handheld feeds an amplifier with plus 9 dB of gain, which is times 8, giving 16 watts. A 100 watt transmitter feeds a feedline with 6 dB of loss, which is divide by 4, leaving 25 watts at the antenna. With several stages, add their decibels first, for example plus 20 minus 3 minus 2 is plus 15 dB, then convert once." width="760" loading="lazy">
  <figcaption>Convert the total once, at the end.</figcaption>
</figure>

Two exam-style examples:

- **An amplifier on a handheld.** A 9 dB amplifier is 3 + 3 + 3 dB, so ×2 × 2 × 2 = ×8. A 2 W handheld becomes 16 W.
- **A lossy feedline.** A [feedline](/radio/feedlines/) with 6 dB of loss is −3 − 3 dB, so ÷2 ÷ 2 = ÷4. A 100 W transmitter delivers 25 W to the antenna. Three-quarters of the power warms the coax.

The same reasoning runs backward. An amplifier that takes 5 W to 50 W multiplies by 10, so its gain is 10 dB. Going from 1 W to 2 W is 3 dB, and so is going from 100 W to 200 W: the decibel cares only about the ratio. A device marked "Gain = 10 dB" is most likely an amplifier; an antenna's gain is usually quoted in dBi or dBd, covered below.

The Canadian rules use the same idea. [RBR-4](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/licences-and-certificates/regulations-reference-rbr/rbr-4-standards-operation-radio-stations-amateur-radio-service), ISED's standard for operating an amateur station, says in section 10.1 an amplifier installed at an amateur station "shall not be capable of exceeding by more than 3 dB" the power limits for your qualification: it may be built to reach no more than twice the limit, as [What You May Transmit](/radio/what_you_may_transmit/#how-strong-power) explains.

::dbcalc

## S-Meters: Decibels on Your Receiver

Most receivers have a signal-strength meter, the **S-meter**, scaled in **S-units** from S1 to S9, then in decibels over S9.

<figure>
  <img src="/images/radio/decibels/smeter.svg" alt="An S-meter dial marked S1 to S9 in black, then plus 20, plus 40 and plus 60 dB over S9 in red, with the needle at S9. One S-unit is 6 dB, four times the power. A station heard at S9 with 100 watts reads S8 at 25 watts; one heard at 20 dB over S9 with 150 watts reads 10 dB over S9 at 15 watts." width="760" loading="lazy">
  <figcaption>Above S9, the scale switches from S-units to plain decibels.</figcaption>
</figure>

The IARU Region 1 standard sets **one S-unit at 6 dB**, a factor of 4 in power. The exam assumes it, though plenty of real receivers are calibrated loosely. That gives quick answers:

| You do this | Power change | The other station's meter |
|---|---|---|
| 100 W → 25 W | ÷4, −6 dB | drops one S-unit, S9 → S8 |
| S8 → S9 | +6 dB | needs ×4 the power |
| 200 W → 20 W | ÷10, −10 dB | "10 dB over S9" → S9 |
| 150 W → 15 W | ÷10, −10 dB | "20 dB over S9" → "10 dB over S9" |
| 100 W → 0.1 W | ÷1,000, −30 dB | "30 dB over S9" → S9 |

The last row is a courtesy lesson as much as arithmetic. A local station reading you 30 dB over S9 on 2 m simplex (direct, without a repeater) would hear you perfectly well at a tenth of a watt, and the extra 99.9 W only spreads your signal further over everyone else on the frequency.

## Antenna Gain: dBi and dBd

An antenna can't create power, but it can concentrate it in some directions at the expense of others. Its gain is the ratio of its strongest signal to that of a reference antenna, and the reference is part of the unit.

<figure>
  <img src="/images/radio/decibels/antenna_gain.svg" alt="Two radiation patterns. An isotropic radiator, an ideal point radiating equally in every direction, has 0 dBi. A half-wave dipole, drawn vertically, pulls energy from its ends into its sides, forming a figure-eight pattern that reaches 2.15 dB beyond the isotropic circle: 2.15 dBi, which is 0 dBd. So dBi equals dBd plus 2.15." width="760" loading="lazy">
  <figcaption>The same antenna has two gain figures, 2.15 dB apart.</figcaption>
</figure>

- **dBi** compares the antenna with an **isotropic** radiator: an ideal point that radiates equally in every direction. It can't be built, but it's the cleanest reference.
- **dBd** compares it with a **half-wave dipole**. An ideal dipole has 2.15 dB of gain over isotropic, so **dBi = dBd + 2.15**. An antenna quoted at 4.1 dBi has about 2.0 dB of gain over a dipole.
- **Two antennas, twice the power.** Stacking two identical antennas, correctly phased (fed so their signals add in step), ideally doubles the forward gain: +3 dB. Two 10 dBi Yagis (directional beam antennas, covered in [Beam Antennas](/radio/beam_antennas/)) stacked give about 13 dBi.

## Common Misconceptions

- **"10 dB is ten times louder."** It's ten times the *power*. Your ear judges it as [roughly twice as loud](https://en.wikipedia.org/wiki/Sone).
- **"A decibel is a unit of power."** A plain dB is a ratio. Only with a reference, such as dBm, does it become an amount.
- **"Doubling from 100 W to 200 W gains more than doubling from 1 W to 2 W."** Both are 3 dB.
- **"Antenna gain adds power."** It redirects power; what's gained in one direction is lost in others.
- **"dBi and dBd are interchangeable."** The same antenna reads 2.15 higher in dBi.

## Practice

::::question[1. Double the Power]{collapsed}
You double your transmitter's output. How many dB is that?

:::tip[Solution]{collapsed}
**+3 dB.**
:::
::::

::::question[2. Six dB Up]{collapsed}
What change in power gives a 6 dB increase?

:::tip[Solution]{collapsed}
**×4.** 6 dB is 3 + 3, so ×2 × 2.
:::
::::

::::question[3. The Feedline]{collapsed}
Your transmitter makes 100 W and your feedline loses 6 dB. How much reaches the antenna?

:::tip[Solution]{collapsed}
**25 W.** −6 dB is ÷4.
:::
::::

::::question[4. The Amplifier]{collapsed}
You add a 9 dB amplifier to a 2 W handheld. What's the output?

:::tip[Solution]{collapsed}
**16 W.** 9 dB is 3 + 3 + 3, so ×8.
:::
::::

::::question[5. Turning It Down]{collapsed}
You're heard at 20 dB over S9 with 150 W. What will the other station read if you drop to 15 W?

:::tip[Solution]{collapsed}
**10 dB over S9.** 150 W to 15 W is ÷10, or −10 dB.
:::
::::

::::question[6. dBi to dBd]{collapsed}
An antenna has a gain of 4.1 dBi. What's its gain over a half-wave dipole?

:::tip[Solution]{collapsed}
About **2.0 dB** (dBd): 4.1 − 2.15 ≈ 1.95.
:::
::::

## Quick Recap

:::recap
- **A ratio**
  A decibel compares two powers: dB = 10 log₁₀(P₂ ÷ P₁). It describes a ratio, not an amount.
- **Two anchors**
  Adding 3 dB doubles the power and adding 10 dB multiplies it by ten. Negative decibels divide, so −3 dB halves the power and −6 dB leaves a quarter.
- **Chains add**
  For a chain of gains and losses, add the decibels of every stage and convert to watts once, at the end.
- **References**
  A fixed reference turns a ratio into an amount: dBm is relative to 1 mW, dBi to an isotropic radiator, and dBd to a half-wave dipole. Since a dipole has 2.15 dB of gain over isotropic, dBi = dBd + 2.15.
- **S-meters**
  By the IARU standard one S-unit is 6 dB, four times the power. Above S9 the meter reads in decibels over S9 instead.
:::

::flashcards

## What's Next

Decibels measure how much of a signal survives a chain. The next question is why parts of that chain treat different frequencies differently: [Reactance and Impedance](/radio/reactance_and_impedance/) puts numbers on how coils and capacitors respond to each frequency.

## Further Reading

**Sources**

- [Amateur basic questions, ISED](https://ised-isde.canada.ca/site/amateur-radio-operator-certificate-services/en/downloads) — the full Basic Qualification question bank, the source of this article's exam answers
- [Decibel, Wikipedia](https://en.wikipedia.org/wiki/Decibel) — the 10 log and 20 log definitions, and why a doubling is 3.01 dB
- [S meter, Wikipedia](https://en.wikipedia.org/wiki/S_meter) — the IARU Region 1 recommendation: 6 dB per S-unit and S9 at −73 dBm on HF
- [RBR-4, ISED](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/licences-and-certificates/regulations-reference-rbr/rbr-4-standards-operation-radio-stations-amateur-radio-service) — section 10.1, the 3 dB limit on an amplifier's capability

**Related Articles**

- [What Is a Radio Wave? Frequency, Wavelength, and the Spectrum](/radio/what_is_a_radio_wave/) — the previous article in Radio Fundamentals
- [What You May Transmit: Bands, Power, and Identification](/radio/what_you_may_transmit/) — the power limits, and the 3 dB amplifier rule

**In Electronics**

- [Ohm's Law and Power](/electronics/ohms_law/) — the watts that decibels compare
