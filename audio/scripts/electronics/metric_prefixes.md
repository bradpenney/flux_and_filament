---
title: "Metric Prefixes: Milli, Micro, Kilo, Mega, and the Rest"
source: src/content/electronics/metric_prefixes.md
---

Flux and Filament. Electronics, Circuit Foundations. Article three: Metric Prefixes. Milli, Micro, Kilo, Mega, and the Rest.

[pause 1]

A multimeter measuring the current through an L E D reads zero point oh two five on its amps setting. Turn the dial to milliamps, and it reads twenty-five point oh. Turn it to microamps, and it reads twenty-five thousand. Nothing in the circuit changed. The same current is flowing; only the way of writing it moved.

Electronics deals in quantities from a few millionths of a millionth, a small capacitor, to billions, a Wi-Fi signal's frequency. So it relies on the metric system's prefixes to keep the numbers readable. Two ideas cover all of it.

First, a prefix is a multiplier stuck to a unit. "Kilo" means a thousand, so four point seven kilohms is four point seven times a thousand ohms. The prefixes electronics uses go up and down in steps of a thousand.

Second, converting is sliding the decimal point, three places per step. Switch to a unit a thousand times smaller, and the number gets a thousand times bigger, because the amount itself never changes.

By the end, the three meter readings will be obviously the same thing, and so will the markings printed on real resistors and capacitors.

## Idea one: a prefix is a multiplier.

A metric prefix is a short word, or a single letter, in front of a unit, that multiplies it by a fixed amount. Kilo, written as a small k, means a thousand, so a kilometre is a thousand metres, and a kilohm is a thousand ohms. Milli, a small m, means a thousandth, so a millimetre is a thousandth of a metre, and a milliamp is a thousandth of an amp. The same prefixes work on every unit: volts, amps, ohms, watts, hertz, farads.

The prefixes are defined internationally, in the International System of Units. The ones electronics uses step up and down by a factor of a thousand each time. Picture a staircase, each step a thousand times smaller than the one before.

Giga, a capital G, is a billion: ten to the ninth. Two point four gigahertz Wi-Fi.

Mega, a capital M, is a million: ten to the sixth. Seven point oh four oh megahertz on a radio dial.

Kilo, a small k, is a thousand: ten cubed. A four point seven kilohm resistor.

Then the unit itself, with no prefix. A one and a half volt cell.

Milli, a small m, is a thousandth: ten to the minus three. A twenty milliamp L E D.

Micro, the Greek letter mu, is a millionth: ten to the minus six. A ten microfarad capacitor.

Nano, a small n, is a billionth: ten to the minus nine. A hundred nanofarad capacitor.

And pico, a small p, is a millionth of a millionth: ten to the minus twelve. A forty-seven picofarad capacitor.

One prefix breaks the pattern: centi, a hundredth, ten to the minus two. It's everywhere in daily life, as centimetres, and almost nowhere in electronics.

## Case matters.

The symbols are case-sensitive, and some pairs differ only by case.

A small m and a capital M are a billion times apart. One milliohm is a thousandth of an ohm; one megohm is a million ohms.

Kilo is a lowercase k. A capital K is the symbol for the kelvin, a unit of temperature, though part markings often use a capital K anyway, as later in this article.

And mu, the Greek letter, isn't on most keyboards, so it's often typed as a plain letter u. "Ten u F" means ten microfarads.

## Powers of ten, and engineering notation.

The power of ten is the same idea in a different form. Ten cubed means ten times ten times ten, a thousand, and ten to the minus three means one divided by a thousand. So four point seven kilohms can also be written four point seven times ten cubed ohms, and a calculator shows it as "four point seven E three", where E three means "times ten cubed".

When the power of ten is always a multiple of three, the notation is called engineering notation, and every exponent lines up with a prefix: ten cubed is kilo; ten to the minus six is micro. That's why engineers prefer it. Four point seven times ten cubed ohms, and four point seven kilohms, are the same thing written two ways.

## Idea two: converting is sliding the decimal point.

Because each prefix is a thousand times the next, converting between neighbouring prefixes means multiplying or dividing by a thousand, which in decimal notation means moving the decimal point three places.

The direction is easy to get backwards, so it helps to remember what doesn't change: the amount. A smaller unit needs a bigger number to describe the same amount, the same way a distance takes more millimetres than metres.

To a smaller unit, multiply by a thousand: decimal point three places right. Zero point two five amps is two hundred and fifty milliamps; two volts is two thousand millivolts.

To a bigger unit, divide by a thousand: decimal point three places left. Three thousand milliamps is three amps; seven thousand and forty kilohertz is seven point oh four oh megahertz.

And for two steps at once, multiply or divide by a million. Twenty-five thousand microamps is twenty-five milliamps, which is zero point oh two five amps.

That's the opening puzzle solved. Zero point oh two five amps, twenty-five milliamps, and twenty-five thousand microamps are the same current; the meter's dial only chose which unit to count in. Choosing the setting that shows the most useful digits is most of the skill of reading a meter.

## Prefixes on real parts.

Prefixes appear on real components in compact forms, because a resistor or a capacitor has very little room for print.

A letter in place of the decimal point. A standard from the International Electrotechnical Commission prints values with the prefix letter where the decimal point would be. "Four K seven" is four point seven kilohms. "One R zero" is one point oh ohms, with R standing in for "ohms, no prefix". And "four n seven" is four point seven nanofarads. A decimal point is easy to lose under a smudge; a letter isn't.

The three-digit capacitor code. Small ceramic capacitors often carry three digits. The first two are the value, and the third is how many zeros follow, all in picofarads. "One oh four" is ten followed by four zeros: a hundred thousand picofarads, which is a hundred nanofarads, or zero point one microfarads. A ceramic capacitor marked just "forty-seven" is forty-seven picofarads.

And colour bands on resistors encode the value with a multiplier band instead of a prefix. Resistor Colour Codes decodes them.

## Safety: a slipped decimal point is a real fault.

Prefix mistakes aren't just wrong answers on paper. A misread prefix puts the wrong part in the circuit.

An L E D, a light-emitting diode, needing a two hundred and twenty ohm resistor from a five volt supply, is fine. Fit a zero point two two ohm resistor by mistake, a thousandfold slip, and the resistor no longer limits anything. The L E D ends up connected almost directly across the supply, far more current flows than it can survive, and it fails. The supply may be damaged too. Before powering a new circuit, read every part's value with its prefix, and when in doubt, measure the resistor with a multimeter first.

## Practice.

Six quick questions. Try each one before the answer.

Question one. A meter marked in amperes is used to measure a current of three thousand milliamps. What does it read?

[pause 4]

Amps are a bigger unit than milliamps, so divide by a thousand: three amps.

Question two. How many millivolts are there in two volts?

[pause 3]

Millivolts are a smaller unit, so multiply by a thousand: two thousand millivolts.

Question three. Write a quarter of an amp in milliamps.

[pause 3]

Zero point two five times a thousand: two hundred and fifty milliamps.

Question four. An amateur radio logbook entry reads seven thousand and forty kilohertz. What is that in megahertz?

[pause 4]

Megahertz are a thousand times bigger, so divide by a thousand: seven point oh four oh megahertz.

Question five. A resistor is printed "two K two", and a capacitor is marked "four seven three". What are their values?

[pause 6]

Two K two is two point two kilohms: two thousand two hundred ohms. The capacitor code four seven three is forty-seven followed by three zeros, in picofarads: forty-seven thousand picofarads, which is forty-seven nanofarads, or zero point oh four seven microfarads.

Question six. Convert zero point oh oh four seven microfarads to picofarads.

[pause 6]

Microfarads to picofarads is two steps down, micro to nano to pico: a factor of a million. Zero point oh oh four seven times a million is four thousand seven hundred picofarads, which is also four point seven nanofarads.

## Quick recap.

A prefix multiplies. Kilo is a thousand, mega a million, milli a thousandth, micro a millionth.

They come in steps of a thousand: giga, mega, kilo, the unit, milli, micro, nano, pico. Centi is the odd one out.

Slide the decimal. To a smaller unit, the number gets bigger; to a bigger unit, it gets smaller. Three places per step.

Case matters. Milli and mega are a billion times apart, and micro is often typed as a u.

In engineering notation, powers of ten in multiples of three line up with the prefixes: four point seven times ten cubed is four point seven k.

And on parts, four K seven is four point seven kilohms, and one oh four on a capacitor is a hundred nanofarads.

[pause 1]

With the prefixes in hand, Voltage starts the deep dive into the quantities they measure, beginning with the push that drives every circuit.

That's the end of Metric Prefixes.
