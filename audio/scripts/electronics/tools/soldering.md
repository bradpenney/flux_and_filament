---
title: "Soldering: Making Joints That Last"
source: src/content/electronics/tools/soldering.md
---

Flux and Filament. Electronics, Practical Tools. Soldering: Making Joints That Last.

[pause 1]

Two solder joints can look much the same from a metre away. Both are lumps of silver metal around a component lead, and both pass a continuity test the day they're made. A month later, one of them is still perfect, and the other makes a circuit work only when the board is tapped, or not at all. The second was never really joined: the solder sat on the metal without bonding to it.

Two ideas explain the difference.

First, solder only bonds to metal that is clean, and hot enough to melt it. Solder isn't a glue that sticks to the surface. Molten solder wets clean copper and tin, flowing across them and alloying with them, but only if the metal itself is above the solder's melting point, and free of oxide. That's why the iron heats the parts, not the solder, and why solder carries flux to clean the metal.

Second, heat is a balance between too little and too much. The parts have to get hot enough, quickly enough, to bond. Held too hot or too long, they lift copper off the board, damage parts, burn off the flux, and make more fume.

The joint that failed never got hot enough to bond. The second half shows how to tell. Before heating an iron, listen to the safety section near the end.

## Idea one: solder wets clean, hot metal.

When molten solder meets clean copper above the solder's melting point, it doesn't just sit there. It spreads, flowing across the surface, and forming a thin layer of alloy with it. That spreading is wetting, and it's what makes a joint both an electrical connection, and a mechanical one.

Two things stop it.

The metal isn't hot enough. Solder that melts on the iron and drips onto a cooler pad freezes the moment it touches it, before it can wet. The right way round is for the iron to heat the parts being connected, which in turn melt the solder, guaranteeing adequate heat.

Or the metal isn't clean. Copper exposed to air grows a thin layer of oxide, and solder won't wet oxide. Flux is a chemical cleaner that strips it as the joint heats. Electronics solder wire carries flux in a core down its middle, so it arrives exactly where it's needed.

So the iron's tip touches the copper pad and the component lead together, heating both, and the solder wire comes in from the far side, where it melts on the hot metal, and flows across the pad toward the heat. Solder fed to the hot joint melts on the parts themselves, which is the proof they're hot enough.

A definition. Wetting is molten solder spreading across a metal surface and bonding to it, instead of beading up on it. A well-wetted joint meets the metal at a low angle, like water on clean glass; a poorly wetted one sits in a ball, like water on a waxed car.

## Reading a joint.

Wetting leaves visible evidence, and so does its absence.

A good joint: a smooth, concave fillet, like a small volcano with curved sides, meeting both the pad and the lead at a low angle.

A cold joint: the parts never got above the solder's melting point. Cold joints are dull, and sometimes cracked or pock-marked. The solder is there, but it never bonded underneath.

Too much: a bulging ball. It may be bonded, but its shape can hide a cold joint inside.

Too little: the pad isn't covered, so the joint is weak.

And a bridge: solder runs from one pad to the next. A short circuit you made yourself.

## The puzzle, solved.

The joint in the opening was cold. The solder melted on the iron, and landed on a pad that wasn't hot enough, so it froze in a ball touching the copper without wetting it. A ball pressed against a pad conducts well enough to pass a test, until temperature changes and vibration open the hairline gap under it. That's why the shape matters more than whether a meter beeps.

One caution when judging: lead-free solder looks different. Lead-free solders cool to a dull surface, even if the joint is good. On lead-free joints, judge the shape, not the shine.

## Idea two: enough heat, not too much.

The iron's job is to get both parts above the solder's melting point quickly, so the solder wets before the flux is used up. Too cool, and the joint never makes it. Too hot, or held too long, and the flux burns away, the copper pad can lift off the board, and heat-sensitive parts, like L E Ds and semiconductors, can be damaged.

## Choosing solder.

The solder decides the minimum temperature.

Sixty-three, thirty-seven tin-lead, sixty-three percent tin and thirty-seven percent lead, melts at a hundred and eighty-three degrees. It's eutectic: solid to liquid at one temperature, the lowest of the tin-lead alloys.

Sixty, forty tin-lead is pasty in between: it starts to melt at a hundred and eighty-three degrees, and is fully liquid at a hundred and eighty-eight.

And lead-free S A C solder, tin, silver, and copper, melts at two hundred and seventeen degrees. Its joints cool dull, and it needs a hotter iron.

A eutectic alloy goes from liquid to solid at a single temperature, so it sets cleanly. Alloys with a pasty range spend a moment half-solid, and a joint moved during that moment can set grainy and weak. Lead-free solder has been required in most consumer electronics sold in the European Union since two thousand and six, which is why it's what you'll find on most commercial boards. Tin-lead is still widely used by hobbyists, because it's more forgiving.

## Choosing a temperature.

A temperature-controlled iron holds its tip at a set temperature as joints draw heat from it. A common hobby station, Hakko's F X eight eight eight D, sets from two hundred to four hundred and eighty degrees, holds its setting to within a degree at idle, and ships set to three hundred and ninety-nine degrees. That's a factory starting point, not a recommendation for small joints. The tip has to run well above the solder's melting point, because a pad and lead pull heat away the moment it touches them.

Higher isn't better, though. The U K Health and Safety Executive's guide to solder flux fume notes that "fume levels can triple between two hundred and fifty and four hundred degrees." A practical rule: use the lowest setting that melts solder on a joint promptly, and raise it only for big pads, thick wires, or lead-free solder. A larger tip delivers more heat at the same temperature, which is often a better fix than turning the dial up.

## Making a through-hole joint.

Most parts in this section are through-hole: their leads pass through holes in the board, to be soldered on the other side. The sequence is the same every time. Heat, feed, remove, wait, trim.

One: tin the tip. Wipe it on a damp sponge or brass wool, and melt a little fresh solder onto it. A wet, shiny tip passes heat into the joint; a dry, oxidized one barely does.

Two: heat both parts at once. Touch the tip to the pad and the lead together, where they meet.

Three: feed solder into the joint, on the side away from the iron. It should melt on contact with the parts, and flow around the lead. If it only melts when it touches the tip, the parts aren't hot enough yet.

Four: remove the solder, then the iron, and keep everything still while the joint sets.

And five: trim the lead, leaving a length of about the radius of the pad.

Then look at it. A concave, wetted fillet means a good joint; anything else is worth redoing now, rather than finding later.

## Undoing a joint.

Every joint can be taken apart again, and two tools do it.

Desoldering braid, also called wick: fine copper braid soaked in flux. Lay it on the joint, press the iron on top, and the molten solder wicks into the braid.

And a solder sucker: a spring-loaded pump. Melt the joint, put the nozzle on it, and press the button to suck the solder up.

With the old solder gone, the part lifts out, and the joint can be made again with fresh solder and fresh flux.

## Caring for the tip.

A tip lasts far longer if it's never left bare. Hakko's manual says to "always clean the tip and coat it with fresh solder after use." For a tip that has gone black and won't take solder, the manual's procedure is to set the iron to two hundred and fifty degrees, clean the tip, apply fresh solder containing flux, and clean again, repeating until all the oxide is removed, then coat it with fresh solder. A tip that's deformed or heavily eroded should be replaced.

## The kit.

A soldering setup for the projects in this section needs only a few things.

A temperature-controlled iron, which holds the tip at a set temperature, so it neither cools on big joints nor cooks small ones.

Rosin-core solder wire, which brings the flux with it. Thin wire suits the small joints on hobby boards.

A stand, and a sponge or brass wool: a safe place for a hot iron, and a way to keep the tip clean.

Flush cutters, to trim leads cleanly and close to the joint.

Desoldering braid, or a solder sucker, so every mistake becomes fixable.

And fume extraction and safety glasses. Flux fume and flying lead clippings are the two everyday hazards.

## Safety.

Soldering's hazards are heat, fume, and lead. All three are easy to manage once you know they're there.

Burns and fire. The tip runs at hundreds of degrees. Always return the iron to its stand, never reach across a hot iron, keep flammable materials away from the tip, and switch the station off when you walk away. Hold small parts with pliers or a clamp, not fingers: the parts get as hot as the joint.

Flux fume. The smoke from soldering is mostly flux, and the Health and Safety Executive warns that rosin-based flux fume "is hazardous to health, being a common cause of occupational asthma," and that its residues can also cause skin problems, such as dermatitis. Don't breathe the plume. Work in a ventilated room, with extraction that pulls the fume away at source, and use the lowest iron temperature that works. The guide also cautions that small bench fan-and-filter units "may not provide adequate control", and blow fume back into the room, so point their exhaust away from people.

And lead, and clippings. Tin-lead solder contains lead, which the Canadian Centre for Occupational Health and Safety notes can enter the body by ingestion, and "can cause permanent damage to the nervous system." The everyday route is hands to mouth: keep food and drink off the bench, and wash your hands after soldering. Wear safety glasses, since trimmed leads fly off at speed. And never solder a circuit while it's powered.

## Practice.

Six quick questions. Try each one before the answer.

Question one. Why should solder be fed to the joint, rather than melted on the iron's tip and carried over?

[pause 4]

Solder only wets metal that's above its melting point. Melted on the tip, it lands on parts that may be cooler, and freezes before it bonds: a cold joint. Fed to the joint, it melts only if the parts are hot enough, which proves they are.

Question two. A joint is a dull, round ball sitting on the pad, and the circuit works only when you press on the board. What's wrong, and how do you fix it?

[pause 4]

A cold joint: the solder never wetted the pad. Reheat the pad and lead together, add a little fresh solder, for fresh flux, and let it flow into a concave fillet. If it won't wet, remove the old solder with braid first.

Question three. A lead-free joint is dull grey, but has a smooth, concave fillet. Is it bad?

[pause 4]

Probably not. Lead-free solder cools dull, even when the joint is good. Judge it by shape: a concave fillet that wets both pad and lead is a good joint.

Question four. Why is sixty-three, thirty-seven tin-lead easier for a beginner than sixty, forty?

[pause 4]

Sixty-three, thirty-seven is eutectic: it goes from liquid to solid at one temperature, a hundred and eighty-three degrees. Sixty, forty passes through a pasty range as it cools, and a joint that moves during that moment can set grainy and weak.

Question five. Solder melts slowly on a large ground pad. Should you turn the iron to its maximum?

[pause 4]

Not as a first move. A bigger tip carries more heat at the same temperature, which usually fixes it without the downsides. Higher temperatures burn flux faster, risk lifting the pad, and, by the Health and Safety Executive's figures, can triple the fume between two hundred and fifty and four hundred degrees. Raise the temperature only as far as you need.

Question six. A small fan-and-filter unit sits beside the iron. Is that enough protection from flux fume?

[pause 4]

Not necessarily. These units may not provide adequate control, because their filters miss much of the fume, and blow the rest back into the room. They're for very occasional work. Extraction that captures fume at source, plus good room ventilation and a lower iron temperature, does better.

## Quick recap.

Wetting makes the joint: molten solder bonds only to clean metal above its melting point.

Heat the parts. The iron heats the pad and lead, and they melt the solder. Feed solder to the joint, not the tip.

Flux cleans. It strips oxide, so solder can wet. Rosin-core wire brings it along.

Read the shape. Concave and wetted is good; a dull ball is cold. Also watch for too much, too little, and bridges.

Choose the solder. Sixty-three, thirty-seven tin-lead melts at a hundred and eighty-three degrees, all at once. Lead-free S A C melts at two hundred and seventeen, and cools dull.

The lowest temperature that works: fume can triple from two hundred and fifty to four hundred degrees, and a bigger tip beats a hotter one.

Undo and maintain: braid or a sucker removes solder. Keep the tip tinned.

And heat, fume, and lead: the iron in its stand, extraction at source, hands washed, and glasses on.

[pause 1]

That completes the tools shelf, and the Electronics section. A soldered circuit is only as good as its first power-up, and a bench supply's current limit turns a soldering mistake into a lamp, instead of smoke.

That's the end of Soldering.
