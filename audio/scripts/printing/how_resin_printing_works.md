---
title: "How Resin Printing Works: Light, Liquid, and a Part Built Upside Down"
source: src/content/printing/how_resin_printing_works.md
---

Flux and Filament. Three D Printing, Resin Printing. Article one: How Resin Printing Works. Light, Liquid, and a Part Built Upside Down.

[pause 1]

The Kudo three D Bean H R forms each layer from pixels thirty-one micrometres across, about a thirteenth of the width of the zero point four two millimetre line a filament printer like the eh one mini lays. It doesn't draw those pixels one at a time. It hardens the whole layer at once, with three to five seconds of light.

That difference in method explains almost everything else about resin printing: the detail it can reach, the strange upside-down way the part grows, and the care the material needs. Every number about the Bean comes from Kudo three D's manual and product page. This article answers three questions about it.

First, how does light make a solid? The liquid is designed to harden when light of the right colour reaches it.

Second, why does the part grow upside down? Each layer is made against the floor of the tray, then pulled off it.

And third, what happens after the print? The part comes out sticky and soft, and the resin needs handling with care at every step.

## Which Bean?

Kudo three D has made two versions of the Bean, and some of their numbers differ. The original Bean, from its twenty nineteen manual, has pixels forty-seven micrometres across, shaped by a two K liquid-crystal display, an L C D panel, and prints ten to twenty millimetres of height an hour. The current Bean H R has thirty-one micrometre pixels, on a four K mono L C D, and prints about ten millimetres an hour, at thirty micrometre layers. Both use a sixty watt, four hundred and five nanometre light-emitting diode, an L E D, and both build in a space six point eight by twelve by sixteen centimetres. Both are controlled through a web browser, both use the same kind of resin tray, and both work the same way. Where this article gives a number for only one of them, it says which.

## Question one: how does light make a solid?

A filament printer works with heat: it melts a solid plastic, and lets it cool. A resin printer starts with a liquid, and never heats it.

Picture the Bean cut through the middle. At the bottom, an L E D shines up through an L C D screen, whose lit pixels form one layer's shape. Above it is a vat of liquid resin, whose floor is a clear film. The part hangs upside down from a build platform above the vat, and its newest layer is hardening against the film, where the light passes.

The liquid is a photopolymer resin: a liquid plastic mixed with a chemical that starts it hardening when light of a particular colour reaches it. U L Research Institutes' description is short: resin printers "use liquid photopolymer resins that are cured using light". Curing is the word for that hardening. Kudo three D's frequently asked questions page says its resin reacts to light between three hundred and sixty-five and four hundred and twenty nanometres, at the violet end of the visible spectrum and just beyond it, and the Bean's sixty watt L E D shines at four hundred and five nanometres, inside that range. Light is the same kind of wave as a radio wave, at a far higher frequency: four hundred and five nanometres is about seven hundred and forty terahertz.

The light has to harden only the layer's shape, and that's the job of the L C D, a liquid crystal display much like a phone's screen, laid between the L E D and the resin. Each pixel can be switched to block the light or let it through, so the screen shows one layer as a picture: clear where the part should be, and dark everywhere else. The light passes through the clear pixels, through the clear film on the floor of the resin tray, the vat, and hardens a thin layer of the resin just above the film. Every point of the layer is lit at the same moment, so a layer full of detail takes no longer to cure than a plain square.

This is also why resin printing reaches finer detail than filament. A filament printer can't make a feature narrower than the line its nozzle lays: zero point four two millimetres in the standard profile, about two and a half across a millimetre. The Bean's smallest step is one pixel: forty-seven micrometres on the original, and thirty-one on the H R, so twenty-one, or thirty-two, of them fit across a millimetre. Kudo three D aims the Bean at "microfabrications", tiny engineering parts, and lists jewellery, dental models, and miniatures among its uses.

## Question two: why does the part grow upside down?

The light comes from below, so each new layer is made at the bottom of the part, against the vat's floor. The part has to hang from something above.

That's the build platform: a flat metal plate that starts lowered into the resin, one layer's thickness above the film. The first layer cures between the film and the platform, and sticks to the platform. Then the platform rises, the cured layer peels off the film, liquid resin flows back underneath, and the platform comes down again, to one layer above the film, for the next. The part grows downwards from the platform, and comes out of the vat upside down. Kudo three D describes its tray as "bottom-up" for this reason.

Kudo three D's numbers show where the time goes. The Bean H R prints about ten millimetres of height an hour, at thirty micrometre layers, which is about three hundred and thirty-three layers an hour, or ten point eight seconds a layer. Only three to five seconds of that is light. The rest is the lift, the peel, and the return, and they take time, because pulling a freshly cured layer off the film is the hardest moment of every cycle.

### The peel.

Two forces hold a fresh layer to the film. The layer sticks to the film, and the thin film of resin between them resists being pulled apart, the way two wet panes of glass do: the Bean's manual calls it a vacuum force. Together they make the separation force, and almost every rule in Kudo three D's printing guide is about keeping it small.

Lift slowly. "Separation force increases as lifting speed increases."

Keep each layer's area small. A bigger layer takes more force to pull free, so tilting a part to shrink its largest layer helps.

Hollow big parts, and vent them. A solid block has large layers; a hollow one has only its walls. But a hollow part with no hole can trap resin, and act as a suction cup: a force the manual calls "catastrophic". The guide asks for walls at least one and a half millimetres thick, and vent holes at least two millimetres across, close to the platform.

And give the part supports. Like overhangs on a filament printer, any point facing down needs something to hang from. The manual has the part raised five to ten millimetres off the platform on supports, over a thin base, a quarter to three tenths of a millimetre thick, because a thick base shrinks as it cures, and can pull the part off the platform.

When the separation force is large, the Bean's tray lifts with the part, and then drops back. The manual describes this as deliberate: "a peeling movement to reduce the separation force."

The first layer breaks the rule about light. It has to grip the platform harder than it grips the film, so the guide sets its exposure at "at least ten times the baseline exposure time", with the next few layers stepped down to normal. When a part falls off the platform partway through, an underexposed first layer is one of the causes the manual lists, alongside a base that's too thick, weak supports, and too small a lift.

## Question three: what happens after the print?

A part straight off the printer is covered in liquid resin, and isn't fully hard yet. Turning it into a finished part takes several more steps, and they're where most of the handling happens. Until the cure, the part, and everything it touches, carries liquid resin. The manual's sequence:

One: drip. Scrape the resin on top of the platform back into the vat, then tilt the platform, so the resin on the part, and any hiding inside it, runs back too.

Two: wash. Soak the part in isopropyl alcohol, I P A: first for two minutes in a container of older, used I P A, then two minutes in a container of cleaner I P A. The printing guide warns that a part left soaking too long can be damaged.

Three: dry. Leave it, or blow it dry.

Four: remove. Lift the part off the platform with the blade, or metal scraper. The manual's own warning: "Be careful not to cut your fingers."

Five: cure. Finish hardening it with ultraviolet light: "Usually, thirty minutes under a U V lamp is enough." Sunlight works too, turning the part every fifteen minutes for an hour.

And six: trim. Cut the supports off.

The Bean's printing guide adds detail to two of those steps. Its wash is two to five minutes in clean I P A, then, if the part still isn't clean, further two-minute soaks until it is, without shaking parts with fine, dangling features. And it's explicit that the thirty-minute post-cure "only dries up the surface". Full curing depends on the resin and the wall thickness, takes much longer for a solid part than a hollow one, and "could continue for weeks."

### Safety with resin.

Resin printing's hazards are different from a filament printer's. There's no hot nozzle; the risks are chemical, and they start before anything is printed.

Resin is a skin hazard. U L Research Institutes' guidance is that resins, and the solvents used to wash them, "contain sensitizers that can cause allergic reactions and skin irritation". A sensitizer can cause an allergy that builds with repeated contact, so a splash that does nothing the first time can cause a reaction later. Wear nitrile or neoprene chemical-resistant gloves, as U L recommends, whenever you handle liquid resin, a printed part that hasn't been cured, the vat, the platform, or the I P A. The Bean comes with gloves for this.

The other points, each from the source named.

Fumes. U L notes that uncured resin gives off volatile organic compounds "even when the printer is simply loaded and turned off", and that "standard dust masks are not effective" against them. Kudo three D says the Bean "should be operated in a clean open area with air circulation." A room you can air out, away from where anyone sleeps, is the place for it.

The alcohol. Isopropyl alcohol is classified as a "Highly Flammable liquid and vapor" that "Causes serious eye irritation". Keep the wash containers closed when they're not in use, away from flames and heaters, and protect your eyes from splashes.

Waste. Kudo three D's advice is not to pour used resin back into its original bottle, but into a separate dark bottle. For getting rid of liquid resin and used alcohol, follow your municipality's rules for household hazardous waste.

And a young maker. All of the above applies with extra force. The steps with liquid resin and alcohol, one to four, are the ones for an adult to supervise.

### The resin itself.

Resin doesn't keep forever. Kudo three D's answer to how long unused resin lasts is "around six months", and "well over six months" if it's "stored in a cool and totally dark space". Light is what hardens it, so a bottle that has been in a bright room, or open, may have started curing. Resin that has gone thick or lumpy, or that has been stored for years, is worth replacing, rather than testing on a print.

Resin left in the vat needs looking after too. The printing guide's routine:

Strain it. Pour used resin out through a funnel with a fine strainer or filter: solid bits of cured resin left in the vat can damage the film and the L C D when the platform comes down to zero.

Empty the vat between sessions. If the printer won't be used for more than two days, recycle the resin into a bottle that blocks U V light, and is chemically resistant. Clean the vat with dish detergent, gently: no excess force on the film, and no abrasive cleaners, with I P A wiped on gently only if needed.

And mix with fresh. When reusing recycled resin, Kudo three D recommends making at least half of the vat fresh resin, to keep the printing settings steady.

### Looking after the machine.

The Bean's manual lists the parts that wear out, and a second-hand Bean should be checked for each.

The film. The clear film in the vat floor wears with every peel, and the manual gives steps for replacing it. Its life depends on the separation force: printing slowly lengthens it, and repeating the same shape on the same spot shortens it.

The L C D. The manual calls the screen "a consumable": ultraviolet light wears it out, and it needs replacing "once dark spots appear". Keeping it cool, and not printing on the same area every time, extends its life. During printing, the vat should hold at least a hundred and twenty-five millilitres of resin, which keeps the screen from heating up.

And shutting down. The Bean has a small computer inside, and the manual says to shut it down from the software before switching off: "If you switch off the printer directly, the system software may be corrupted."

## Where you might have seen this.

Gel nail polish is a photopolymer resin. It goes on as a liquid, and stays liquid until the hand goes under a small ultraviolet lamp, which hardens it. A resin printer does the same thing to a thin layer of liquid, thousands of times, with a screen deciding where the light falls.

## Practice.

Five questions, using the article's numbers. Try each one before the answer.

Question one. A miniature is twenty millimetres tall. How many layers is that at thirty micrometres, and roughly how long will the Bean H R take?

[pause 5]

Twenty millimetres over zero point oh three is about six hundred and sixty-seven layers. At about ten millimetres of height an hour, twenty millimetres takes about two hours, whatever the miniature's shape, because each layer is lit all at once. Height decides the time, not detail.

Question two. A model has a raised line zero point two millimetres wide. How many pixels wide is it on each Bean, and could the eh one mini print it?

[pause 5]

On the original Bean: zero point two over zero point oh four seven, about four pixels. On the Bean H R: zero point two over zero point oh three one, about six pixels. With its standard zero point four millimetre nozzle, the eh one mini's narrowest line is about zero point four two millimetres, more than twice the feature's width, so it couldn't draw it as a line at all.

Question three. A resin's normal exposure is four seconds. What does the printing guide say the first layer needs, and why?

[pause 4]

"At least ten times the baseline": forty seconds or more. The first layer has to stick to the metal platform more firmly than to the vat's film, or it stays behind on the film when the platform lifts, and the print fails.

Question four. You hollow a large figure to save resin. What two things does the printing guide require, and what happens without the second?

[pause 4]

Walls at least one and a half millimetres thick, and vent holes at least two millimetres across, near the platform. Without a vent, the hollow fills with trapped resin, and acts as a suction cup each time the platform lifts: the vacuum force the manual calls "catastrophic", which can tear the part, or the film.

Question five. A bottle of resin came with a second-hand printer, and nobody knows how old it is. What would you check, and what would you do with it?

[pause 5]

Kudo three D puts unused resin's life at around six months, longer if it's kept cool and completely dark. Check whether it pours freely, and has no lumps or skin, and whether the bottle was stored in the dark. If it's thick, lumpy, or likely years old, replace it, rather than risk a failed print and a dirty vat. Either way, handle it with gloves, and get rid of an old bottle under your municipality's household hazardous waste rules.

## Quick recap.

Light, not heat: a photopolymer resin hardens where four hundred and five nanometre light reaches it.

A screen shapes each layer: the L C D lets light through only the layer's pixels: forty-seven micrometres on the original Bean, and thirty-one on the H R.

The part grows upside down: each layer cures against the vat's film, and is peeled off it as the platform lifts.

Keep the peel gentle: slow lifts, small layers, vented hollows, supports, and a long first exposure.

Wash, then cure: two I P A baths of two minutes, then thirty minutes under U V.

And gloves until it's cured. Resin can cause allergies; work in moving air, and keep I P A away from flames.

[pause 1]

Where a part's supports go, how to find a missing one before printing, and what a resin's safety data sheet asks of you: next comes Resin Supports and Safety: Holding the Part, Protecting Your Skin.

That's the end of How Resin Printing Works.
