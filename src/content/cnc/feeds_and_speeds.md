---
date: "2026-12-22 18:30"
title: "Feeds and Speeds: Chip Load and the Numbers Behind a Clean Cut"
description: "Speed and feed matter through one number, the chip each flute takes. Work it out from a bit maker's chart, and see why slowing down burns wood."
heading: "Feeds and Speeds"
level: Beginner
section: cnc
deck:
  file: /downloads/cnc/feeds_and_speeds.apkg
  cards: 13
  blurb: "Chip load, the bite each flute takes, and its formula; why too thin a chip rubs and burns and too thick a chip overloads the bit; and working out a feed rate from a bit maker's chart."
  detail: "10 concept cards and 3 practice problems. They join your *Flux & Filament* deck under *CNC*, in *Materials and Cutting*, beside the cards from any other article you've added."
---

:::about
[Router Bits](/cnc/router_bits/) introduces flutes, and [Reading G-code](/cnc/reading_gcode_basics/) the F and S words where these numbers end up. No math beyond multiplication.
:::

A CNC router that leaves scorch marks along a cut is usually moving too slowly, not too fast. Slowing down feels like the careful choice on a new machine, but feeds-and-speeds guides list burning as a sign of rubbing, and the fix they most often give is to speed the feed up. The reason is where the heat goes: much of the heat of cutting leaves in the chips, and a bit that moves too slowly makes chips too thin to carry it.

That's the spine of this article. Spindle speed and feed rate are the two numbers a machine lets you set, but what the wood and the bit actually feel is a third number that falls out of them: the thickness of the chip each flute takes, the **chip load**. The article defines it first, then shows why it has a floor and a ceiling, then works out real settings for a DeWalt DWP611 router from a bit maker's chart.

## Idea One: Chip Load Is the Bite Each Flute Takes

Two settings come first, because chip load is built from them:

- **Spindle speed** is how fast the bit turns, in revolutions per minute (RPM). In G-code it's the `S` word: `M3 S16000` starts the spindle at 16,000 RPM. On a router like the DWP611, it's set by hand on a dial instead.
- **Feed rate** is how fast the bit travels through the stock, in millimetres a minute here (charts made in the United States use inches per minute, IPM). In G-code it's the `F` word on a `G1` move.

Picture one revolution. A two-flute bit passes two cutting edges through the stock each turn, and between one edge and the next, the whole bit has moved forward a little. That small advance is the thickness of the sliver the next edge shaves off.

:::info[Definition: Chip Load]{open}
**Chip load** is the thickness of material each cutting edge takes per revolution: how far the bit advances between one flute's pass and the next. It is the feed rate divided by the number of cuts the bit makes in a minute:

chip load = feed rate ÷ (RPM × flutes)

Bit makers publish it per tooth (per flute), in inches or millimetres. For router bits in wood it's a fraction of a millimetre.
:::

<figure>
  <img src="/images/cnc/feeds_and_speeds/bite.svg" alt="A bit seen from above, moving into the stock. The dashed circle is where the previous flute cut; the thin crescent between it and the bit's edge now is what this flute removes. Its thickness, the chip load, is how far the bit advanced between flutes: feed rate divided by RPM times flutes. At 16,000 RPM with two flutes and 2,438 mm a minute, that is 0.076 mm." width="860" loading="lazy">
  <figcaption>The crescent is one flute's chip, drawn hugely exaggerated. Its thickness is the chip load.</figcaption>
</figure>

The formula explains a behaviour that surprises people: **raising the RPM without raising the feed makes the chip thinner**, not the cut better. More revolutions in the same minute means the same advance is shared among more flute passes, so each takes less. Spindle speed and feed rate have to move together to keep the chip the same.

## Idea Two: The Chip Has a Floor and a Ceiling

With chip load defined, the question becomes what thickness to aim for, and the answer is a range, because each end fails in its own way.

**Too thin, and the bit rubs.** A cutting edge needs to get under the wood to lift a chip. When the advance per flute is tiny, the edge mostly scrapes, and the friction becomes heat. Freud's CNC guidance puts it directly: if the chip is very small, or just sawdust, it won't carry enough heat away from the edge, and the heat dulls the carbide early. A duller edge rubs more, which makes more heat: the loop that ends in scorch marks. The Massachusetts Institute of Technology's (MIT) feeds-and-speeds notes add that a significant amount of the heat of cutting leaves with the chips, and that too small a chip load risks overheating, "including fire".

**Too thick, and the bit is overloaded.** A bigger bite means more force on each edge. Freud notes that too large a chip leaves a rough surface; past that, the side force bends the bit (a 1/8-inch bit bends easily, as [Router Bits](/cnc/router_bits/) shows), the machine chatters, and eventually the bit snaps.

The old shop rule follows from the floor: **you want chips, not dust.** ToolsToday's guide pairs the symptoms with their usual causes:

| What you see | Likely cause |
|---|---|
| Fine dust instead of chips | Chip load too low, or a dull bit |
| Burnt edges | Heat from rubbing, or the bit dwelling in one spot |
| Melted plastic | Heat building up, chips not clearing |
| Chatter or vibration | Too much cutting force, or a loose setup |
| A broken bit | Overload: too heavy a chip or too deep a cut |

## Idea Three: Working It Out From the Chart

Knowing the window exists, the job is to land inside it, and the bit maker has done the hard part. Every major maker publishes a chart of recommended chip loads for each bit series, by diameter and material. The rest is the formula, rearranged:

feed rate = RPM × flutes × chip load

Here's the whole calculation for a 1/8-inch, two-flute solid carbide spiral bit in wood, on a DWP611.

1. **Read the chip load from the chart.** Amana Tool's chart for its two-flute spiral plunge bits gives 0.003 to 0.005 inch per tooth for a 1/8-inch bit in softwood or hardwood. In millimetres that's 0.076 to 0.127 mm.
2. **Pick the spindle speed.** The DWP611's dial runs from about 16,000 RPM at setting 1 to 27,000 RPM at setting 6. Small bits rarely need more, so start at the bottom: 16,000 RPM. (The chart's own feeds are listed at 18,000 RPM; chip load, being per tooth, carries over to any speed.)
3. **Multiply.** 16,000 × 2 × 0.076 mm = **2,438 mm a minute** at the low end of the chip load; 16,000 × 2 × 0.127 mm = **4,064 mm a minute** at the high end.
4. **Start at the low end and test on scrap.** Every maker's chart calls its numbers starting points. Freud's says to make test cuts in scrap with shallow passes, beginning with the lower feeds.

<figure>
  <img src="/images/cnc/feeds_and_speeds/window.svg" alt="Chip load against feed rate at 16,000 RPM. With two flutes, chip load reaches Amana's range for a 1/8-inch spiral in wood, 0.076 to 0.127 mm, between 2,438 and 4,064 mm a minute. At 1,000 mm a minute it is only 0.031 mm, too thin a chip; a one-flute bit doubles the chip at the same feed." width="860" loading="lazy">
  <figcaption>At the DWP611's slowest speed, a cautious 1,000 mm a minute gives a chip less than half the chart's minimum.</figcaption>
</figure>

The figure shows the trap from the opening. A feed of 1,000 mm a minute sounds sensible for a small bit on a hobby machine, but at 16,000 RPM with two flutes it gives 1,000 ÷ 32,000 = 0.031 mm, well under the 0.076 mm floor. The bit spends the job rubbing.

:::warning[Use the Chart for the Bit You Own]
Chip loads differ between bit series, not only between diameters. Amana's chart for its 1/8-inch two-flute **compression** bits lists 0.0011 inch per tooth in wood, about a third of the 0.003 inch its spiral plunge chart gives for the same diameter. Look up the series on the bit's packaging, not a generic table.
:::

### When the Machine Can't Keep Up

A light hobby router may not cut cleanly at the feeds the chart asks for: the frame flexes, the cut chatters, or a long job's feed sits higher than you want to run on a first try. The DWP611 can't turn slower than about 16,000 RPM, so lowering the spindle speed to match a slower feed isn't available. Two levers keep the chip in the window anyway:

- **Fewer flutes.** A one-flute bit takes the whole advance with one edge, so at the same feed and RPM its chip is twice as thick. At 1,000 mm a minute and 16,000 RPM, a one-flute bit takes 0.0625 mm, much closer to the window than the two-flute's 0.031 mm.
- **Shallower passes, not slower feed.** The force on the bit grows with the area of the chip, its thickness times the depth of cut. Cutting less deep each pass lowers the force without thinning the chip. The DWP611 manual gives the same advice from the other side: several light passes rather than one heavy one.

Depth also changes the chart's numbers. Chip load charts assume a depth of cut no greater than the bit's diameter. Both Amana and Freud say to reduce it by 25% when cutting twice the diameter deep, and by 50% at three times.

Once a job is running, the sender can scale the feed rate up or down live. [Running a Job](/cnc/running_a_job/) shows where that control is.

## Where You Might Have Seen This

A drill bit pressed lightly into hardwood at full speed tends to smoke and leave a darkened hole: it's turning fast but barely advancing, so each edge scrapes instead of cutting. Lean on it a little harder and shavings curl out and the smoke stops. That's the chip-load floor, met with a hand drill.

## Safety: Heat Is the Hazard

The failure at the bottom of the window is quiet. Nothing breaks; the bit just gets hotter, the wood darkens, and dust collects around a hot edge.

:::danger[A Rubbing Bit Can Start a Fire]
A bit run at too thin a chip load heats up instead of cutting, and fine wood dust around it can smoulder. Watch every cut on a new feed setting, clear dust from the cut, and stop the job if you smell burning or see smoke rather than letting it finish. [Dust, Noise and Finishing](/cnc/dust_and_finishing/#idea-three-dust-can-burn) covers why fine dust burns.
:::

## Practice

::::question[1. Dial Setting 2]{collapsed}
You set the DWP611 to dial 2, about 18,200 RPM, with a 1/8-inch two-flute spiral bit, and you want a chip load of 0.004 inch (0.1016 mm). What feed rate goes in the toolpath?

:::tip[Solution]{collapsed}
feed rate = RPM × flutes × chip load = 18,200 × 2 × 0.1016 mm = **3,698 mm a minute** (about 3,700). That's inside the range from the worked example, scaled up a little for the faster spindle.
:::
::::

::::question[2. The Burnt Pocket]{collapsed}
A pocket in maple comes out with darkened walls and a cloud of fine dust. The toolpath ran a 1/8-inch two-flute bit at 16,000 RPM and 800 mm a minute. What's the chip load, and what would you change first?

:::tip[Solution]{collapsed}
chip load = 800 ÷ (16,000 × 2) = **0.025 mm**, a third of the 0.076 mm floor on Amana's chart. The bit was rubbing: dust instead of chips and burnt walls are the classic signs.

The DWP611 can't turn slower, so raise the feed toward 2,438 mm a minute (the chart's low end). If the machine struggles at that feed, cut shallower passes or switch to a one-flute bit, rather than slowing back down.
:::
::::

::::question[3. Going Twice as Deep]{collapsed}
Your toolpath cuts 6.35 mm deep in one pass with the 1/8-inch (3.175 mm) bit, twice its diameter. Starting from the chart's low end of 0.076 mm (0.0762 mm exactly), what chip load and feed rate should you use at 16,000 RPM?

:::tip[Solution]{collapsed}
At twice the diameter deep, reduce the chip load by 25%: 0.0762 × 0.75 = **0.057 mm**. Then feed rate = 16,000 × 2 × 0.05715 = **1,829 mm a minute**. The deeper cut takes more force per millimetre of travel, so the bite each flute takes has to shrink.
:::
::::

::::question[4. The Slow Machine]{collapsed}
Your machine cuts cleanly only up to about 1,500 mm a minute. At 16,000 RPM, what chip load does a two-flute bit take at that feed, and what does a one-flute bit take? Which lands in the 0.076 to 0.127 mm window?

:::tip[Solution]{collapsed}
- **Two flutes:** 1,500 ÷ (16,000 × 2) = **0.047 mm**, below the window.
- **One flute:** 1,500 ÷ 16,000 = **0.094 mm**, inside it.

With the spindle speed stuck at its minimum, a one-flute bit is how a slower machine keeps making chips instead of dust.
:::
::::

## Quick Recap

:::recap
- **Chip load**
  The thickness each flute takes per revolution: feed rate ÷ (RPM × flutes).
- **The floor**
  Too thin a chip rubs instead of cutting, and the heat that should leave with the chip stays in the bit and the wood: dust, burning, dull edges.
- **The ceiling**
  Too thick a chip overloads the bit: rough surface, bending, chatter, breakage.
- **Working it out**
  Read the chip load for your bit series from its maker's chart, choose the RPM, multiply: feed = RPM × flutes × chip load. Start low, test on scrap.
- **Levers on a slow machine**
  Fewer flutes and shallower passes keep the chip thick without a faster feed; slowing the feed down thins it.
:::

::flashcards

## What's Next

The chart these numbers came from has a column for each material, and they don't agree. **[Wood and Grain](/cnc/wood_and_grain/)** looks at what changes between them: grain direction and tear-out, the hardness of each species, and the sheet goods that start with the thickest and thinnest chips.

## Further Reading

**Reference Data**

- [Freud: Router Bit Feed and Speed for CNC](https://www.freudtools.com/public/assets/freud/downloadables/freudtools-router-bit-feed-and-speed-for-cnc-20170822.pdf) — chip load tables by material and diameter, the three formulas, worked examples, and the depth reductions
- [Amana Tool: 2 Flute Solid Carbide Spiral Plunge for Solid Wood](https://cdn.shopify.com/s/files/1/1558/5651/files/Solid-Carbide-Spiral-Plunge-Solid-Wood-v5.pdf) — the chart used in the worked example
- [Amana Tool: Solid Carbide Compression Spirals](https://cdn.shopify.com/s/files/1/1558/5651/files/Solid-Carbide-Compression-Spirals-v12.pdf) — the compression chart, with its much lower chip loads at small diameters
- [DeWalt DWP611 Instruction Manual](https://www.manualslib.com/manual/879147/Dewalt-Dwp611.html) — the speed selection chart, dial 1 to 6

**Deep Dives**

- [ToolsToday: Understanding CNC Feeds and Speeds](https://toolstoday.com/learn/understanding-cnc-feeds-and-speeds) — the formulas, a troubleshooting table, and why burning usually means feeding faster
- [MIT Feeds and Speeds: Chip Load](https://pub.pages.cba.mit.edu/feed_speeds/parameter_explanations/chipload.html) — a short explanation of chip load and the heat that leaves with the chips

**Related Articles**

- [Router Bits](/cnc/router_bits/) — flutes, and why a small bit bends under a heavy chip
- [Reading G-code](/cnc/reading_gcode_basics/) — where `F` and `S` sit in a file
