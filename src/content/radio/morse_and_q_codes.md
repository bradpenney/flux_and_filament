---
date: "2026-10-12 14:00"
title: "Morse Code and Q-Codes: CW Procedure on the Air"
description: "How a Morse (CW) contact works: dot-and-dash timing from ITU-R M.1677-1, calling CQ, DE, K, R, 73, full break-in, and the Q-codes on the Basic exam."
heading: "Morse Code and Q-Codes: CW Procedure on the Air"
level: Beginner
deck:
  file: /downloads/radio/morse_and_q_codes.apkg
  cards: 9
  blurb: "Morse timing, calling and answering CQ on CW, abbreviations and prosigns, the common Q-codes, and full break-in."
  detail: "9 concept cards. They join your *Flux & Filament* deck under *Radio*, in *On the Air*, beside the cards from any other article you've added."
section: radio
---

<!-- Converted from exploring_radio/docs/morse_and_q_codes.md by tools/convert.py. -->

:::about
The fourth article in the **[On the Air](/radio/on_the_air/)** topic, after [Making a Voice Contact](/radio/making_a_voice_contact/). Covers Basic exam section B-002 (Operating and Procedures), topics B-002-005 and B-002-007. Before this: [Making a Voice Contact](/radio/making_a_voice_contact/) and [Modulation](/radio/modulation/).
:::

Morse code is the narrowest, simplest, and most stubborn mode on the air. A CW signal, the carrier switched on and off, fits in a few hundred hertz and can be copied by ear when a voice signal at the same strength would be lost in the noise. Its procedures are compressed into letters and three-letter codes, and many of them, Q-codes especially, have spread into voice operating too.

Two ideas cover it:

1. **Morse is a code of timing.** Everything is measured in the length of a dot, so a call sign sent by hand at any speed has the same rhythm.
2. **CW procedure is shorthand.** A handful of abbreviations and Q-codes carry whole sentences: "calling any station," "from," "go ahead," "received," "send more slowly."

The Basic exam doesn't test sending or receiving Morse, but the separate Morse code qualification, at 5 words per minute, combined with Basic, opens the bands below 30 MHz, as [Getting Your Certificate](/radio/getting_your_certificate/) explains. Transmitting CW requires a certificate; learning to copy it by listening doesn't.

## Idea One: A Code of Timing

International Morse code is defined by the International Telecommunication Union in [Recommendation ITU-R M.1677-1](https://www.itu.int/rec/R-REC-M.1677-1-200910-I/en). Its section 2 sets every length in terms of the dot:

- "A dash is equal to three dots."
- The space between the dots and dashes of one letter is equal to one dot.
- The space between two letters is equal to three dots.
- The space between two words is equal to seven dots.

<figure>
  <img src="/images/radio/morse_and_q_codes/timing.svg" alt="The letters CQ and DE in Morse code, drawn to time. C is dash dot dash dot, Q dash dash dot dash, D dash dot dot, E dot. A dot is one unit, a dash three; the space between the parts of one letter is one unit, between letters three, and between words seven." width="760" loading="lazy">
  <figcaption>"CQ DE" drawn to time: C, Q, a word space, D, E.</figcaption>
</figure>

Those ratios are what make Morse readable by ear. Experienced operators don't count dots and dashes; they hear each letter as a single sound, a rhythm, which is why learning by sound rather than from a chart is the usual advice.

### Sending and Listening at Once

On CW, a transmitter can switch to receive in the gaps between its own dots and dashes. **Full break-in**, called **QSK**, means incoming signals are received between transmitted dots and dashes, so the other station can interrupt you mid-word, much like a conversation in person.

<figure>
  <img src="/images/radio/morse_and_q_codes/qsk.svg" alt="Full break-in CW, also called QSK. While sending, the transmitter keys each dot and dash, and the radio switches back to receive in every gap between them, so another station can break in mid-sentence." width="760" loading="lazy">
  <figcaption>Every gap in your own sending is a moment of listening.</figcaption>
</figure>

## Idea Two: CW Procedure

A CW contact uses the same order as voice, compressed. (The call signs below are format examples, not real stations.)

<figure>
  <img src="/images/radio/morse_and_q_codes/cw_contact.svg" alt="A CW contact with format-example call signs. You send CQ three times, DE, your call sign three times, and K, meaning go ahead. The other station answers with your call twice, DE, their call twice, and K. You reply with their call, DE, yours, R for all received, thanks and an RST report of 579, then K. They close with 73, best regards." width="760" loading="lazy">
  <figcaption>CQ, DE, K: the skeleton of every CW contact.</figcaption>
</figure>

- **Calling CQ:** send "CQ" three times, then "DE," then your call sign three times, ending with K.
- **Answering a CQ:** send the other station's call sign twice, then "DE," then your call sign twice.
- **Speed:** send CQ at a speed you can reliably receive, because whoever answers is likely to reply at the speed you sent.
- **Spacing:** leave 150 to 500 Hz, the question bank's range, between your signal and a CW contact already in progress.
- **Reports:** CW reports use all three digits of the RST system (readability, strength, tone), so 599 means perfectly readable, extremely strong, and a perfect tone, as [Making a Voice Contact](/radio/making_a_voice_contact/#signal-reports) explains.

The abbreviations that hold it together:

| Signal | Meaning |
|---|---|
| CQ | Calling any station |
| DE | From |
| K | Any station, please reply: the invitation to transmit, in M.1677-1 |
| R | All received |
| DX | A distant station |
| 73 | Best regards |

### Prosigns: Letters Run Together

A few signals are sent as a single character with no gap between the letters, and amateurs call them **prosigns** (procedural signs). They're written with a bar over the letters, or between angle brackets, to show they run together: <span style="text-decoration: overline">AR</span> is sent as ·–·–·, one character, not as A followed by R. Most come from ITU-R M.1677-1, which gives them their formal names; one common one is purely amateur custom.

| Prosign | Sent as | M.1677-1 name | How amateurs use it |
|---|---|---|---|
| <span style="text-decoration: overline">AR</span> | ·–·–· | Cross | End of a message. M.1677-1 ends a transmission with the cross followed by K, which is why "AR K" is heard at the end of an over. |
| <span style="text-decoration: overline">BT</span> | –···– | Double hyphen | A separator between parts of a message, like a paragraph break. |
| <span style="text-decoration: overline">AS</span> | ·–··· | Wait | Stand by. M.1677-1 asks for the reason and the probable duration if the wait will exceed ten minutes. |
| <span style="text-decoration: overline">SK</span> | ···–·– | End of work | The end of the contact, sent in the last transmission, usually with 73. |
| <span style="text-decoration: overline">KN</span> | –·––· | (not in M.1677-1) | Amateur convention: go ahead, **only the station I'm working**. Plain K invites anyone to reply. |
| Eight dots | ········ | Error | An error: the last word was wrong and is about to be sent again. Two H's run together give exactly eight dots, which is why it's often written <span style="text-decoration: overline">HH</span>. |

So the end of a contact might go "TNX FER QSO 73 <span style="text-decoration: overline">SK</span>" (thanks for the contact, best regards, end of work; QSO is the Q-code for a contact), with the station call signs in between, while a mid-contact turnover to one station ends with <span style="text-decoration: overline">KN</span> to tell anyone listening that the conversation isn't open to a third station yet.

### Q-Codes

**Q-codes** are three-letter codes beginning with Q, each standing for a whole question or statement. Add a question mark and the code asks; leave it off and the code states: "QRS?" asks "Shall I send more slowly?", while "QRS" means "Send more slowly."

<figure>
  <img src="/images/radio/morse_and_q_codes/qcodes.svg" alt="Fifteen codes from the Basic exam. Q-codes: QRL?, is the frequency in use; QRM, I'm being interfered with; QRN, I'm troubled by static; QRS, send more slowly; QRX, I will call you again; QRZ?, who is calling me; QSB, your signal is fading; QSY, change frequency; QTH, my location is. Abbreviations: CQ, DE, K, R, DX, and 73." width="760" loading="lazy">
  <figcaption>The codes the exam asks about.</figcaption>
</figure>

| Q-code | Meaning |
|---|---|
| QRL? | Is this frequency in use? Send it before transmitting on CW. |
| QRM | I am being interfered with (by other stations). |
| QRN | I am troubled by static (natural noise). |
| QRS | Send more slowly. |
| QRX | I will call you again. |
| QRZ? | Who is calling me? |
| QSB | Your signal is fading. |
| QSY | Change frequency. |
| QTH | My location is ... |

QRM and QRN are worth keeping apart: QRM is man-made interference, other stations; QRN is natural noise, static from lightning. On voice, plain language is clearer, which is why the repeater convention is to ask "Where are you?" rather than "What's your QTH?"

## Common Misconceptions

- **"You must learn Morse to get on the air."** Basic covers everything above 30 MHz without it; Morse is one route to HF.
- **"Send as fast as you can."** Send CQ at the speed you can receive.
- **"QRM and QRN are the same."** QRM is other stations; QRN is static.
- **"AR is A, then R."** Prosigns run their letters together as one character, with no gap.
- **"K means OK."** It means "go ahead": any station, please reply.

## Practice

::::question[1. The Dash]{collapsed}
In ITU Morse, how long is a dash?

:::tip[Solution]{collapsed}
**Three dots.**
:::
::::

::::question[2. Calling CQ]{collapsed}
How do you call CQ in Morse?

:::tip[Solution]{collapsed}
**"CQ" three times, "DE," then your call sign three times** (then K).
:::
::::

::::question[3. Answering]{collapsed}
How do you answer a routine CW CQ?

:::tip[Solution]{collapsed}
**Their call sign twice, "DE," then yours twice.**
:::
::::

::::question[4. Before Transmitting]{collapsed}
What Q-code checks whether a frequency is in use on CW?

:::tip[Solution]{collapsed}
**QRL?**
:::
::::

::::question[5. Too Fast]{collapsed}
The other station is sending faster than you can copy. What do you send?

:::tip[Solution]{collapsed}
**QRS**: send more slowly.
:::
::::

::::question[6. QSK]{collapsed}
What is full break-in CW?

:::tip[Solution]{collapsed}
**Incoming signals are received between your transmitted dots and dashes.**
:::
::::

::::question[7. K or KN?]{collapsed}
You're in the middle of a contact with one station and want to hand it back without inviting anyone else to break in. Which prosign do you end with, and where is it defined?

:::tip[Solution]{collapsed}
**<span style="text-decoration: overline">KN</span>**, go ahead, named station only. It's an amateur convention rather than part of ITU-R M.1677-1, which defines plain **K** as the invitation to transmit.
:::
::::

## Quick Recap

:::recap
- **Timing**
  A dash lasts three dots. The gap is one dot within a letter, three between letters, and seven between words (ITU-R M.1677-1).
- **Procedure**
  A CW call is CQ three times, DE, your call sign three times, then K. The answer is their call twice, DE, and yours twice. Send at a speed you can receive.
- **Abbreviations**
  The everyday abbreviations are CQ (calling any station), DE (from), K (go ahead), R (received), DX (a distant station) and 73 (best regards). Prosigns are sent as one run-together character: AR ends a message, BT separates parts, AS means wait, SK ends the contact, KN invites only the named station, and eight dots mark an error.
- **Q-codes**
  Q-codes are three-letter abbreviations for fixed phrases, such as QRL? (is this frequency in use?), QRS (send more slowly) and QTH (my location). Adding a question mark turns a statement into a question.
- **Operating**
  Full break-in, QSK, lets you hear the band between your own dots and dashes. Leave 150–500 Hz between your signal and other CW signals.
:::

::flashcards

## What's Next

Morse has one more famous use: SOS, the distress signal. [Emergencies on the Air](/radio/emergencies_on_the_air/) covers distress and urgent traffic, what to do when you hear a call for help, and how to be ready when the power goes out.

## Further Reading

**Standards**

- [Recommendation ITU-R M.1677-1: International Morse code](https://www.itu.int/rec/R-REC-M.1677-1-200910-I/en) — the characters, timing, and procedure signals

**Related Articles**

- [Making a Voice Contact](/radio/making_a_voice_contact/) — the same procedure on voice, and RST reports
- [Modulation](/radio/modulation/) — CW as an interrupted carrier, and receiver filters for it
- [Getting Your Amateur Radio Certificate](/radio/getting_your_certificate/) — the Morse code qualification
