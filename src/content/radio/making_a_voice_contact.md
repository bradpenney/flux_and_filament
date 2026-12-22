---
date: "2026-10-12 12:00"
title: "Making a Voice Contact: Phonetics, CQ, and Signal Reports"
description: "How a voice contact works: listening first, the ITU phonetic alphabet, calling and answering CQ, sideband conventions, nets, spacing, and RST signal reports."
heading: "Making a Voice Contact: Phonetics, CQ, and Signal Reports"
level: Beginner
deck:
  file: /downloads/radio/making_a_voice_contact.apkg
  cards: 7
  blurb: "ITU phonetics, calling and answering CQ, which sideband to use, sharing a frequency, and RST signal reports."
  detail: "6 concept cards and 1 practice problem. They join your *Flux & Filament* deck under *Radio*, in *On the Air*, beside the cards from any other article you've added."
section: radio
---

<!-- Converted from exploring_radio/docs/making_a_voice_contact.md by tools/convert.py. -->

:::about
The third article in the **[On the Air](/radio/on_the_air/)** topic, after [Repeaters and Simplex](/radio/repeaters_and_simplex/). Covers Basic exam section B-002 (Operating and Procedures), topics B-002-002, B-002-003, B-002-004, and B-002-006. Before this: [Modulation](/radio/modulation/) and [Decibels](/radio/decibels/).
:::

Every voice contact on the amateur bands follows nearly the same script, from a two-minute exchange on 2 m to a rare contact across an ocean on 20 m. The script exists because radio is noisy and shared: call signs have to survive static, nobody can see who else is on the frequency, and every report has to mean the same thing to everyone.

Two ideas cover it:

1. **Be understood the first time.** Spell call signs with the ITU phonetic alphabet, and follow the standard order: their call, "this is," your call.
2. **The frequency is shared.** Listen before you transmit, leave room around other signals, use only the power you need, and move when someone else needs the space.

Calling CQ or answering one is transmitting, and needs an Amateur Radio Operator Certificate with the right qualification for the band. Listening needs none: tuning across the bands and following other people's contacts is the best way to learn the rhythm before your first one.

## Idea One: Be Understood

Static and fading turn "B," "D," "E," and "P" into the same sound. The fix is the **ITU phonetic alphabet**, a set of code words from the International Telecommunication Union's Radio Regulations (Appendix 14), used for spelling call signs and anything else that has to be exact.

<figure>
  <img src="/images/radio/making_a_voice_contact/phonetic.svg" alt="The ITU phonetic alphabet as 26 tiles: Alfa, Bravo, Charlie, Delta, Echo, Foxtrot, Golf, Hotel, India, Juliett, Kilo, Lima, Mike, November, Oscar, Papa, Quebec, Romeo, Sierra, Tango, Uniform, Victor, Whiskey, X-ray, Yankee, Zulu. The format example VA1XYZ is spoken Victor Alfa One X-ray Yankee Zulu." width="760" loading="lazy">
  <figcaption>Note the ITU spellings: Alfa and Juliett.</figcaption>
</figure>

Use the standard words, not improvised ones. A station that hears "Victor Alfa One" knows exactly what's meant; one that hears "Vancouver Apple One" has to guess.

### Calling and Answering

The order is always the same: the call sign of the station you're calling, then "this is," then your own. (The call signs below are format examples, not real stations.)

<figure>
  <img src="/images/radio/making_a_voice_contact/contact.svg" alt="A voice contact on HF in six steps, with format-example call signs. Listen first, then ask whether the frequency is in use. Call CQ three times, then 'this is', then your call sign three times, once phonetically. The other station answers with your call sign once, 'this is', and theirs. You reply with their call, yours, a signal report of 5 7, your name and location. They reply with a report of 5 9 plus 10. You close with 73 and 'clear'." width="760" loading="lazy">
  <figcaption>Their call, "this is," your call.</figcaption>
</figure>

- **Calling CQ** ("calling any station"): say "CQ" three times, then "this is," then your call sign three times: "CQ CQ CQ, this is VA1XYZ VA1XYZ VA1XYZ," with at least one round spelled phonetically.
- **Answering a CQ:** say the other station's call sign once, then "this is," then yours: "VA1XYZ, this is VE9ABC."
- **Calling a specific station:** the same format: their call sign, "this is," your call sign.
- **Identify as the rules require:** RBR-4 section 9 requires your call sign at the beginning and end of each exchange and at least every 30 minutes, as [What You May Transmit](/radio/what_you_may_transmit/) explains.

### Which Sideband?

HF voice is sent on single sideband (SSB), which transmits either the lower or the upper of a signal's two sidebands, and which one to use is a convention, not a rule. By long-standing practice, **lower sideband** is used on the bands below 10 MHz, so a voice contact on 3,755 kHz in the 80 m band is on LSB, and **upper sideband** on the bands above, so 20 m voice is on USB. Use the other one and nobody tuned in will understand you, which is why everyone keeps to the convention. How each sideband works is in [Modulation](/radio/modulation/#ssb-one-sideband-no-carrier).

## Idea Two: Share the Frequency

The first thing to do before transmitting on any frequency is **listen**, carefully, to make sure you won't interrupt communications already in progress. On HF, a station mid-contact may be audible to someone else and not to you, so on voice it's normal to ask "Is this frequency in use?" before calling.

<figure>
  <img src="/images/radio/making_a_voice_contact/spacing.svg" alt="A stretch of band about 12 kilohertz wide. The next SSB signal should be at least about 3 kilohertz from a net in progress, and tuning up should be done 3 to 5 kilohertz away from it, or into a dummy load. Two CW signals need only 150 to 500 hertz between them." width="760" loading="lazy">
  <figcaption>Narrow modes need less room; every mode needs some.</figcaption>
</figure>

- **Spacing.** Leave about **3 kHz** between your SSB signal and a contact in progress; CW needs only 150 to 500 Hz.
- **Tuning up.** To adjust an antenna tuner before joining an SSB net (a scheduled on-air meeting, described below), transmit 3 to 5 kHz away from the net frequency, not on it. For lengthy testing, use a **dummy load**, which absorbs your power instead of radiating it, so you can test or adjust without causing interference.
- **Power.** If the other station reports your signal extremely strong and perfectly readable, turn your power down to the minimum necessary.
- **Nets.** A **net** is a scheduled on-air meeting run by a **net control station**. If a net is about to start on a frequency you're using, move as a courtesy. If you're net control and the usual frequency is busy just before the net, ask the occupants whether they'd change frequency; otherwise move to a clear one.
- **Interference.** If propagation changes during a contact and interference from other stations grows, move to another frequency.
- **Band plans.** A band plan is a voluntary division of a band to keep incompatible modes, such as CW, voice, and digital, from interfering with each other, like the [2 m plan](/radio/repeaters_and_simplex/#the-band-plan).

### Signal Reports

Every contact includes a report on how the other station is being received, in the **RST** system: readability, signal strength, and tone. Voice reports use only the first two digits.

<figure>
  <img src="/images/radio/making_a_voice_contact/rst.svg" alt="The RST signal report. R, readability, from 1 to 5: 1 unreadable, 2 barely readable, 3 readable with considerable difficulty, 4 with practically no difficulty, 5 perfectly readable. S, strength, from 1 to 9: 1 barely perceptible, 3 weak, 5 fairly good, 7 moderately strong, 9 extremely strong. T, tone, for CW only, from 1 to 9." width="760" loading="lazy">
  <figcaption>"5 7" on voice; "599" on CW.</figcaption>
</figure>

| Report | Meaning |
|---|---|
| 5 7 | Perfectly readable, moderately strong |
| 3 3 | Readable with considerable difficulty, weak |
| 1 1 | Unreadable, barely perceptible |
| 5 9 plus 20 dB | Perfectly readable, 20 dB stronger than S9 |
| 579 (CW) | Perfectly readable, moderately strong, perfect tone |
| 459 (CW) | Quite readable, fair strength, perfect tone (the bank's wording) |

The strength digit usually comes from the receiver's S-meter, where one S-unit is 6 dB, four times the power, as [Decibels](/radio/decibels/#s-meters-decibels-on-your-receiver) explains: a station at S9 on 100 W would read S8 on 25 W.

:::tip[On the exam: “fair” versus “fairly good”]
The ARRL's RST scale, as published in its operating aids, calls S4 "fair" and S5 "fairly good." The question bank describes "RST 459" as "fair strength," using "fair" for the strength digit 5. The two sources simply word the same scale differently; on the air, the number is what matters.
:::

## Common Misconceptions

- **"Any words will do for spelling."** Use the ITU words; they were chosen to survive noise in many languages.
- **"Call your own call sign first."** Their call, "this is," then yours.
- **"An empty-sounding frequency is free."** Ask first; someone may be hearing a station you can't.
- **"More power is always polite."** The minimum necessary is.

## Practice

::::question[1. Phonetics]{collapsed}
Spell the format example VE9ABC phonetically.

:::tip[Solution]{collapsed}
**Victor Echo Nine Alfa Bravo Charlie.**
:::
::::

::::question[2. Calling CQ]{collapsed}
What's the correct voice CQ?

:::tip[Solution]{collapsed}
**"CQ" three times, "this is," then your call sign three times.**
:::
::::

::::question[3. Answering]{collapsed}
How do you answer a voice CQ?

:::tip[Solution]{collapsed}
**Their call sign once, "this is," then yours.**
:::
::::

::::question[4. Which Sideband?]{collapsed}
Which sideband would you use for voice on 14.250 MHz? On 3.755 MHz?

:::tip[Solution]{collapsed}
**Upper** on 20 m; **lower** on 80 m, by convention.
:::
::::

::::question[5. Tuning Up]{collapsed}
You need to adjust your tuner before joining an SSB net. Where do you transmit?

:::tip[Solution]{collapsed}
**3 to 5 kHz away** from the net frequency, or into a dummy load.
:::
::::

::::question[6. The Report]{collapsed}
You're told "your signal report is 5 7." What does it mean?

:::tip[Solution]{collapsed}
**Perfectly readable and moderately strong.**
:::
::::

## Quick Recap

:::recap
- **Phonetics**
  Call signs are spelled with the ITU phonetic alphabet, Alfa, Bravo and so on to Zulu, so that letters can't be confused.
- **The order**
  To call CQ, say "CQ" three times, then "this is" and your call sign three times. To answer, give their call sign once, "this is," and yours.
- **Sidebands**
  By convention, voice uses lower sideband below 10 MHz, on 80 m and 40 m, and upper sideband from 20 m up.
- **Sharing**
  Listen before transmitting, leave about 3 kHz between SSB signals and 150–500 Hz between CW signals, and tune up 3–5 kHz away from a net or into a dummy load. Use the least power that works, and move for nets and to avoid interference.
- **RST**
  A signal report rates readability from 1 to 5, strength from 1 to 9, and, for CW only, tone from 1 to 9. "5 9 plus 20 dB" means 20 dB over S9.
:::

::flashcards

## What's Next

The same procedure, compressed into dots and dashes, runs CW contacts, and its Q-codes turn up on voice too. [Morse Code and Q-Codes](/radio/morse_and_q_codes/) covers Morse timing, CW procedure, and the codes the exam asks about.

## Further Reading

**Deep Dives**

- [The RST system, from the ARRL's operating aids](https://www.acsu.buffalo.edu/~maxwell/RSTInfo.html) — the full readability, strength, and tone scales

**Related Articles**

- [Repeaters and Simplex](/radio/repeaters_and_simplex/) — local operating on VHF and UHF
- [Decibels: Ratios You Can Add](/radio/decibels/) — S-units and signal-strength arithmetic
- [Modulation](/radio/modulation/) — upper and lower sideband
