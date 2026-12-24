---
title: Modulation
source: src/content/radio/modulation.md
---

Flux and Filament. Radio, Radio Fundamentals. Article five: Modulation.

[pause 1]

A radio carrier on its own says nothing. It's a steady sine wave at one frequency, and a receiver can tell only that it's there. Everything an amateur sends, a Morse character, a voice, a picture, gets onto the air by changing that carrier in some way, and every change spreads the signal across a band of frequencies. How much it spreads decides how many stations fit on a band.

Two ideas cover the four modes on the Basic exam.

First, modulation is changing a carrier to carry information. Switch it on and off, which is C W. Vary its strength, which is AM, and single sideband as a refinement. Or vary its frequency, which is F M.

Second, every kind of modulation adds sidebands, and bandwidth is the price. The more a mode changes the carrier, the wider the signal. From narrowest to widest: C W, single sideband, AM, F M.

## Idea one: changing the carrier.

The carrier is the radio-frequency sine wave a transmitter generates: the same AC as in any circuit, but at millions of cycles per second. Modulation is any deliberate change to it that a receiver can detect, and turn back into the original information. On and off, stronger and weaker, faster and slower.

C W, continuous wave, is the simplest modulation: Morse code sent by switching the carrier on for each dit and dah, and off between them. It's an interrupted carrier. The name comes from the steady wave being keyed, not from anything continuous about the result.

AM, amplitude modulation: the carrier's strength follows the audio. Trace the peaks of the wave, and the outline, the envelope, has the shape of the speech that made it.

F M, frequency modulation: the carrier's strength stays constant, while its frequency swings above and below the centre, in step with the audio. A louder sound swings it further; a higher-pitched sound swings it faster.

Single sideband, S S B, isn't a fourth kind of change. It's AM with the redundant parts removed, which only makes sense once you look at the frequencies AM actually produces.

## Idea two: sidebands and bandwidth.

A pure carrier sits at one frequency. The moment it's modulated, new frequencies appear beside it: the sidebands. They aren't a side effect; they're where the information is. The radio wave carries your voice as energy at frequencies just above, and just below, the carrier.

Voice for radio is trimmed to about three hundred to three thousand hertz, enough to understand speech. Each mode turns that into a different width on the dial. C W takes about a tenth to half a kilohertz. Upper sideband takes about two point four to three kilohertz, all above the carrier. AM takes six kilohertz. And F M, at five kilohertz deviation, about sixteen. The same message, four widths.

## AM: a carrier and two sidebands.

An AM signal has three parts: the carrier, and two sidebands, one above and one below. Each sideband reaches as far from the carrier as the highest audio frequency. With voice up to three kilohertz, the upper sideband runs to three kilohertz above the carrier, and the lower to three kilohertz below. So AM occupies twice the highest audio frequency: six kilohertz.

AM is simple, but wasteful. Both sidebands carry the same information, mirror images of each other, and the carrier carries none at all. Even at full modulation, the carrier holds two-thirds of the transmitted power. At a hundred percent, each sideband carries a quarter of the carrier's power, so together they add only half as much again.

R B R four, section eleven, also caps AM: "An amateur station transmitting amplitude modulation is limited to no more than a hundred percent modulation." Past that, the envelope collapses to zero on every dip, the audio distorts, and the signal throws energy far outside its six kilohertz.

## S S B: one sideband, no carrier.

Single sideband removes the waste. A balanced modulator suppresses the carrier and passes the two sidebands. Suppressing the carrier alone already puts more of the power into the sidebands, where the information is. A filter then removes one of the two sidebands. What's left is one sideband, upper or lower, usually two to three kilohertz wide: less than half the width of AM.

Because there's no carrier, the R F output follows the audio exactly. With the dial at seven thousand one hundred kilohertz on lower sideband, a single thousand hertz tone goes out at seven thousand and ninety-nine kilohertz. On upper sideband, it would go out at seven thousand one hundred and one. Lower sideband subtracts the audio from the dial frequency; upper sideband adds it. And silence transmits nothing at all.

Three consequences of that design show up on the exam, and on the air.

Tune accurately. The receiver has to reinsert the missing carrier at the right frequency to recover the voice. The question bank's figure is about a hundred hertz. Off by more than that, voices sound high-pitched or growly. S S B is the mode where tuning accuracy matters most.

Peak envelope power. An S S B signal's power rises and falls with the voice, so its power is stated as peak envelope power, P E P: the average power during one R F cycle, at the crest of the modulation envelope. R B R four's limit for Basic holders is five hundred and sixty watts P E P.

And linear amplification. Every stage after the modulator must amplify in proportion: a linear amplifier. A nonlinear one distorts the envelope, and S S B voice through it is unintelligible.

## F M: deviation and width.

In F M, the amount the carrier frequency swings away from its centre is the deviation. A louder input produces a larger excursion, so audio level is set by deviation. Amateur V H F and U H F F M voice, repeaters included, commonly uses five kilohertz.

F M spreads the widest. A widely used estimate, Carson's rule, puts the bandwidth at about twice the deviation plus the highest audio frequency. Twice, five plus three: sixteen kilohertz. That's between ten and twenty kilohertz, the range the exam expects. It's also why F M voice isn't used below twenty-eight megahertz. R B R four allows a maximum bandwidth of six kilohertz on the H F bands below twenty-eight megahertz, then twenty kilohertz on ten metres, and thirty on six and two metres.

F M pays back its bandwidth in quality.

Clean audio from weak signals. F M gives a good signal-to-noise ratio at low signal levels, which suits short-range V H F and U H F work, through repeaters and handhelds.

The capture effect. When two F M signals share a frequency, the receiver tends to demodulate only the stronger one, and suppress the other, rather than mixing them as AM does.

And a close relative. Phase modulation, which shifts the timing of the carrier rather than its frequency directly, is the method most closely related to F M. Some F M transmitters actually generate their signal that way.

## When modulation goes wrong.

Each mode has a characteristic fault, and each one widens the signal, or degrades it. Adjusting a transmitter on the air requires an Amateur Radio Operator Certificate with the right qualification for the band. Before then, these are things to listen for.

S S B: splatter. Too much microphone gain, or too much speech processing, overmodulates the transmitter. The signal distorts, and spreads into the frequencies on either side, interfering with stations nearby. The automatic level control limits audio peaks, so the transmitter isn't overdriven, and the ALC meter is the guide. Set the microphone gain so voice peaks never take it past its range. Overdriven S S B doesn't get louder for long; it gets wider. R B R four requires a station with a voice transmitter to be equipped with "a means of indicating or preventing overmodulation."

F M: overdeviation and underdeviation. Speaking too loudly into the microphone deviates the signal too far, and other stations hear it loud but distorted, though on frequency. Set too low, say two and a half kilohertz into a repeater expecting five, and your audio sounds weak. And if the microphone fails, an F M transmitter keeps sending a carrier with nothing on it: an unmodulated carrier.

C W: chirp. Chirp is a small shift in the transmitter's frequency each time a dit or dah is sent, heard as a "tweep" on every element. It usually means the oscillator's supply voltage sags when the transmitter keys. The fix is a power supply that holds its voltage steady under changing load.

## Matching the receiver to the mode.

A receiver needs a filter about as wide as the signal it's copying. Too wide lets in neighbouring signals and noise; too narrow cuts off part of the signal, and loses information.

For C W: two hundred and fifty or five hundred hertz, centred near eight hundred hertz. Morse is heard as a tone of about eight hundred hertz, and a narrow filter rejects nearby stations.

For S S B: two point four kilohertz, to match the two to three kilohertz of one sideband.

For AM: six kilohertz, for both sidebands, three either side.

And for V H F and U H F F M: wide enough for the whole ten to twenty kilohertz signal, covering the deviation plus the audio.

## Common misconceptions.

"S S B is a kind of F M." It's AM, with the carrier and one sideband removed.

"AM's carrier carries the voice." The carrier carries nothing; the sidebands carry the voice.

"More microphone gain means a stronger signal." Past the ALC limit, it means distortion and splatter.

"F M is better, so use it everywhere." It takes sixteen kilohertz; below twenty-eight megahertz, the limit is six.

And "C W is old, so it's wide." It's the narrowest mode on the air.

## Practice.

Six quick questions. Try each one before the answer.

Question one. Put C W, F M voice, and S S B voice in order, from narrowest to widest.

[pause 4]

C W, S S B, F M.

Question two. Your AM signal's highest audio frequency is three kilohertz. How wide is it?

[pause 3]

Six kilohertz: a sideband three kilohertz each side of the carrier.

Question three. You're on lower sideband at seven thousand one hundred kilohertz, and send a single thousand hertz tone. Where is the R F?

[pause 4]

Seven thousand and ninety-nine kilohertz. Lower sideband subtracts the audio frequency.

Question four. About how wide is an F M voice signal with five kilohertz deviation?

[pause 4]

About sixteen kilohertz, by Carson's rule: twice, five plus three. Between ten and twenty kilohertz.

Question five. Stations say your F M signal is loud and distorted, but on frequency. What's the likely cause?

[pause 4]

Speaking too loudly into the microphone: overdeviation.

Question six. Your C W signal changes frequency slightly on every dit. What's it called, and what helps?

[pause 4]

Chirp. Keep the power supply voltage steady under changing load.

## Quick recap.

Modulation changes a carrier so it carries information: switching it on and off, for C W; varying its strength, for AM and S S B; or varying its frequency, for F M.

Modulating a carrier creates sidebands, and the sidebands carry the information. How far they spread sets the signal's bandwidth.

AM sends a carrier and two sidebands, twice as wide as the highest audio frequency: six kilohertz for voice. R B R four limits it to a hundred percent modulation.

S S B sends one sideband and no carrier, in two to three kilohertz. Lower sideband sits below the dial frequency, and upper sideband above it. Power is measured as P E P, and both amplifiers and tuning have to be accurate.

And in F M, the carrier's frequency swings by the deviation, giving a signal about sixteen kilohertz wide at five kilohertz deviation. It delivers clean audio from weak signals, and the capture effect, but it's too wide for the bands below twenty-eight megahertz.

[pause 1]

Every mode here is built by a chain of oscillators, mixers, filters, and amplifiers, and taken apart again by another. Next comes Transmitters and Receivers, which walks through each stage, and shows how a superheterodyne moves every station to one fixed frequency.

That's the end of Modulation.
