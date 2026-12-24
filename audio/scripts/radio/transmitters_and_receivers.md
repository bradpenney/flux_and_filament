---
title: Transmitters and Receivers
source: src/content/radio/transmitters_and_receivers.md
---

Flux and Filament. Radio, Radio Fundamentals. Article six: Transmitters and Receivers.

[pause 1]

Every amateur transceiver, from a pocket handheld to a desktop H F rig, is a chain of a few kinds of stage. Oscillators that make a frequency; mixers that move signals from one frequency to another; filters that pick one signal out; and amplifiers that make it bigger. A transmitter strings them together to build a signal; a receiver strings them together to take one apart. Learn the stages once, and every block diagram reads the same way.

Two ideas carry the article.

First, a transmitter builds its signal in steps: generate a frequency, put the information on it, move it to where it belongs, and amplify it. C W, single sideband, and F M differ mainly in where the information goes in.

Second, a receiver runs the process backwards, with one trick. The superheterodyne converts whatever station you tune to a single fixed intermediate frequency, so the hard work of filtering and amplifying is done once, at one frequency, for every station.

## Idea one: building a signal.

Each transmitter stage is an amplifier, an oscillator, a modulator, a mixer, or a filter, and each one runs on direct current from the power supply. The same building blocks, arranged three ways.

## The C W transmitter.

The simplest transmitter has three stages.

The oscillator generates the carrier, at the frequency that will be transmitted. A variable frequency oscillator, a V F O, can be tuned anywhere in the band. A crystal oscillator is very stable, but fixed to the crystals you own. Either way, an oscillator must be electrically and mechanically stable, or its frequency drifts over time.

The buffer, or driver, sits between the oscillator and the power amplifier, so that changes in the load further down the chain can't pull the oscillator off frequency.

And the power amplifier raises the signal to the transmitter's output power.

The key switches the carrier on and off, which is to say it controls the carrier's amplitude, from full to zero.

## The S S B transmitter.

Single sideband needs more stages, because the signal is built at one fixed frequency, and then moved to the operating frequency.

A speech amplifier comes first. Microphones produce very little power, so the audio is amplified first.

Then a fixed R F oscillator and a balanced modulator. The oscillator produces an R F carrier at a fixed frequency. The balanced modulator combines it with the audio, moving the voice from the audio spectrum to the radio spectrum, while suppressing the carrier.

A sideband filter removes the unwanted sideband. Because the signal is still at the fixed frequency, this filter can be built once, tuned near the fixed oscillator's frequency, rather than having to follow you around the band.

A mixer and V F O. The mixer combines the finished sideband with the V F O's output, and transposes it to the operating frequency. The V F O is where you set the frequency you transmit on.

And the final amplifier raises the power, and usually includes a circuit that protects it from an excessive standing wave ratio. S W R rises when the antenna is badly matched, and sends power back toward the radio.

## The F M transmitter.

In F M, the information goes in at the very start: into the oscillator itself.

The microphone turns air-pressure changes into an electrical signal, which drives the speech amplifier.

The modulator and oscillator. Here's the difference from every other mode: the modulator alters the oscillator's frequency directly. In C W, AM, and S S B, the oscillator stays put, and the information is added later.

A frequency multiplier. A stable oscillator is easier to build at a lower frequency, so many F M transmitters run the oscillator low, and use a multiplier, a stage that produces a useful harmonic, to reach the output frequency. A twelve point two megahertz oscillator multiplied by twelve lands on a hundred and forty-six point four megahertz, and the deviation is multiplied along with it.

And the power amplifier: the last stage, and the one that draws the most power from the supply.

## Where the power goes.

No amplifier converts all the D C it draws into R F. Its efficiency is the ratio of R F output to D C input, and the rest leaves as heat.

A final stage drawing two hundred watts of D C, and delivering a hundred and twenty-five watts of R F, is sixty-two and a half percent efficient. The other seventy-five watts warm its heat sink. That heat is why many transmitters carry heat sinks and fans, and why R B R four can state a power limit either way: as D C input, or as R F output.

## Idea two: the superheterodyne receiver.

A receiver's first job is to pick one weak signal out of everything the antenna delivers. Building a sharp filter that can be tuned across a whole band is hard. The superheterodyne receiver avoids the problem. It moves every station to one fixed intermediate frequency, the I F, where a fixed, sharp filter and a high-gain amplifier wait. Every station is moved to the same four hundred and fifty-five kilohertz, so one filter and one amplifier serve them all.

Follow a signal on three point five four oh megahertz through the receiver.

The antenna converts the passing electromagnetic wave into a tiny electrical current.

The R F amplifier, the front end, increases the receiver's sensitivity. It has to add as little noise of its own as possible, which matters most on V H F and above, where there's little natural noise to hide it.

The mixer and local oscillator. The mixer combines the signal with the local oscillator, and the oscillator's frequency is what decides which station you receive. Turning the tuning knob moves the oscillator.

The I F filter provides most of the receiver's selectivity, rejecting signals on adjacent channels.

The I F amplifier provides most of the receiver's gain, delivering the final signal power to drive the detector.

The detector recovers the original information from the I F. For S S B and C W, it's a product detector, which mixes the I F with a beat frequency oscillator, a B F O, to replace the missing carrier. For F M, a limiter first removes amplitude variations, and a discriminator turns the frequency swings back into audio.

And the A F amplifier raises the recovered audio to drive the speaker. The volume control is here, and so is the F M squelch, and any audio band-pass filter.

## The mixer's arithmetic.

A mixer's output contains the sum and the difference of the two frequencies fed into it. The I F filter keeps one, and discards the rest.

With a four hundred and fifty-five kilohertz I F, and the local oscillator running above the received frequency, the oscillator must sit four hundred and fifty-five kilohertz higher: three point five four oh, plus point four five five, is three point nine nine five megahertz. The difference, three point nine nine five minus three point five four oh, is point four five five megahertz: the I F. The sum, seven point five three five, is filtered out.

Retune the oscillator to four point four five five megahertz, and a station on four megahertz lands on the same I F instead. The oscillator chooses which station lands on the I F. The mixer is also what allows detection to work at a single frequency, whatever frequency you're receiving.

## The image: a second station on the same I F.

The mixer's arithmetic has a catch. A mixer only cares about the difference from its oscillator, and there are two frequencies four hundred and fifty-five kilohertz away from three point nine nine five megahertz: the three point five four oh station below it, and four point four five oh above it.

A signal on four point four five oh megahertz therefore lands on the I F just as neatly as the station you tuned. It's called the image, and it always sits twice the I F away from the wanted signal, on the far side of the oscillator. Here, that's nine hundred and ten kilohertz above three point five four oh.

Once the image reaches the I F, nothing downstream can tell it apart from the station you want. The I F filter passes it, the I F amplifier amplifies it, and you hear it. The only place to stop it is ahead of the mixer. That gives the R F amplifier's tuned circuits a second job, besides gain and low noise: they're the receiver's image rejection.

A strong station on the image frequency that gets through is heard nine hundred and ten kilohertz from where it's really transmitting. On S S B, it also arrives with its sideband flipped, so an upper sideband image needs the receiver's lower sideband setting to make sense: a useful clue that the signal isn't really on the dial frequency.

The difficulty is that nine hundred and ten kilohertz is close. Take a single tuned circuit at three point five four megahertz with a loaded Q, its sharpness, of twenty, an illustrative value. It knocks a four point four five oh megahertz signal down by only about nineteen decibels, and the higher the band, the smaller that gap is as a fraction of the frequency.

The cure is to choose a higher I F. Many H F receivers convert first to an I F well above the H F bands. With a first I F of, say, forty-five megahertz, the oscillator sits at forty-eight point five four megahertz, and the image moves to ninety-three point five four: out in the F M broadcast band. There, a five-pole low-pass filter cut off at thirty megahertz, ahead of the mixer, stops it about forty-nine decibels down.

A wide filter at a high I F can't give S S B or C W selectivity, though, so these receivers mix a second time, down to a low I F where narrow filters are practical. That's a dual-conversion receiver: a high first I F for image rejection, and a low second I F for selectivity.

## The noise between F M signals.

Tune an F M receiver to an empty channel, and it roars. With no signal to work on, the very large gain of the stages ahead of the discriminator amplifies their own noise, and the discriminator turns it into a rush of sound. The squelch circuit, in the A F amplifier, mutes the audio until a real signal arrives.

## Measuring a receiver.

Three numbers describe how good a communications receiver is.

Sensitivity: the weakest R F input that still gives a stated signal-to-noise ratio. Lower is better.

Selectivity: how well it rejects signals close to the one you want, set mainly by the I F filter.

And dynamic range: how well it copes with very strong and very weak signals at the same time, without being overloaded by the strong ones.

Two features help the operator. Automatic gain control, AGC, turns the gain down for strong signals and up for weak ones, limiting the change in volume as signals vary. And the waterfall display on a modern receiver plots signals across the band: frequency left to right, amplitude as brightness, scrolling down over time.

## Common misconceptions.

"The tuning knob tunes a filter to the station." In a superheterodyne, it moves the local oscillator. The filter stays put, at the I F.

"The I F filter and the sideband filter follow your frequency." Both sit at fixed frequencies; that's the point of the design.

"The I F filter rejects every unwanted signal." Not the image. It arrives at the I F already, so only the front end, ahead of the mixer, can stop it.

"Every transmitter modulates the oscillator." Only F M does. C W, AM, and S S B add the information after the oscillator.

And "a hundred watt transmitter draws a hundred watts." Its final stage alone draws considerably more; the difference is heat.

## Practice.

Seven quick questions. Try each one before the answer.

Question one. A superheterodyne receiver has a four hundred and fifty-five kilohertz I F, with the local oscillator above the signal. Where must the oscillator be, to receive three point five four oh megahertz?

[pause 5]

Three point five four oh plus point four five five: three point nine nine five megahertz.

Question two. Which stage of a superheterodyne provides most of the gain, and which most of the selectivity?

[pause 4]

The I F amplifier provides most of the gain, and the I F filter most of the selectivity.

Question three. In an S S B receiver, what does the beat frequency oscillator do?

[pause 4]

Its signal is mixed with the I F to recover the modulation, replacing the carrier that S S B suppressed.

Question four. Why does a C W transmitter put a buffer stage after its oscillator?

[pause 4]

To stop changes in the load from shifting the oscillator's frequency.

Question five. How is an F M transmitter's oscillator different from those in C W, AM, and S S B transmitters?

[pause 3]

The modulator alters its frequency.

Question six. A final stage draws two hundred watts of D C, and delivers a hundred and twenty-five watts of R F. What happened to the other seventy-five watts?

[pause 4]

It was dissipated as heat. The stage is sixty-two and a half percent efficient.

Question seven. A receiver with a four hundred and fifty-five kilohertz I F, and its local oscillator above the signal, is tuned to seven point one oh oh megahertz. Where are the oscillator and the image, and which stage has to reject the image?

[pause 8]

The oscillator is at seven point one oh oh plus point four five five: seven point five five five megahertz. The image is another four fifty-five above that: eight point oh one oh megahertz, twice the I F above the signal. Only the R F stage's tuned circuits, ahead of the mixer, can reject it. Once it's mixed to the I F, the I F filter passes it.

## Quick recap.

In a C W transmitter, an oscillator at the transmitted frequency feeds a buffer, then a power amplifier, and the key switches the carrier on and off. Whatever sets the frequency, crystal or V F O, must not drift.

In an S S B transmitter, a speech amplifier raises the microphone's signal, a balanced modulator and sideband filter make one sideband at a fixed frequency, and a mixer with a V F O moves it to the operating frequency. The final amplifier usually protects itself against high S W R.

In an F M transmitter, the modulator shifts the oscillator's frequency, and a multiplier can use a harmonic to reach the output frequency. The power amplifier draws the most power of any stage.

A superheterodyne receiver amplifies the signal, then a mixer and local oscillator convert every station to one fixed intermediate frequency, where filters and amplifiers do most of the work. The image, twice the I F away, has to be stopped before the mixer, which is why many receivers use a high first I F, and then convert a second time.

And S S B and C W are recovered by a product detector with a beat frequency oscillator, and F M by a limiter followed by a discriminator. Squelch silences an F M receiver's noise when no signal is present.

[pause 1]

That completes Radio Fundamentals. The signal a transmitter builds has to leave through an antenna and a feedline. Next comes Feedlines, the first article in Antennas and Feedlines.

That's the end of Transmitters and Receivers.
