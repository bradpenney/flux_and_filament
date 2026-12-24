---
title: Why Interference Happens
source: src/content/radio/why_interference_happens.md
---

Flux and Filament. Radio, Station and Safety. Article three: Why Interference Happens.

[pause 1]

A transmitter that works perfectly can still put a buzz in a neighbour's speakers, lines across a television picture, or garbled voices on a frequency its owner never touched. Interference complaints are a common way for an amateur station to come to the neighbours' attention, and nearly all of them come down to one of a handful of mechanisms.

Every interference problem has three parts: a source, the transmitter; a path, the air, or the wires that carry R F from one to the other; and a victim, whatever misbehaves. This article asks one question of every case: which of the three is at fault? That answer decides where the fix goes, and the next article applies the fixes.

Idea one: the signal is wrong. The transmitter puts energy on frequencies it isn't using, and the fault is at the source.

Idea two: the signal is right, but too strong. A clean signal reaches equipment that can't ignore it, and the fault is at the victim. Two families of fault, and each is fixed where it lives.

## Idea one: the signal is wrong.

A transmitter is supposed to occupy only the frequencies its mode needs. The International Telecommunication Union's Radio Regulations call that the necessary bandwidth: "just sufficient to ensure the transmission of information at the rate and with the quality required." Anything outside it is an unwanted emission, and the regulations split those into two kinds, by where they come from.

Out-of-band emissions sit "immediately outside the necessary bandwidth", and result "from the modulation process": the signal's own edges, spread too wide.

Spurious emissions are outside the necessary bandwidth, and their level "may be reduced without affecting the corresponding transmission of information." They include harmonics, parasitic oscillations, and the products of mixing. A spurious emission carries nothing useful, so, as the definition says, it can be reduced without affecting the wanted transmission.

## Harmonics.

Harmonics are whole-number multiples of a frequency. Every amplifier makes some, because no amplifier is perfectly linear. Wherever the output stops being an exact scaled copy of the input, new frequencies appear, at two, three, four times the original. A transmitter's output filter is there to keep them tens of decibels below the signal, and it usually does.

They become a problem in two ways. The filter can fail or be bypassed. Or a stage can be overdriven: pushed with more input than it can handle, so it clips the tops of the waveform, and the harmonics grow. Excessive drive to the power amplifier is the classic cause.

The arithmetic is how you recognize one. A transmitter on the fifteen metre band, at twenty-one point two megahertz, has its third harmonic at three times twenty-one point two: sixty-three point six megahertz, inside V H F television channel three, which runs from sixty to sixty-six megahertz. The fourth harmonic lands in channel six, and the fifth in the F M broadcast band.

A complaint that names one or two channels, only while you're on one band, is the signature of a harmonic. Harmonics also land on other amateurs. A signal on seven point one megahertz has its second harmonic at fourteen point two, and its third at twenty-one point three, both inside amateur bands, where another station can hear you on a frequency you never tuned to.

## Splatter and flat-topping.

Splatter is an overmodulated single sideband signal that spreads into its neighbours. It's the textbook out-of-band emission. One more name for the same fault is worth knowing: flat-topping. A linear amplifier driven past its limit can't make its voice peaks any bigger, so it flattens them, and that clipping is exactly the non-linearity that spreads the signal. The usual cause is too much microphone gain, and the automatic level control meter, the ALC meter, is the guide to setting it.

## Key clicks.

Morse code switches a carrier on and off. If it switches too abruptly, the signal splashes far beyond the few hundred hertz a C W signal needs. The sharp edges are the problem: a fast change in amplitude is, in frequency terms, a wide spread of energy. A distant receiver hears it as a click on each dit and dah, far up and down the band.

Take one sixty millisecond dit, at twenty words per minute. Keyed with hard edges, it's only thirty-nine decibels down five hundred hertz from the carrier, and stays high out past one and a half kilohertz. With edges shaped to five milliseconds, it's seventy decibels down at the same spot. Same Morse, same power.

The cure is to round the edges. A transmitter's keying filter stretches each rise and fall to a few milliseconds, which costs nothing in readability, and drops the energy five hundred hertz away by about thirty decibels. When a transmitter that used to be clean starts clicking, check the keying filter, and check the stages after it too: an amplifier driven into clipping squares the rounded edges off again.

A second, separate kind of click stays local. The key's contacts make and break a circuit, and a small spark at the contacts radiates broadband noise that can be heard nearby. That one is a source fault too, cured at the key.

## Parasitic oscillations.

An amplifier is meant to amplify. Give it unwanted positive feedback, some of its output finding its way back to its input in the right phase, and it becomes an oscillator instead, generating a signal of its own. These parasitic oscillations can appear above or below the operating frequency. An H F amplifier oscillating somewhere in V H F is a common case, and they can be strong. Amplifiers carry small parasitic suppressors, a resistor and coil that soak up energy at the unwanted frequency, for exactly this reason.

## Shielding: why the covers stay on.

A transmitter's metal case is part of its filtering. Inside, oscillators, mixers, and multipliers generate all kinds of frequencies on their way to the one you want, and the output filter only cleans what goes out the antenna connector. Take the cover off, and those internal signals radiate directly, as spurious emissions, before any filter can touch them. The same goes for a handheld whose shielding is damaged. Another station complaining that you're interfering near your frequency points at spurious emissions.

The case also stands between you and the voltages inside. A solid-state hundred watt transceiver runs from thirteen point eight volts, but can deliver an R F burn from its output stage. A vacuum-tube linear amplifier runs its tubes at thousands of volts, enough to kill, and its filter capacitors can hold that charge long after the power switch is off. Never operate with a cover removed, and leave the inside of tube equipment to someone trained to discharge it safely.

Every fault in this section starts at the sending station, inside the transmitter or at its key, so every cure does too. The second family is different: the transmitter is clean, and it's still the cause.

## Idea two: the signal is right, but too strong.

A clean signal can still cause trouble if it arrives strongly enough. Field strength falls off with distance. The power spreads over an ever larger sphere, so the power per square metre falls with the square of the distance, the inverse-square law, and the field strength, in volts per metre, falls in direct proportion to it. Double the distance, and the field halves: six decibels less. Next door, a neighbour's electronics may sit in a field thousands of times stronger than anything they were designed for.

A rough number makes the point. In the far field, the field strength from an antenna is about the square root of thirty, times the power in watts, times the antenna's gain as a plain ratio, all divided by the distance in metres. A half-wave dipole's gain is one point six four.

For a hundred watts into a dipole, the top works out to the square root of four thousand nine hundred and twenty, about seventy. So the field is about seven volts per metre at ten metres, and three and a half at twenty. I S E D uses one point eight three volts per metre as the line for broadcast receivers, in its Electromagnetic Compatibility Advisory Bulletin, EMCAB two. This station crosses that line at about thirty-eight metres. The formula is only an estimate closer than a wavelength or so, but no correction turns a neighbour's house into a weak-signal location.

What a strong signal does depends on where it gets in.

## Overload.

A receiver's first stages, its front end, are built to handle microvolts. A strong signal nearby, even one far from the frequency the receiver is tuned to, can push the first amplifier or mixer out of its linear range, and then the receiver behaves badly across the board. This is fundamental overload: the transmitter's own, intended signal, too strong for the victim.

Its signature is that it doesn't care about frequency. Change bands, and the television still shows lines; the interference follows you to every band you use. Contrast that with a harmonic, which hits one channel, from one band.

## Desensitization.

Desensitization, or desense, is overload's quieter form. A strong signal near the receiver's frequency makes the receiver turn its gain down, through its automatic gain control, its AGC, or by compressing its front end. And every weak signal disappears along with it. Nothing new is heard; things just go quiet.

Two stations operating near each other on the same band show it best. At a club field day, a C W station and an S S B station on the same band, a few metres apart, will desense each other's receivers every time either transmits. Two mobile stations talking through a repeater can lose each other the same way as they pull up side by side: each one's transmitter is now strong enough at the other's receiver to swamp it.

## Intermodulation.

When a device isn't linear, two signals going in don't just come out louder. They mix, producing new frequencies at their sums and differences: the same process a superheterodyne's mixer uses on purpose. Intermodulation, or intermod, is that mixing happening where nobody wants it.

The troublesome products are usually the third-order ones, at twice one frequency minus the other. They land close to the original signals, often right where a receiver is listening.

Take two land-mobile transmitters, at one fifty-two point four eight and one fifty-eight point seven oh megahertz. Both are outside the two metre amateur band, which runs from a hundred and forty-four to a hundred and forty-eight. Mixed in an overloaded receiver, twice the first minus the second gives one forty-six point two six megahertz, right in the band. What you hear is a jumble of both stations' audio, with their different modulations, on a frequency neither of them uses.

It often starts the day a handheld is connected to a big outside antenna. The antenna's gain delivers both signals strongly enough to overload a front end that coped with its rubber duck.

The mixing doesn't have to happen in a receiver at all. A corroded joint in a fence, a gutter, or a tower acts as a crude diode, and two strong signals reaching it can mix there and re-radiate the product. Hams call it the "rusty bolt effect": intermodulation outside the radio.

## Audio rectification.

Some victims have no radio in them at all. A stereo amplifier, a public address system, a telephone, or a set of computer speakers can still reproduce an amateur's transmission, because every transistor and diode contains a junction, and a junction is a diode. R F picked up by a speaker lead or a microphone cable reaches the first junction it meets, which rectifies it. It passes the R F one way more than the other, and recovers the signal's envelope, the outline traced by the peaks of the R F wave as its strength changes: the same job a crystal radio's detector does.

What the victim hears depends on the mode.

S S B has an envelope that follows the speech, so out comes distorted, muffled speech.

C W is a carrier switched on and off, so out comes on-and-off clicking or humming, in time with the Morse.

And F M has a constant envelope. Rectified, it's a steady D C shift that a speaker doesn't reproduce, so it's heard mostly as a thump when the transmitter keys up and down.

Two clues identify it. The transmission is heard in a device with no R F circuitry at all, or heard across the whole dial of a radio receiver, because it isn't being received through the tuner. And turning the volume down doesn't help when the R F enters after the volume control, typically at the power amplifier, through the speaker leads.

The leads are the reason. A pair of speaker wires several metres long is an antenna: a few metres is a sizeable fraction of a wavelength at H F. A quarter wave on the ten metre band is about two point six metres. The way R F travels on those wires decides what will stop it, and that's where the cures begin.

## The path: how R F gets in.

Between source and victim, R F takes one of two routes. Radiated: through the air, straight into the victim's antenna, its circuit boards, or its leads acting as antennas. Or conducted: along a wire. A signal picked up on one cable travels into the equipment it plugs into, and the AC power wiring carries R F from room to room.

On cables, R F travels in two ways, which the cures treat differently. Differential mode is the normal way signals travel on a pair: equal and opposite currents on the two conductors. Common mode is the same current flowing the same direction on every conductor at once, the whole cable acting as one wire. Pickup on speaker leads, telephone cords, and power cords is mostly common mode, which is why a ferrite choke around the whole cable so often works.

## The first question: when does it happen?

Every mechanism in this article leaves a different fingerprint, and the fastest way to tell them apart is to ask when the interference happens. It's the question to ask before touching anything, because its answer says whether to work on your own station, or on the victim.

If it happens whenever you transmit, on every band, it's overload or audio rectification. The victim is too sensitive, so fix it there.

If it's on one band and one channel only, it's a harmonic or spurious emission, and the transmitter is at fault.

If it's near another station on the same band, it's desensitization, cured by distance and filtering at both ends.

And if it's a blend of other signals, it's intermodulation, cured by a filter ahead of the receiver.

That explains the television at the start. A neighbour's television shows lines whenever you transmit, on any band: overload, a victim problem, and a high-pass filter at the T V is the first thing to try. The lines appear on channel three only while you're on fifteen metres: a harmonic, a source problem, and the filter belongs at your transmitter.

## Common misconceptions.

"If my signal is clean, interference isn't my concern." A clean signal still causes overload and audio rectification. The fix may belong at the victim, but the conversation with the neighbour is still yours.

"Interference on every band means my transmitter is dirty." The opposite. Interference that follows you from band to band points at the victim's overload. A dirty transmitter usually shows on specific frequencies.

"Harmonics are a sign of a broken transmitter." Every transmitter makes them. A working one keeps them far enough down not to matter.

"Intermod is someone else transmitting on my frequency." No one is on that frequency. The signal is made in the receiver, or in a rusty joint, from two strong signals elsewhere.

And "equipment with no radio in it can't pick up radio." Any junction is a detector, and any long lead is an antenna.

## Practice.

Six quick questions. Try each one before the answer.

Question one. You're transmitting on twenty-eight point four megahertz. Which harmonic might show up in T V channel two, from fifty-four to sixty megahertz, and at what frequency?

[pause 5]

The second harmonic, at fifty-six point eight megahertz: twice twenty-eight point four.

Question two. A neighbour's stereo buzzes whenever you transmit, and switching from forty metres to twenty to fifteen makes no difference. Source fault or victim fault? And which mechanism?

[pause 5]

A victim fault. Interference that follows you to every band isn't a harmonic. In an audio system with no tuner, it's audio rectification; in a receiver or television, overload.

Question three. Strong transmitters at one forty-five point four oh and one forty-six point one oh megahertz are both near your receiver. Where are the two third-order intermodulation products?

[pause 8]

Twice one forty-five point four, minus one forty-six point one, gives one forty-four point seven oh megahertz. And twice one forty-six point one, minus one forty-five point four, gives one forty-six point eight oh. Both are in the two metre band, which is why intermod is so often heard on amateur frequencies.

Question four. You move an antenna from fifteen metres to thirty metres away from a neighbour's house. What happens to the field strength there, in volts per metre, and in decibels?

[pause 5]

It halves: six decibels less. Field strength falls in proportion to distance, and power density with its square, so doubling the distance halves the field.

Question five. A distant station reports clicks far either side of your C W signal, and your keying filter checks out fine. Where do you look next, and why?

[pause 5]

The stages after the keying filter. An overdriven or clipping amplifier squares the shaped edges off again, and sharp edges are what spread the signal.

Question six. Two stations at a field day are both on twenty metres, one on C W and one on S S B, a few metres apart. The S S B operator loses weak stations every time the C W station keys. What's happening, and is either transmitter at fault?

[pause 5]

Desensitization. The C W signal is so strong at the S S B receiver that it cuts the receiver's gain. Neither transmitter needs to be dirty; the fix is distance and filtering.

## Quick recap.

Every interference problem has a source, a path and a victim. Working out which one is at fault comes before fixing anything.

Out-of-band emissions, such as splatter and key clicks, come from the modulation. Spurious emissions, such as harmonics, parasitics and mixing products, fall outside the signal altogether. Both are fixed at the transmitter.

Harmonics are whole-number multiples of the operating frequency, and an overdriven stage makes more of them. Interference on one T V channel, only while you're on one band, points to a harmonic.

Overload is a clean signal too strong for a receiver's front end, and it follows you to every band. Desense is its quieter form, where weak signals simply vanish.

When two strong signals mix in a non-linear device, often producing twice one frequency minus the other, a third signal appears that neither station sent.

And equipment with no radio in it can still pick up R F on its leads, and detect it at a semiconductor junction. S S B comes out as muffled speech, and C W as clicks or hum, and the volume control can't help when the R F gets in after it.

[pause 1]

Knowing where the fault lives is half the job. Next comes Curing Interference, which puts the fixes in place: low-pass filters at the transmitter, high-pass and band-pass filters at the victim, ferrite chokes on leads, and the step-by-step way to work through a complaint with a neighbour.

That's the end of Why Interference Happens.
