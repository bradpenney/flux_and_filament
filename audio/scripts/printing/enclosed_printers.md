---
title: "Enclosed Printers: Heat, Airflow and Filters in a Closed Chamber"
source: src/content/printing/enclosed_printers.md
---

Flux and Filament. Three D Printing, Materials and Fixes. Article three: Enclosed Printers. Heat, Airflow and Filters in a Closed Chamber.

[pause 1]

An enclosed printer's walls trap the heat that the bed and nozzle give off. For A B S, that's the point: a chamber at forty-five to sixty degrees keeps a part from warping as it cools. But most printing is still P L A and P E T G, and for those, the same trapped heat can soften the filament before it reaches the nozzle. Owning an enclosed printer means managing its air for each plastic: holding the heat in for some, letting it out for others, and deciding what happens to the fumes. The examples use a Bambu Lab P two S, with facts from Bambu's wiki for it.

Three questions cover it.

First, what does the enclosure do to P L A and P E T G? It can make the chamber warm enough to soften them in the extruder, so the door sometimes needs to open.

Second, where does the air go? The P two S either draws cool outside air through the chamber, or closes off and recirculates its warm air.

And third, what does the filter catch? Its carbon filter cleans the recirculating air, but it doesn't replace ventilation.

## Question one: what does the enclosure do to P L A and P E T G?

Bambu's filament guide sorts plastics by printer. A B S, A S A, P C, and nylon need an enclosed printer; P L A, P E T G, and T P U are "not prone to warping", and can print on either kind. P E T G gets a note: an enclosure is recommended for it as well, to keep a cold room from weakening the bond between its layers.

The trouble is that a chamber can get warm enough to matter. The guide explains it with each filament's softening temperature, where the plastic begins to soften and deform. If the filament softens in the extruder, the gears flatten it instead of pushing it, and it jams. P L A, P V A, and T P U soften below sixty degrees, and P E T G at sixty to eighty. Those ranges overlap the temperatures a closed chamber can reach: the warm chamber that A B S needs is in the range where P L A starts to soften.

Bambu's rule follows from that. For P L A, P V A, and T P U, when the bed is set above forty-five degrees, it recommends opening the front door, lifting off the top glass cover, or both; for P E T G, the same when the bed is above sixty. The warmer the room, the more it matters, since the chamber starts from the room's temperature.

That threshold is easy to cross by accident. The P two S ships with a textured P E I plate, and Bambu's table gives P L A a bed of forty-five to sixty-five degrees on it; only the cool plate runs P L A at thirty-five to forty-five. On the plate the printer comes with, a P L A print is usually at or over the line.

## Question two: where does the air go?

A closed box needs a way to move its air, and the two common answers differ. Bambu's earlier P one S uses an exhaust fan that pushes warm air out of the chamber. The P two S has no exhaust fan; instead, Bambu's wiki describes an adaptive airflow system: a fan unit that can either draw outside air in, or close off, working with an air filter at the rear right. The printer switches between two modes, according to the filament.

Cooling mode, for P L A and other low-temperature filaments. The unit draws cool outside air into the chamber, across the bed, and the warm air leaves through the vents in the back panel, and the gaps at the purge wiper. The wiki says this keeps the hotend from clogging through overheating, and helps each layer set quickly.

And heating mode, for high-temperature materials. The intake closes, and the chamber air circulates through the filter and back. The P two S has no chamber heater: the bed and hotend warm the air, and the closed loop keeps it warm.

Cooling mode is what changes Bambu's door rule on this printer. The P two S F A Q says drawing outside air in cools the chamber better than an exhaust fan does, and allows P L A and P E T G to print without opening the cover when the room is below thirty degrees. Bambu's recommended room for the P two S is ten to thirty degrees, below eighty-five percent humidity, so in a room it's meant for, the door can usually stay shut. In a hot room, or on a printer without an intake, the general rule from question one still applies. A chamber temperature sensor, inside the front door, reports the chamber temperature on the screen.

## Question three: what does the filter catch?

In heating mode, the air that circulates is the air the plastic is printing into. The P two S F A Q says its filter is activated carbon, which "can effectively filter volatile organic compounds and particles generated during printing", and gives the reasoning for the design: high-temperature filaments such as A B S are the ones more likely to give off toxic gases, so they're the ones that get the filtered loop.

The filter is a consumable. Bambu's replacement guide says to change it after about one thousand four hundred and forty hours of printing, or sooner if it's badly dirty. At three hours of printing a day, that's four hundred and eighty days: a little over a year and three months.

A filter cleans the air inside the box, but the box still opens. U L Research Institutes' guidance for the plastics that emit the most is good ventilation or local exhaust, and the printer away from where people spend time. Bambu treats exhaust as an option on top of the filter. For "users with strict exhaust requirements", it sells an external exhaust fan kit for the P two S, that vents the chamber through a hundred millimetre duct, and adds a "Purify Air After Printing" setting, that runs the exhaust after an A B S or nylon print, to clear the chamber before the door opens.

The practical upshot for engineering filaments: print with the door shut, so the filter does its work, keep the room ventilated, and give the chamber time to clear before opening it.

## Where you might have seen this.

A car's ventilation has the same two settings. Fresh air draws outside air through the cabin and out; recirculate closes the intake, and runs the cabin air through the filter again, keeping it warm in winter, and keeping outside fumes out. The P two S's two modes make the same trade, between cooling, and keeping heat and air in.

## Practice.

Four questions on chambers, air, and filters. Try each one before the answer.

Question one. A long P L A print on a P two S's textured P E I plate, with the bed at fifty-five degrees, jams partway through, in a thirty-two degree summer workshop. The filament at the gears is flattened. What happened, and what would have prevented it?

[pause 5]

The chamber got warm enough to soften the P L A in the extruder. The room is above the thirty degrees that the P two S's cooling mode is rated to handle with the door shut, and the bed is above Bambu's forty-five degree threshold for P L A. Open the front door, or lift off the top glass, or print in a cooler room.

Question two. Which airflow mode does the P two S use for P E T G, and which for A S A? What does each do with the intake?

[pause 4]

P E T G uses cooling mode, with the intake open, drawing outside air through the chamber and out the back. A S A uses heating mode, with the intake closed, and the chamber air recirculating through the carbon filter, while the bed and hotend keep it warm.

Question three. A printer runs about ten hours a week. Roughly how long until the P two S's carbon filter is due, by Bambu's guide?

[pause 4]

One thousand four hundred and forty hours, over ten hours a week, is a hundred and forty-four weeks: about two and three-quarter years. Change it sooner if it's badly dirty.

Question four. Someone plans to print A B S on a P two S in a small bedroom, since the printer has a carbon filter. What's missing from that plan?

[pause 4]

Ventilation, and distance. The filter cleans the recirculating air, but U L's guidance for A B S, the highest emitter of the common filaments, is good ventilation or local exhaust, and keeping the printer away from where people spend time. Bambu sells an exhaust kit for users with strict exhaust requirements; a bedroom calls for exhaust, or a different room.

## Quick recap.

Softening temperature: P L A, P V A, and T P U soften below sixty degrees, and P E T G at sixty to eighty. Soft filament jams in the extruder.

The door rule: Bambu says to open the door, or lift the top glass, for P L A with the bed above forty-five degrees, and P E T G above sixty. More so in a warm room.

P E T G and enclosures: recommended, so a cold room doesn't weaken layer bonding.

Cooling mode on the P two S: outside air drawn in, and warm air out the back. P L A and P E T G print with the cover shut, below a thirty degree room.

Heating mode on the P two S: the intake closed, and the air recirculated through the filter. There's no chamber heater: the bed and hotend warm it.

The carbon filter catches volatile organic compounds and particles. Replace it after about one thousand four hundred and forty printing hours.

And it's not ventilation. The filter cleans the box's air; the room still needs ventilation or exhaust, for A B S and nylon.

[pause 1]

The P two S Combo's other half is its A M S. Next comes Multi-Colour Printing with an A M S: Flushes, Prime Towers and Waste.

That's the end of Enclosed Printers.
