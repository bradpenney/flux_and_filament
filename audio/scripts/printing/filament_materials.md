---
title: "Filament Materials: PLA, PETG, and TPU Compared"
source: src/content/printing/filament_materials.md
---

Flux and Filament. Three D Printing, Printing Basics. Article two: Filament Materials. P L A, P E T G, and T P U Compared.

[pause 1]

P L A is the stiffest of the three common printing plastics, close to the strongest, and the easiest to print. A P L A phone mount works perfectly on a desk for years. Clip the same mount to a car's dashboard, and on the first hot afternoon, it can sag out of shape. In a twenty eighteen Arizona study, dashboards in cars parked in the sun averaged sixty-nine degrees Celsius after an hour, and Bambu's P L A datasheet puts the point where P L A softens under load at fifty-four.

Every filament comes with a datasheet, and three of its questions decide what a plastic is good for.

First, heat. How hot does it have to be to print, and how hot can the finished part get before it gives up?

Second, stiffness. How far does a part bend under a load, and does it spring back, or break?

And third, moisture. How much water does the spool pull out of the air, and what does that do to a print?

This article answers each one for P L A, P E T G, and T P U, using Bambu's datasheets for its P L A Basic, P E T G H F, and T P U ninety-five eh H F, then turns the answers into a two-question way to choose. The phone mount gets its answer in the first section.

P L A, polylactic acid, is the default plastic of desktop printing. P E T G, polyethylene terephthalate glycol-modified, is P E T, the plastic of most clear drink bottles, with glycol added to its recipe. And T P U, thermoplastic polyurethane, is rubbery: it flexes and springs back.

## Question one: heat.

Heat comes into a plastic's life twice: once in the printer, where it has to melt and bond, and again in use, where it has to stay solid.

### In the printer.

Each datasheet recommends a range of nozzle temperatures, and Bambu Studio's eh one mini profile picks one value in each. P L A prints coolest, at two hundred and twenty degrees, within a range of a hundred and ninety to two hundred and thirty. P E T G needs two hundred and forty, and T P U sits between them, at two hundred and thirty. The plate temperatures differ more, because the plate's job is to keep the first layer soft enough to grip: sixty-five degrees for P L A, and seventy for P E T G, on a textured plate, but only thirty for T P U.

These are starting points, not fixed values. Each datasheet gives a range, because colours, brands, and print speeds differ, and the nozzle temperature trades against the bond between layers: hotter plastic stays fluid longer, which helps layers fuse, and also lets it ooze.

### In use.

The other end of the scale is where the finished part lives, and the datasheets measure it in three ways.

Glass transition temperature is where a rigid plastic starts to turn rubbery: sixty degrees for P L A, and sixty-six for P E T G.

Heat deflection temperature is where a standard test bar, carrying a set bending load, sags by a set amount. Under the heavier of two standard loads, it's fifty-four degrees for P L A, and sixty-two for P E T G.

And Vicat softening temperature is where a blunt needle pressed into the plastic sinks in a set depth: fifty-seven degrees for P L A, and seventy for P E T G.

The three are measured differently, but they agree on the important thing. A rigid P L A part starts to give up somewhere in the mid-fifties Celsius, and P E T G holds out about eight to thirteen degrees longer. T P U has none of these numbers on its datasheet, because it's already flexible at room temperature; there is no stiffness to lose.

That's the phone mount answered. A dashboard at sixty-nine degrees is well past P L A's fifty-four to fifty-seven, so a P L A mount can slump; P E T G, at sixty-two to seventy, is right on the edge. The Arizona figure is a hot extreme, but the margin is thin either way. Parts that live with real heat, in a car interior or an engine bay, belong to higher-temperature plastics, such as A S A, acrylonitrile styrene acrylate, and polycarbonate, which are beyond these basics. Engineering Filaments covers them.

## Question two: stiffness.

Heat decides where a part can live. The second question is how it behaves there, under a load: how far it bends, and whether it comes back.

A plastic's stiffness is its Young's modulus: how much stress it takes to stretch it by a given fraction, in megapascals. Bambu measures it on flat-printed bars: two thousand five hundred and eighty megapascals for P L A, one thousand eight hundred and ten for P E T G, and nine point eight for T P U.

Put the numbers in the standard formula for a strip clamped at one end, and an eighty millimetre strip of P L A, ten millimetres wide and two thick, dips five millimetres with about fifty grams hung on its tip. The same strip in P E T G dips seven point one millimetres, one point four times as far, which is exactly the ratio of the two moduli. T P U is about two hundred and sixty times less stiff than P L A, which puts it far outside what the formula can describe: it simply folds over.

Stiffness isn't toughness, and the datasheets measure toughness separately. The impact strength test, I S O one seventy-nine, breaks a small bar with a swinging pendulum, and records the energy it absorbed, in kilojoules per square metre. Here, the two rigid plastics are closer than their reputations. On a plain bar, P E T G H F absorbs thirty-one point five kilojoules per square metre, to P L A Basic's twenty-six point six. With a notch cut into the bar first, which is how a crack starts in real life, P L A absorbs seven point nine, to P E T G's six point two. On Bambu's own numbers, neither is clearly the tougher. T P U is in another class: a hundred and twenty-three, and it stretches more than six hundred and fifty percent before it breaks. It's the plastic for straps and bumpers, and the ninety-five eh in its name is its hardness on the Shore eh scale used for rubbers, which runs to a hundred.

T P U is also the slowest to print. Bambu Studio limits each filament's maximum volumetric speed, the volume of plastic the hotend can melt each second: twenty-one cubic millimetres a second for P L A, eighteen for P E T G, and twelve for T P U. With a zero point four two by zero point two millimetre line, that caps the nozzle's speed at about two hundred and eighty millimetres a second for P L A, and a hundred and sixty for T P U.

## Question three: moisture.

The first two questions are about the finished part. The third is about the spool before it's printed, and it's the one that most often explains a print that worked last month, and fails today.

All three plastics are hygroscopic: they absorb water from the air. Each datasheet gives the saturated water absorption at twenty-five degrees and fifty-five percent humidity: an ordinary indoor day. For a one kilogram spool, that's four point three grams of water in P L A, four point oh grams in P E T G, and ten point eight grams in T P U: about two and a half times as much as the others. The hotend is far above water's hundred degree boiling point, so that water flashes to steam inside the melt, and the bursts show up as rough, bubbly lines, and fine strings between parts.

The fix is to dry the spool, and store it dry. Bambu's datasheets give drying settings of fifty degrees for eight hours for P L A, sixty-five for P E T G, and seventy for T P U, in an oven with even, forced-air heat. The sheets rule out a microwave or a kitchen oven, which can damage the filament. Each sheet asks for storage below twenty percent humidity, which in practice means a sealed box or bag, with desiccant. Notice that P L A's drying temperature is below its fifty-four degree softening point: drying any plastic hotter than it can take ruins it. Drying and Storing Filament covers the signs, the methods, and storage in detail.

## Choosing a plastic.

Two of the three questions turn straight into a choice, and the third applies to whichever plastic is chosen.

First: does the part need to flex, like a strap, a bumper, or a phone case? If it does, it's T P U, flexible and tough. If not, the question is heat: will it get hotter than about fifty degrees, such as in a car, near a motor, or in a sunny window? Anything that will sit above about fifty degrees, comfortably below P L A's fifty-four, is P E T G. Everything else is P L A, which is also the easiest of the three to print well, and the one U L Research Institutes' guidance recommends where possible. It ranks A B S, acrylonitrile butadiene styrene, another common filament, as the highest-emitting of the common types, then nylon, then P L A. Anything hotter than P E T G can take needs an enclosed printer, and a different plastic.

The questions give a default, and the job can overrule it. A part that will be bent and released over and over, like a clip, may want P E T G's lower stiffness even at room temperature, and a print that has to be stiff above fifty degrees may need a thicker P E T G design, to match what P L A would do cool.

## Where you might have seen this.

A plastic ruler shows all three questions at once. Flex it gently, and it springs back: stiffness. Bend it too far, and it snaps without warning, the way P L A does. Leave it on a sunny car dashboard, and it can come back warped. A rubber eraser is the T P U of the desk drawer: so soft it bends at a touch, and very hard to break.

## Practice.

Five questions, using the article's numbers. Try each one before the answer.

Question one. A cable clip will live on a car's dashboard. Using the Arizona study's sixty-nine degrees, which of P L A and P E T G would you print it in, and would you trust either?

[pause 5]

P E T G, but without much margin. Sixty-nine degrees is twelve to fifteen degrees past where P L A softens, so a P L A clip is likely to sag. P E T G softens from sixty-two degrees, by heat deflection, to seventy, by Vicat, so a hot afternoon puts it right at its limit. In a cooler climate, or a car parked in shade, P E T G is a reasonable choice; for a car that bakes in the sun, the part needs a higher-temperature plastic, such as A S A.

Question two. Bambu Studio caps P L A at twenty-one cubic millimetres a second, and T P U at twelve. How fast can the nozzle draw a zero point four two by zero point two millimetre line in each, before it hits that cap? The line's cross-section is about zero point oh seven five four square millimetres.

[pause 6]

Volume per second, divided by volume per millimetre of line, is speed. For P L A: twenty-one over zero point oh seven five four, about two hundred and eighty millimetres a second. For T P U: twelve over zero point oh seven five four, about a hundred and sixty. The slicer slows any move that would need more plastic than that, which is why T P U prints take longer, even with the same settings.

Question three. The same strip bends five millimetres in P L A, and seven point one in P E T G. Show that the ratio comes from the moduli alone.

[pause 5]

The cantilever formula puts the modulus alone in the denominator: everything else, the load, length, width, and thickness, is the same for both strips. So the ratio of the bends is the inverse ratio of the moduli: two thousand five hundred and eighty over one thousand eight hundred and ten is about one point four three, and so is seven point oh seven over four point nine six. A strip with one point four three times the stiffness bends one point four three times less.

Question four. A T P U spool with two hundred and fifty grams left has been sitting out in ordinary room air for weeks. About how much water might it hold, and what should happen before the next print?

[pause 5]

Saturated T P U holds one point oh eight percent of its mass in water, so two hundred and fifty grams holds about two point seven grams. Dry it first: Bambu's datasheet gives seventy degrees for eight hours, in a forced-air oven. Then store it sealed with desiccant, below twenty percent humidity.

Question five. Pick a plastic for each: a desk organizer; a door-stop bumper; and a bracket that holds a small fan near a bench power supply that runs warm, about forty degrees.

[pause 5]

The desk organizer doesn't flex, and stays at room temperature: P L A. The bumper has to absorb knocks and spring back: T P U. The bracket at forty degrees is below the fifty degree line, so P L A is fine, and it's the stiffest of the three; P E T G would also work, with margin to spare, if the supply runs hotter than expected.

## Quick recap.

Three questions on every datasheet: heat, stiffness, and moisture decide what a plastic is good for.

P L A softens in the mid-fifties: heat deflection at fifty-four degrees, and Vicat at fifty-seven. Fine indoors, not on a sunny dashboard.

P E T G holds out longer: sixty-two to seventy degrees before it softens, but it's less stiff than P L A, and not clearly tougher.

T P U flexes and springs back: about two hundred and sixty times less stiff than P L A. Print it slowly, capped at twelve cubic millimetres a second.

Every spool drinks water: four grams per kilogram for P L A and P E T G, and nearly eleven for T P U. Dry it, and store it sealed.

And two questions choose. Flex? T P U. Above about fifty degrees? P E T G. Otherwise, P L A.

[pause 1]

Choosing the plastic picks a profile in the slicer. Next comes Slicing: How a Three D Model Becomes Walls, Infill, and G-code.

That's the end of Filament Materials.
