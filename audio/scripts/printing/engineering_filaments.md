---
title: "Engineering Filaments: ABS, ASA, PC and Nylon Need an Enclosure"
source: src/content/printing/engineering_filaments.md
---

Flux and Filament. Three D Printing, Materials and Fixes. Article two: Engineering Filaments. A B S, A S A, P C and Nylon Need an Enclosure.

[pause 1]

Bambu Lab's own datasheet for its A B S is unusually frank about it. A B S, it says, is known for heat resistance, ultraviolet resistance, and water resistance; "however, the disadvantage is that it warps easily and stinks when printing." That sentence sums up the whole family Bambu calls engineering materials: A B S, A S A, polycarbonate, P C, and nylon, P A, for polyamide, alone or filled with carbon or glass fibre. They do more than P L A and P E T G, and they ask more of the printer, and the room. The eh one mini is an open-frame printer; these plastics are for an enclosed one, such as the P two S.

Three questions cover them.

First, what do they give? Heat resistance well past P E T G, and for A S A, weather resistance.

Second, why do they need an enclosure? They shrink as they cool, and cool air makes a printed part warp.

And third, what else do they ask? Fresh air, drying, and for the fibre-filled ones, a hardened nozzle.

## Question one: what they give.

The main reason to leave P L A and P E T G behind is heat. Filament Materials used two datasheet measures of where a rigid plastic gives up: the heat deflection temperature, where a loaded test bar sags, and the Vicat softening temperature, where a blunt needle sinks in. The same two numbers, from Bambu's datasheets, place the engineering plastics well to the right. P L A Basic softens at fifty-four to fifty-seven degrees, and P E T G H F at sixty-two to seventy. A B S holds to eighty-four to ninety-four, A S A to ninety-two to a hundred and six, and P C to a hundred and seventeen to a hundred and nineteen. The phone mount that slumped in P L A, on a sixty-nine degree dashboard, has fifteen to fifty degrees to spare in these. Each one has a reason to choose it.

A B S, acrylonitrile butadiene styrene, softens about twenty-five degrees above P E T G, and is tough: it takes a knock rather than snapping. It's the general-purpose member of the family.

A S A, acrylonitrile styrene acrylate, is close to A B S in printing, and a little better in heat, and Bambu's datasheet adds "exceptional U V, weather, mechanical, and thermal resistance." It's the one for parts that live outdoors.

P C, polycarbonate, holds out longest of the three, and Bambu's wiki rates it highest of them for heat, impact, and tensile strength.

And nylon composites, such as P A six C F, nylon six with carbon fibre, go further still. Bambu gives P A six C F a heat deflection temperature of a hundred and eighty-six degrees under the lighter of the two standard loads, and the best bonding between layers of the fibre-filled filaments it compares: about twice that of A B S, in impact tests across the layers.

## Question two: why they need an enclosure.

Bambu's compatibility table is blunt: for A B S, A S A, P C, and the nylon composites, an open-frame printer such as the eh one mini is not recommended, and an enclosed printer is. For P A six C F and P P A C F, its guide says outright that they're not compatible with the eh one series.

### Shrinking as they cool.

Every plastic shrinks as it cools; these shrink enough to fight the printer. Bambu's warping guide explains the mechanism: warping "appears due to the fast cooling of the printed layers, which generates stress forces between the layers." A fresh layer is laid hot on one that has already cooled and shrunk, and as the new one shrinks in turn, it pulls on the part beneath it. Across a long, flat part, those pulls add up, and the corners curl off the plate. Pulled hard enough, layers split apart.

### What the enclosure changes.

An enclosed printer keeps the air around the part warm, so each layer cools slowly, and the whole part shrinks more evenly. The A B S, A S A, and P C datasheets each give a chamber temperature of forty-five to sixty degrees. The enclosure doesn't stop the shrinking; it slows it, so the layers shrink together, instead of fighting each other. On an open printer, such as the eh one, Bambu's guide notes, "the temperature around the model will be the same as your room temperature," and warping is common; below twenty degrees, even P L A and P E T G start to warp.

Some enclosed printers heat the chamber directly; Bambu names its H two series and X one E. Others warm it with the bed: for its X one C and P one S, which have no chamber heater, Bambu suggests preheating the bed to its maximum for fifteen minutes before printing in a cold room. Its other advice is aimed at the shrinking itself: keep infill at fifty percent or less, and walls to six or fewer, and keep drafts away from the printer.

## Question three: what else they ask.

Beyond the enclosure, these plastics need three more things from the person printing them.

Fresh air. The A B S datasheet's "stinks when printing" is the noticeable part of a real exposure. U L Research Institutes' guidance on three D printer emissions says that of the common filaments, "A B S filaments typically have higher emissions, followed by Nylon, and then P L A." It recommends good ventilation or a local exhaust fan, keeping the printer away from where people spend time, and not watching it up close while it runs. Bambu's own advice for its engineering filaments is a well-ventilated room, or an air filter or exhaust.

Drying. Every one of these datasheets calls for drying before printing, at eighty degrees for eight hours in an oven, and storage below twenty percent humidity. For P C and the nylon composites, Bambu's table says drying is required.

And a hardened nozzle, for fibre. Bambu's nozzle table marks a hardened steel nozzle as required for glass- and carbon-fibre-filled filaments, such as A B S G F and P A six C F; plain A B S, A S A, and P C don't need one. The fibres are abrasive, and wear a softer nozzle out.

The printing temperatures rise too. A B S and A S A print at two hundred and forty to two hundred and seventy degrees, on a bed at eighty to a hundred. P C prints at two hundred and sixty to two hundred and eighty, on a bed at ninety to a hundred and ten. All three want a chamber at forty-five to sixty degrees, and the plate needs glue for all three, per the datasheets.

## Choosing one.

For most jobs, the answer is still the P L A or P E T G choice from Filament Materials; these plastics are for the parts P E T G can't serve. When a part will sit hotter than P E T G's sixty-two to seventy degrees, choose by what else it faces.

Outdoors, in sun and weather: A S A.

Heat and knocks, indoors: A B S.

The most heat and toughness of the three: P C.

And stiffness and heat beyond all of them: a nylon composite, with a hardened nozzle.

## Where you might have seen this.

Lego bricks have been made mainly from A B S since nineteen sixty-three: it's the plastic that survives being stepped on. A S A's weather resistance puts it in outdoor products, such as siding, outside parts of vehicles, and outdoor furniture.

## Practice.

Four questions on choosing and printing these plastics. Try each one before the answer.

Question one. A replacement flag for a roadside mailbox will spend years in sun, rain, and frost. P L A, P E T G, A B S, or A S A?

[pause 4]

A S A. It's the one Bambu's datasheet describes as having exceptional U V and weather resistance, and it softens at ninety-two to a hundred and six degrees, so a dark part in summer sun is no risk. A B S handles the heat, but not the sun as well; P L A and P E T G soften too low for a part that can sit in the sun all day.

Question two. Someone prints a hundred and fifty millimetre A B S tray on an eh one mini, in a nineteen degree basement. The corners lift halfway through. What went wrong, and what's the fix?

[pause 4]

The printer is open-frame, so the air around the part is the room's nineteen degrees. Each layer cools and shrinks fast, and the stress between layers lifts the corners. Bambu doesn't recommend A B S on an open printer; the fix is an enclosed printer, with the chamber at forty-five to sixty degrees. If the tray can live in P E T G, that's the other answer.

Question three. A P A six C F spool has just arrived for an enclosed printer. What should happen before the first print?

[pause 4]

Dry it, and fit a hardened steel nozzle. Bambu's table says nylon composites must be dried, at seventy-five to eighty-five degrees for eight to twelve hours in a convection oven, and that carbon-fibre filaments require a hardened nozzle, because the fibres wear softer ones out.

Question four. Where should a printer running A B S sit: the home office, or a spare room with a window?

[pause 3]

The spare room, with the window open or an exhaust fan running, and the door closed. U L's guidance ranks A B S highest in emissions of the common filaments, and recommends ventilation, keeping the printer away from where people spend time, and not hovering over it while it prints.

## Quick recap.

The family: A B S, A S A, P C, and nylon, alone or filled with carbon or glass fibre: Bambu's engineering materials.

What they give: heat resistance well past P E T G, weather and U V resistance for A S A, toughness for P C, and stiffness and heat for nylon composites.

Why an enclosure: they shrink as they cool. In cool air, fast-cooling layers pull on each other, and the part warps or splits. An enclosed chamber at forty-five to sixty degrees slows the cooling. Bambu doesn't recommend them on open-frame printers like the eh one mini.

What else: ventilation, since A B S emits more than nylon, and nylon more than P L A; drying at eighty degrees before printing; glue on the plate; and a hardened nozzle for fibre-filled filaments.

And choosing: P L A or P E T G, unless the part needs more. Then A S A outdoors, A B S for heat and knocks, P C for the most of both, and nylon composites beyond that.

[pause 1]

The chamber these plastics need is the same one P L A and P E T G print in. Next comes Enclosed Printers: Heat, Airflow and Filters in a Closed Chamber.

That's the end of Engineering Filaments.
