---
title: Digital Modes
source: src/content/radio/digital_modes.md
---

Flux and Filament. Radio, Digital Modes and S D R. Article one: Digital Modes.

[pause 1]

Amateur packet radio began in Canada. In nineteen seventy-eight, after getting authorization from the Canadian government, four members of the Montreal Amateur Radio Club started sending ass-key text, the standard computer character code, over V H F with home-built equipment. Today, most digital operating needs no special hardware at all: a computer's sound card makes audio tones, and an ordinary single sideband transceiver puts them on the air.

Three ideas cover it.

First, digital means agreed values. Sender and receiver agree in advance on a small set of values, so a receiver only has to decide which one it heard.

Second, sound-card modes are audio through S S B. The mode's width is the width of its audio, which is why dozens of F T eight signals fit where one voice goes, and why too much audio splatters.

Third, packet radio asks again. Each packet carries call signs and a check. Digipeaters relay it, and a sender that hears no acknowledgement sends it again.

## Idea one: digital means agreed values.

The exam's definition of digital data is precise: it's information encoded as discrete, pre-agreed values. Analog information is a quantity that can take any value: the voltage from a microphone, or the brightness across a photograph.

Turning one into the other is sampling: measure the analog quantity often enough, and record each measurement as the nearest of the agreed values. An Arduino does exactly this when it reads a sensor, rounding a voltage to one of one thousand and twenty-four steps. Because any analog information can be converted to digital data this way, a digital radio system can carry voice and pictures, not just text.

The agreed values are what let digital signals survive noise. A receiver doesn't need to reproduce the signal exactly, only to tell which of a few values was sent. A noisy tone that's still clearly closer to "mark" than to "space" decodes perfectly, and extra bits added for checking can catch, or even repair, the values that came through wrong.

## Idea two: sound-card modes are audio through S S B.

Most H F digital modes are generated as audio by a program on a computer, fed into a transceiver set to upper sideband. On upper sideband, a thousand hertz tone goes out one kilohertz above the dial frequency. A digital mode is a more carefully shaped set of tones, so whatever width its audio has, its R F signal has too. The narrower the mode, the more conversations share one voice channel.

## Three modes side by side.

The three sound-card modes on the exam trade speed for width, and for how weak a signal they can copy.

R T T Y, radioteletype, is the oldest. It shifts between two tones, mark and space. A typical signal uses a hundred and seventy hertz shift, at forty-five point four five baud, or symbols per second, and needs about two hundred and fifty hertz of receiver bandwidth. Hence the exam's spacing: set up two hundred and fifty to five hundred hertz, centre to centre, from a contact in progress.

P S K thirty-one, phase-shift keying at thirty-one point two five baud, sends live keyboard-to-keyboard chat at about typing speed, by reversing the phase of a single tone. Its signals can sit less than a hundred hertz apart, so at least twenty P S K thirty-one conversations fit in the space of one voice channel.

And F T eight, named for its designers, Franke and Taylor, and its eight-tone frequency-shift keying, sends short, fixed messages: call signs, a signal report, a grid square. Its eight tones at six point two five baud occupy just fifty hertz, and everyone transmits in fifteen-second periods, so a station's clock has to be right to within a second or two.

F T eight's narrow width is why dozens of F T eight contacts can run at once, in the space of a single S S B voice signal: two thousand five hundred hertz holds fifty fifty-hertz slots, side by side. Its slowness is why it decodes so far down. Spending twelve point six four seconds on a seventy-seven bit message, with strong forward error correction, extra bits that let the receiver repair errors on its own, F T eight can copy a signal about twenty decibels below the noise, measured in a two thousand five hundred hertz bandwidth. Wikipedia gives minus twenty-one decibels, and the W S J T X guide puts the decoding threshold around minus twenty. Of F T eight, P S K thirty-one, R T T Y and C W, F T eight works at the lowest signal-to-noise ratio.

## Too much audio splatters.

A sound-card mode needs a linear transmitter: every stage after the sound card must amplify the waveform without changing its shape. In practice, that means keeping the transmit audio below the level where the transmitter's automatic level control starts acting, and turning off any speech compression or processing.

Overdrive it, and the result is the same as an overdriven voice signal: splatter, out-of-channel emissions that land on the stations beside you. Narrow modes make it worse to get wrong, because those neighbours may be only fifty hertz away. An ALC meter that moves on every transmission is the sign of too much audio, not of a healthy signal. To check, ask a local station to confirm your signal is free of splatter. That it decodes proves only that it's readable, not that it's clean.

## Idea three: packet radio asks again.

Packet radio sends data in short blocks, packets, using the AX twenty-five protocol. Every packet carries the sender's call sign, so the station identifies itself in every transmission. A terminal node controller, or T N C, is the modem between the computer and the radio. Today it's often software, such as the open-source Dire Wolf.

A packet's frame has fields for the destination, the source, the digipeaters to go through, the data, and a check. The frame names its route; the acknowledgement closes the loop.

## Digipeaters and networks.

A digipeater, a digital repeater, works like a voice repeater, with one difference: it doesn't repeat everything it hears. A packet's address field can list digipeaters to pass through, and a digipeater retransmits only the packets marked for it, noting in the frame that it has done so.

Chained together, digipeaters and network nodes form a packet network: a way of connecting packet stations, so data can travel farther than any one station can reach. The Automatic Packet Reporting System, APRS, on a hundred and forty-four point three nine megahertz in Canada, is packet radio carrying positions and short messages.

## Automatic repeat request.

Packet's best feature for emergency work is that it knows whether a message arrived. AX twenty-five uses H D L C framing, in which each frame ends with a check value, the frame check sequence, computed from its contents. The receiver recomputes it, and a mismatch means the frame was damaged. A packet that checks out is acknowledged. Automatic repeat request, ARQ, is the rule that closes the loop: if the sender hears no acknowledgement within a set time, it sends the packet again.

The check alone only detects an error; sending again is what corrects it, so the exam counts ARQ as error correction. And since the sender either gets an acknowledgement or runs out of retries, packet gives reliable messaging: guaranteed delivery, or notice of failure. That's why it suits emergency traffic, where a message silently lost is worse than one known to have failed.

F T eight and packet fix errors in opposite ways. F T eight can't stop to ask, so it sends redundant bits up front, and the receiver repairs what it can: forward error correction. Packet sends the data once, and asks again if it fails: ARQ.

## Common misconceptions.

Four ideas that sound right, and aren't.

"Digital modes are a different kind of radio." On H F, most are audio tones through an ordinary S S B transceiver.

"An ALC meter that's working means the audio is right." For a digital mode, ALC action means the audio is too high.

"If they decode me, my signal is clean." A splattering signal can decode perfectly while it interferes with the stations beside it.

And "digital modes are secret." They're published, so anyone can decode them.

## Practice.

Four questions on the three ideas. Try each one before the answer.

Question one. An F T eight signal occupies fifty hertz. Roughly how many could sit side by side in a two thousand five hundred hertz S S B passband, and why does the answer matter?

[pause 5]

About fifty, two thousand five hundred divided by fifty, though fewer in practice, because signals leave gaps. It's why dozens of F T eight contacts can run at once, in the space one S S B voice conversation would take: the mode is narrow.

Question two. You're running P S K thirty-one, and the ALC meter kicks up on every transmission. The stations you're working decode you fine. Is anything wrong?

[pause 5]

Yes. ALC action means the audio is driving the transmitter into limiting, which distorts the waveform and causes splatter onto nearby signals, which may be under a hundred hertz away. Turn the audio down until the ALC stays quiet, and ask a local station to check that your signal is free of splatter. Decoding fine says nothing about that.

Question three. A packet arrives with one bit flipped. What happens under ARQ? And what would F T eight do with a damaged message instead?

[pause 6]

Under ARQ, the receiver's check fails, so it doesn't acknowledge. The sender times out, and sends the packet again. F T eight can't ask again inside its fifteen-second period, so it relies on forward error correction: redundant bits sent with the message let the receiver repair the damage itself.

Question four. Station A can't hear station B directly, but both can hear a digipeater on a hill. The digipeater hears hundreds of packets an hour. Which does it repeat?

[pause 5]

Only the packets addressed through it. A packet's address field lists the digipeaters it should pass through. The digipeater retransmits the ones that name it, and marks them as repeated. It's not a voice repeater that relays everything it hears.

## Quick recap.

Digital data is encoded as discrete, pre-agreed values. Any analog information, voice and pictures included, can be sampled into it, and the receiver only has to tell which value was sent.

Sound-card modes are audio tones from a computer, through an S S B transceiver on upper sideband, so the R F signal is as wide as the audio. R T T Y is two tones a hundred and seventy hertz apart, about two hundred and fifty hertz wide; stay two hundred and fifty to five hundred hertz from a contact in progress. P S K thirty-one signals sit under a hundred hertz apart, at least twenty in a voice channel. And F T eight is fifty hertz wide, uses fifteen-second periods, and works at the lowest signal-to-noise ratio of the four.

Keep the audio below where the ALC acts, and turn off speech processing: too much audio causes splatter. Ask a local station to confirm your signal is free of it.

And AX twenty-five packets carry call signs, a route, and a check. A digipeater retransmits only packets marked for it, and chained stations form a network. ARQ resends anything unacknowledged, which corrects errors and gives guaranteed delivery or notice of failure: the reason packet suits emergencies.

[pause 1]

Every signal in this article is easier to find when you can see the band. Next comes Software-Defined Radio: receivers that sample a slice of spectrum and draw it as a waterfall, where F T eight and packet bursts show up at a glance.

That's the end of Digital Modes.
