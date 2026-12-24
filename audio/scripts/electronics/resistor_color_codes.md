---
title: "Resistor Colour Codes: Reading a Resistor's Value"
source: src/content/electronics/resistor_color_codes.md
---

Flux and Filament. Electronics, Components. Article one: Resistor Colour Codes. Reading a Resistor's Value.

[pause 1]

Every circuit in this section names its resistors' values, two hundred and twenty ohms, ten kilohms, but pick up the actual component, and there's no "two twenty" printed anywhere. No digits at all: just four coloured stripes around a small tan cylinder.

Those stripes are the value, written in a code that has been standard since the nineteen twenties. This article teaches you to pick up any resistor, read its bands, and know its value and tolerance without looking anything up.

## Why colours instead of print.

A resistor is often only a few millimetres long. Digits printed at that size are hard to read, and a number printed on one side of a cylinder disappears when the part rolls over. A band wrapped all the way round is readable from any angle.

So resistors carry their value as a sequence of coloured bands, wrapped around the body like rings on a finger. The scheme is standardized internationally, by the International Electrotechnical Commission, which is why a resistor bought today reads exactly the same way as one manufactured decades ago.

## The four bands.

The common resistor has four bands, and each one answers a specific question, always in the same order: two digits, then a multiplier, then a tolerance.

Band one is the first significant digit.

Band two is the second significant digit.

Band three is the multiplier: how many zeros to add, or formally, times ten to that power.

And band four is the tolerance: how far the actual value may stray from the marked one.

Put the first two digits together, apply the multiplier, and you have the resistance. Twenty-two, with a times ten multiplier, is two hundred and twenty: the resistor reads two hundred and twenty ohms. The tolerance band separately tells you how much to trust that number. Gold means the true value is guaranteed to be within five percent of two hundred and twenty ohms: anywhere from two hundred and nine to two hundred and thirty-one.

## The colour-to-number key.

Ten colours stand for the ten digits, zero through nine. The same colours, in the third position, mean "multiply by ten to this power" instead.

Black is zero, and as a multiplier, times one.

Brown is one: times ten.

Red is two: times a hundred.

Orange is three: times a thousand.

Yellow is four: times ten thousand.

Green is five: times a hundred thousand.

Blue is six: times a million.

Violet is seven, grey is eight, and white is nine. As multipliers, those three are rare.

And two colours are never digits. Gold, as a multiplier, is times zero point one; silver is times zero point oh one.

The order of the ten digit colours is the one thing to commit to memory, because it turns every resistor into a number on sight, instead of a trip to the chart. A common mnemonic takes the first letter of each word: "Better Be Right Or Your Great Big Venture Goes West." Black, brown, red, orange, yellow, green, blue, violet, grey, white. The two B-words come in the same order as the colours: black, the darkest, before brown.

The tolerance band uses a separate, shorter set of colours. Brown is one percent. Red is two percent. Gold is five percent. Silver is ten percent. And no band at all means twenty percent.

Gold and silver are never digits. In the multiplier band, they mean times zero point one and times zero point oh one, for resistors under ten ohms. Yellow, violet, gold, gold is forty-seven times zero point one: four point seven ohms, plus or minus five percent. Everywhere else, they mark the tolerance band, and that's the clue to which end to start reading from.

## Reading it yourself.

Take a resistor with bands red, red, brown, gold.

Band one, red, is two: the first digit.

Band two, red, is two: the second digit. Together so far: twenty-two.

Band three, brown, is times ten, so twenty-two times ten is two hundred and twenty.

And band four, gold, is five percent: the true value is within five percent of two hundred and twenty ohms.

The result: two hundred and twenty ohms, plus or minus five percent. It's the current-limiting resistor in front of every L E D in this section.

Try a second one: brown, black, orange, gold, the pull resistor from Pull-up and Pull-down Resistors. Brown is one, black is zero: digits ten. Orange is times a thousand: ten times a thousand is ten thousand. Gold is five percent. The result: ten thousand ohms, or ten kilohms, plus or minus five percent: the pull-down that holds an input pin at a steady low.

## Which end do you start from?

A resistor's bands aren't centred. They're clustered toward one end, with the tolerance band set apart near the other. That gap gives the reading direction. Start from the end where the bands are bunched together. The lone band, usually gold or silver, is the last one: the tolerance.

If the gap is hard to see, gold or silver at one end confirms it. Neither can be a first digit, so you read away from that end. Gold also appears as the times zero point one multiplier, but then it sits inside the cluster, next to the tolerance band.

## Five bands: precision resistors.

Precision resistors, at one and two percent, need a third digit, so they carry five bands: three digits, a multiplier, and a tolerance. Brown, black, black, brown, brown is a hundred, times ten: one thousand ohms, plus or minus one percent. Their bodies are often blue rather than tan, and the tolerance band is brown or red, so on these, the gap between bands matters more than looking for gold.

The article has a calculator for decoding any combination.

## Why only certain values exist.

Real resistors come in values like two twenty, three thirty, and four seventy ohms, and never two hundred and fifty. Manufacturers make standard steps per decade, the E-series, spaced so each value's tolerance band reaches roughly to the next. The common E twelve series has twelve steps: ten, twelve, fifteen, eighteen, twenty-two, twenty-seven, thirty-three, thirty-nine, forty-seven, fifty-six, sixty-eight, eighty-two; then the same again, times ten. That's why the L E D resistor in this section is two hundred and twenty ohms rather than a rounder two hundred and fifty: two twenty is a value you can buy.

## Safety.

The bands carry one number, and it's easy to read more into them than they say.

Colour bands tell you the resistance, not the power rating. Two resistors can have identical bands, and still be rated for very different power. A resistor's power rating, a quarter watt, a half watt, one watt, is almost never colour-coded. It's implied by physical size, or given in the datasheet. Before reusing a salvaged resistor, confirm its power rating: an undersized resistor overheats, even at the "correct" resistance.

## Practice.

Four quick questions. Try each one before the answer.

Question one. A resistor has the bands yellow, violet, red, gold. What's its value and tolerance?

[pause 5]

Yellow is four, violet is seven: digits forty-seven. Red is times a hundred: four thousand seven hundred. Gold is five percent. Four thousand seven hundred ohms, or four point seven kilohms, plus or minus five percent.

Question two. Brown, black, red, gold.

[pause 4]

Brown is one, black is zero: digits ten. Red is times a hundred: one thousand. Gold is five percent. One thousand ohms, or one kilohm, plus or minus five percent.

Question three. You need a three hundred and thirty ohm resistor, with five percent tolerance. What four bands do you look for?

[pause 5]

Three thirty splits into digits thirty-three, with a times ten multiplier. Orange is three, so the first two bands are orange, orange. The times ten multiplier is brown, and five percent tolerance is gold. Orange, orange, brown, gold.

Question four. You pick up a resistor and see bands in this order, from left to right: gold, brown, black, red. Did you read it correctly?

[pause 5]

No, it's backwards. Gold can't be a first digit, so a gold band at the end marks the tolerance. Flip your reading direction: red, black, brown, gold. Digits twenty, times ten: two hundred ohms, plus or minus five percent.

## Quick recap.

Four bands, one order: first digit, second digit, multiplier, tolerance. Precision parts add a third digit, for five bands.

The colour key: black through white map to the digits zero to nine, and the same colours in the multiplier band mean times ten to that power. Gold and silver are never digits: they're tolerance, or, as multipliers, times zero point one and times zero point oh one.

Find the start. The tolerance band sits apart from the other three. Read from the clustered end, away from the isolated gold or silver band.

And not every value exists. Resistors are manufactured in standardized E-series steps, which is why circuits use two twenty ohms, or four point seven kilohms, rather than round numbers like two fifty.

[pause 1]

The bands tell you the value. Next comes Resistor Types, which covers what they don't: what's inside each kind of resistor, what a temperature coefficient means, and how potentiometers and trimmers make a resistance adjustable.

That's the end of Resistor Colour Codes.
