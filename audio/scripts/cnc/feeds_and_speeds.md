---
title: "Feeds and Speeds: Chip Load and the Numbers Behind a Clean Cut"
source: src/content/cnc/feeds_and_speeds.md
---

Flux and Filament. C N C, Materials and Cutting. Article two: Feeds and Speeds. Chip Load and the Numbers Behind a Clean Cut.

[pause 1]

A C N C router that leaves scorch marks along a cut is usually moving too slowly, not too fast. Slowing down feels like the careful choice on a new machine, but feeds-and-speeds guides list burning as a sign of rubbing, and the fix they most often give is to speed the feed up. The reason is where the heat goes: much of the heat of cutting leaves in the chips, and a bit that moves too slowly makes chips too thin to carry it.

That's the spine of this article. Spindle speed and feed rate are the two numbers a machine lets you set, but what the wood and the bit actually feel is a third number that falls out of them: the thickness of the chip each flute takes, the chip load. The article defines it first, then shows why it has a floor and a ceiling, then works out real settings for a DeWalt D W P six eleven router, from a bit maker's chart.

## Idea one: chip load is the bite each flute takes.

Two settings come first, because chip load is built from them.

Spindle speed is how fast the bit turns, in revolutions per minute, R P M. In G-code, it's the S word: M three, S sixteen thousand, starts the spindle at sixteen thousand R P M. On a router like the D W P six eleven, it's set by hand on a dial instead.

Feed rate is how fast the bit travels through the stock, in millimetres a minute here; charts made in the United States use inches per minute. In G-code, it's the F word on a G one move.

Picture one revolution. A two-flute bit passes two cutting edges through the stock each turn, and between one edge and the next, the whole bit has moved forward a little. That small advance is the thickness of the sliver the next edge shaves off.

A definition. Chip load is the thickness of material each cutting edge takes per revolution: how far the bit advances between one flute's pass and the next. It's the feed rate, divided by the R P M times the number of flutes. Bit makers publish it per tooth, per flute, in inches or millimetres. For router bits in wood, it's a fraction of a millimetre. At sixteen thousand R P M, with two flutes, and a feed of two thousand four hundred and thirty-eight millimetres a minute, the chip load is zero point oh seven six millimetres.

The formula explains a behaviour that surprises people: raising the R P M without raising the feed makes the chip thinner, not the cut better. More revolutions in the same minute means the same advance is shared among more flute passes, so each takes less. Spindle speed and feed rate have to move together to keep the chip the same.

## Idea two: the chip has a floor and a ceiling.

With chip load defined, the question becomes what thickness to aim for, and the answer is a range, because each end fails in its own way.

Too thin, and the bit rubs. A cutting edge needs to get under the wood to lift a chip. When the advance per flute is tiny, the edge mostly scrapes, and the friction becomes heat. Freud's C N C guidance puts it directly: if the chip is very small, or just sawdust, it won't carry enough heat away from the edge, and the heat dulls the carbide early. A duller edge rubs more, which makes more heat: the loop that ends in scorch marks. The Massachusetts Institute of Technology's feeds-and-speeds notes add that a significant amount of the heat of cutting leaves with the chips, and that too small a chip load risks overheating, "including fire".

Too thick, and the bit is overloaded. A bigger bite means more force on each edge. Too large a chip leaves a rough surface. Past that, the side force bends the bit, the machine chatters, and eventually the bit snaps.

The old shop rule follows from the floor: you want chips, not dust. ToolsToday's guide pairs the symptoms with their usual causes. Fine dust instead of chips: chip load too low, or a dull bit. Burnt edges: heat from rubbing, or the bit dwelling in one spot. Melted plastic: heat building up, and chips not clearing. Chatter or vibration: too much cutting force, or a loose setup. And a broken bit: overload, from too heavy a chip, or too deep a cut.

## Idea three: working it out from the chart.

Knowing the window exists, the job is to land inside it, and the bit maker has done the hard part. Every major maker publishes a chart of recommended chip loads for each bit series, by diameter and material. The rest is the formula, rearranged: the feed rate is the R P M, times the flutes, times the chip load.

Here's the whole calculation for an eighth-inch, two-flute, solid carbide spiral bit in wood, on the D W P six eleven.

One: read the chip load from the chart. Amana Tool's chart for its two-flute spiral plunge bits gives three to five thousandths of an inch per tooth for an eighth-inch bit, in softwood or hardwood. In millimetres, that's zero point oh seven six to zero point one two seven.

Two: pick the spindle speed. The router's dial runs from about sixteen thousand R P M at setting one, to twenty-seven thousand at setting six. Small bits rarely need more, so start at the bottom: sixteen thousand R P M. The chart's own feeds are listed at eighteen thousand R P M, but chip load, being per tooth, carries over to any speed.

Three: multiply. Sixteen thousand, times two, times zero point oh seven six millimetres, is two thousand four hundred and thirty-eight millimetres a minute, at the low end of the chip load. At the high end, it's four thousand and sixty-four.

And four: start at the low end, and test on scrap. Every maker's chart calls its numbers starting points. Freud's says to make test cuts in scrap with shallow passes, beginning with the lower feeds.

That shows the trap from the opening. A feed of a thousand millimetres a minute sounds sensible for a small bit on a hobby machine, but at sixteen thousand R P M with two flutes, it gives a thousand over thirty-two thousand: zero point oh three one millimetres, well under the floor. The bit spends the job rubbing. At the router's slowest speed, a cautious thousand millimetres a minute gives a chip less than half the chart's minimum.

Use the chart for the bit you own. Chip loads differ between bit series, not only between diameters. Amana's chart for its eighth-inch, two-flute compression bits lists about one thousandth of an inch per tooth in wood: about a third of what its spiral plunge chart gives for the same diameter. Look up the series on the bit's packaging, not a generic table.

## When the machine can't keep up.

A light hobby router may not cut cleanly at the feeds the chart asks for: the frame flexes, the cut chatters, or a long job's feed sits higher than you want to run on a first try. The D W P six eleven can't turn slower than about sixteen thousand R P M, so lowering the spindle speed to match a slower feed isn't available. Two levers keep the chip in the window anyway.

Fewer flutes. A one-flute bit takes the whole advance with one edge, so at the same feed and R P M, its chip is twice as thick. At a thousand millimetres a minute and sixteen thousand R P M, a one-flute bit takes zero point oh six two five millimetres: much closer to the window than the two-flute's zero point oh three one.

And shallower passes, not slower feed. The force on the bit grows with the area of the chip, its thickness times the depth of cut. Cutting less deep each pass lowers the force without thinning the chip. The router's manual gives the same advice from the other side: several light passes, rather than one heavy one.

Depth also changes the chart's numbers. Chip load charts assume a depth of cut no greater than the bit's diameter. Both Amana and Freud say to reduce it by twenty-five percent when cutting twice the diameter deep, and by fifty percent at three times.

Once a job is running, the sender can scale the feed rate up or down live. Running a Job shows where that control is.

## Where you might have seen this.

A drill bit pressed lightly into hardwood at full speed tends to smoke, and leave a darkened hole. It's turning fast, but barely advancing, so each edge scrapes instead of cutting. Lean on it a little harder, and shavings curl out, and the smoke stops. That's the chip-load floor, met with a hand drill.

## Safety: heat is the hazard.

The failure at the bottom of the window is quiet. Nothing breaks; the bit just gets hotter, the wood darkens, and dust collects around a hot edge.

A rubbing bit can start a fire. A bit run at too thin a chip load heats up instead of cutting, and fine wood dust around it can smoulder. Watch every cut on a new feed setting, clear dust from the cut, and stop the job if you smell burning or see smoke, rather than letting it finish. Dust, Noise and Finishing covers why fine dust burns.

## Practice.

Four quick questions. Try each one before the answer.

Question one. You set the router to dial two, about eighteen thousand two hundred R P M, with an eighth-inch two-flute spiral bit, and you want a chip load of four thousandths of an inch: zero point one oh one six millimetres. What feed rate goes in the toolpath?

[pause 6]

The R P M, times the flutes, times the chip load: eighteen thousand two hundred, times two, times zero point one oh one six millimetres. That's three thousand six hundred and ninety-eight millimetres a minute, about three thousand seven hundred. It's inside the range from the worked example, scaled up a little for the faster spindle.

Question two. A pocket in maple comes out with darkened walls and a cloud of fine dust. The toolpath ran an eighth-inch two-flute bit at sixteen thousand R P M, and eight hundred millimetres a minute. What's the chip load, and what would you change first?

[pause 6]

Eight hundred, over sixteen thousand times two: zero point oh two five millimetres, a third of the chart's floor. The bit was rubbing: dust instead of chips, and burnt walls, are the classic signs. The router can't turn slower, so raise the feed toward two thousand four hundred and thirty-eight millimetres a minute, the chart's low end. If the machine struggles at that feed, cut shallower passes, or switch to a one-flute bit, rather than slowing back down.

Question three. Your toolpath cuts six point three five millimetres deep in one pass with the eighth-inch bit, twice its diameter. Starting from the chart's low end of zero point oh seven six millimetres, what chip load and feed rate should you use at sixteen thousand R P M?

[pause 6]

At twice the diameter deep, reduce the chip load by twenty-five percent: about zero point oh five seven millimetres. Then the feed rate is sixteen thousand, times two, times that: about one thousand eight hundred and twenty-nine millimetres a minute. The deeper cut takes more force per millimetre of travel, so the bite each flute takes has to shrink.

Question four. Your machine cuts cleanly only up to about fifteen hundred millimetres a minute. At sixteen thousand R P M, what chip load does a two-flute bit take at that feed, and what does a one-flute bit take? Which lands in the window, from zero point oh seven six to zero point one two seven millimetres?

[pause 6]

Two flutes: fifteen hundred over thirty-two thousand, about zero point oh four seven millimetres, below the window. One flute: fifteen hundred over sixteen thousand, about zero point oh nine four millimetres, inside it. With the spindle speed stuck at its minimum, a one-flute bit is how a slower machine keeps making chips instead of dust.

## Quick recap.

Chip load: the thickness each flute takes per revolution. The feed rate, over the R P M times the flutes.

The floor: too thin a chip rubs instead of cutting, and the heat that should leave with the chip stays in the bit and the wood: dust, burning, and dull edges.

The ceiling: too thick a chip overloads the bit, with a rough surface, bending, chatter, and breakage.

Working it out: read the chip load for your bit series from its maker's chart, choose the R P M, and multiply. Start low, and test on scrap.

And the levers on a slow machine: fewer flutes, and shallower passes, keep the chip thick without a faster feed. Slowing the feed down thins it.

[pause 1]

The chart these numbers came from has a column for each material, and they don't agree. Next comes Wood and Grain: How Species, Grain and Sheet Goods Change a Cut.

That's the end of Feeds and Speeds.
