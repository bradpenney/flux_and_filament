---
title: Decibels
source: src/content/radio/decibels.md
---

Flux and Filament. Radio, Radio Fundamentals. Article two: Decibels.

[pause 1]

A transmitter makes a hundred watts. The coax loses some of it, an amplifier adds some, the antenna focuses it, the path to a distant station loses almost all of it, and that station's receiver picks up a faint signal of a few hundred-billionths of a milliwatt. Writing that chain in watts means multiplying and dividing numbers that span twelve powers of ten. Writing it in decibels means adding and subtracting small numbers.

Two ideas make that work.

First, a decibel is a ratio, not an amount. It says how many times bigger or smaller one power is than another, on a scale where equal steps are equal multiplications.

Second, on that scale, multiplying becomes adding. Gains and losses in a chain simply add up in decibels. Two anchors, plus three decibels doubles power, and plus ten multiplies it by ten, are enough to work out most decibel problems by hand. And two fixed values, two point one five decibels for a dipole, and six decibels per S unit, cover the rest.

## Idea one: a ratio, not an amount.

The decibel compares two powers. The definition is ten times the base-ten logarithm of their ratio.

The logarithm counts powers of ten. A ratio of ten is one power of ten, so ten decibels. A ratio of a hundred is two, so twenty decibels. A ratio of a thousand is thirty decibels. A ratio of two works out to three point oh one decibels, which everyone rounds to three. So "ten decibels of gain" doesn't say how many watts you have. It says you have ten times as many as you started with, whatever that was.

Gains are positive, and losses negative. Plus three decibels doubles the power; minus three halves it. Zero decibels means no change.

The two anchors: plus three is times two, and plus ten is times ten. Everything else is built from them, because adding decibels multiplies ratios. Six decibels is three plus three, so two times two: times four. Nine decibels is three plus three plus three: times eight. Thirteen is ten plus three: times twenty. And twenty decibels is ten plus ten: times a hundred. Every step up multiplies the power; every step down divides it.

Why radio uses it. Real signals span enormous ranges. A transmitter's hundred watts, and a strong received signal on H F, one reading S nine on the receiver's signal-strength meter, differ by about a hundred and twenty-three decibels: a number you can hold in your head.

## When the decibel has a reference.

A decibel on its own is a ratio. Add a fixed reference, and it becomes an amount. The most common is d B m, decibels relative to one milliwatt. Zero d B m is one milliwatt, plus thirty d B m is one watt, and plus fifty is a hundred watts. Receivers deal in negative d B m. The S meter standard of the International Amateur Radio Union's Region one puts S nine on the H F bands at minus seventy-three d B m: about fifty billionths of a milliwatt. A strong signal, next to the faint one at the start.

Voltages compare differently. Power goes as the square of voltage, so the decibel for a voltage ratio uses twenty instead of ten. Doubling the voltage is six decibels, because it quadruples the power.

## Idea two: chains add up.

A station is a chain: transmitter, maybe an amplifier, a feedline, an antenna. In watts, each stage multiplies or divides. In decibels, each stage adds or subtracts. With several stages, add their decibels first, then convert once, at the end.

Two exam-style examples.

An amplifier on a handheld. A nine decibel amplifier is three plus three plus three, so times eight. A two watt handheld becomes sixteen watts.

And a lossy feedline. A feedline with six decibels of loss is minus three, minus three: divided by four. A hundred watt transmitter delivers twenty-five watts to the antenna. Three-quarters of the power warms the coax.

The same reasoning runs backward. An amplifier that takes five watts to fifty multiplies by ten, so its gain is ten decibels. Going from one watt to two is three decibels, and so is going from a hundred watts to two hundred: the decibel cares only about the ratio. A device marked "Gain equals ten d B" is most likely an amplifier. An antenna's gain is usually quoted in d B i or d B d, which come later.

The Canadian rules use the same idea. R B R four, section ten point one, says an amplifier installed at an amateur station "shall not be capable of exceeding by more than three decibels" the power limits for your qualification. It may be built to reach no more than twice the limit.

## S meters: decibels on your receiver.

Most receivers have a signal-strength meter, the S meter, scaled in S units from S one to S nine, then in decibels over S nine.

The IARU Region one standard sets one S unit at six decibels: a factor of four in power. The exam assumes it, though plenty of real receivers are calibrated loosely. That gives quick answers.

Drop from a hundred watts to twenty-five, divided by four, minus six decibels, and the other station's meter drops one S unit, from S nine to S eight.

To go from S eight to S nine, you need plus six decibels: four times the power.

Drop from two hundred watts to twenty, divided by ten, minus ten decibels, and "ten d B over S nine" becomes S nine.

From a hundred and fifty watts to fifteen, also minus ten decibels: "twenty over S nine" becomes "ten over S nine".

And from a hundred watts to a tenth of a watt, divided by a thousand, minus thirty decibels: "thirty over S nine" becomes S nine.

That last one is a courtesy lesson as much as arithmetic. A local station reading you thirty decibels over S nine on two metre simplex, direct without a repeater, would hear you perfectly well at a tenth of a watt. The extra ninety-nine point nine watts only spreads your signal further, over everyone else on the frequency.

## Antenna gain: d B i and d B d.

An antenna can't create power, but it can concentrate it in some directions, at the expense of others. Its gain is the ratio of its strongest signal to that of a reference antenna, and the reference is part of the unit. The same antenna has two gain figures, two point one five decibels apart.

d B i compares the antenna with an isotropic radiator: an ideal point that radiates equally in every direction. It can't be built, but it's the cleanest reference.

d B d compares it with a half-wave dipole. An ideal dipole has two point one five decibels of gain over isotropic, so d B i equals d B d plus two point one five. An antenna quoted at four point one d B i has about two decibels of gain over a dipole.

And two antennas, twice the power. Stacking two identical antennas, correctly phased, fed so their signals add in step, ideally doubles the forward gain: plus three decibels. Two ten d B i Yagis stacked give about thirteen d B i.

## Common misconceptions.

"Ten decibels is ten times louder." It's ten times the power. Your ear judges it as roughly twice as loud.

"A decibel is a unit of power." A plain decibel is a ratio. Only with a reference, such as d B m, does it become an amount.

"Doubling from a hundred watts to two hundred gains more than doubling from one watt to two." Both are three decibels.

"Antenna gain adds power." It redirects power. What's gained in one direction is lost in others.

And "d B i and d B d are interchangeable." The same antenna reads two point one five higher in d B i.

## Practice.

Six quick questions. Try each one before the answer.

Question one. You double your transmitter's output. How many decibels is that?

[pause 3]

Plus three decibels.

Question two. What change in power gives a six decibel increase?

[pause 3]

Times four. Six decibels is three plus three, so two times two.

Question three. Your transmitter makes a hundred watts, and your feedline loses six decibels. How much reaches the antenna?

[pause 4]

Twenty-five watts. Minus six decibels is divided by four.

Question four. You add a nine decibel amplifier to a two watt handheld. What's the output?

[pause 4]

Sixteen watts. Nine decibels is three plus three plus three: times eight.

Question five. You're heard at twenty decibels over S nine with a hundred and fifty watts. What will the other station read if you drop to fifteen watts?

[pause 5]

Ten decibels over S nine. A hundred and fifty watts to fifteen is divided by ten, or minus ten decibels.

Question six. An antenna has a gain of four point one d B i. What's its gain over a half-wave dipole?

[pause 4]

About two decibels, d B d: four point one minus two point one five.

## Quick recap.

A decibel compares two powers: ten times the logarithm of their ratio. It describes a ratio, not an amount.

Adding three decibels doubles the power, and adding ten multiplies it by ten. Negative decibels divide, so minus three halves the power, and minus six leaves a quarter.

For a chain of gains and losses, add the decibels of every stage, and convert to watts once, at the end.

A fixed reference turns a ratio into an amount. d B m is relative to one milliwatt, d B i to an isotropic radiator, and d B d to a half-wave dipole. Since a dipole has two point one five decibels of gain over isotropic, d B i equals d B d plus two point one five.

And by the IARU standard, one S unit is six decibels, four times the power. Above S nine, the meter reads in decibels over S nine instead.

[pause 1]

Decibels measure how much of a signal survives a chain. The next question is why parts of that chain treat different frequencies differently. Next comes Reactance and Impedance, which puts numbers on how coils and capacitors respond to each frequency.

That's the end of Decibels.
