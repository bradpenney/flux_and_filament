---
date: "2026-12-22 22:00"
title: "How Resin Printing Works: Light, Liquid, and a Part Built Upside Down"
description: "How a resin printer like the Kudo3D Bean hardens liquid resin with light, layer by layer, and how to wash, cure and handle the resin safely."
heading: "How Resin Printing Works"
level: Beginner
section: printing
deck:
  file: /downloads/printing/how_resin_printing_works.apkg
  cards: 19
  blurb: "How a screen and 405 nm light cure a whole layer at once, why the part grows upside down and the peel rules, washing and curing, and handling resin safely, on the Kudo3D Bean."
  detail: "16 concept cards and 3 practice problems. They join your *Flux & Filament* deck under *3D Printing*, in *Resin Printing*, beside the cards from any other article you've added."
---

:::about
The first article in **Resin Printing**. The example machine is the Kudo3D Bean; every number about it comes from Kudo3D's manual and product page. [How FDM Printing Works](/printing/how_fdm_printing_works/) covers the filament printers it's compared with.
:::

The Kudo3D Bean HR forms each layer from pixels 31 micrometres (µm) across, about a thirteenth of the width of the 0.42 mm line a filament printer like the A1 mini lays. It doesn't draw those pixels one at a time. It hardens the whole layer at once, with 3 to 5 seconds of light.

That difference in method explains almost everything else about resin printing: the detail it can reach, the strange upside-down way the part grows, and the care the material needs. This article answers three questions about it:

1. **How does light make a solid?** The liquid is designed to harden when light of the right colour reaches it.
2. **Why does the part grow upside down?** Each layer is made against the floor of the tray, then pulled off it.
3. **What happens after the print?** The part comes out sticky and soft, and the resin needs handling with care at every step.

## Which Bean?

Kudo3D has made two versions of the Bean, and some of their numbers differ. The original Bean's manual (revision 1.4, from 2019) and the current Bean HR's product page give these:

| | Original Bean | Bean HR |
|---|---|---|
| Pixel size (XY) | 47 µm | 31 µm |
| Screen that shapes the light | 2K liquid-crystal display (LCD) panel | 4K mono LCD |
| Speed | 10 to 20 mm an hour | about 10 mm an hour at 30 µm layers |
| Light source | 60 W, 405 nm light-emitting diode (LED) | 60 W, 405 nm LED |
| Build volume | 6.8 × 12 × 16 cm | 6.8 × 12 × 16 cm |

Both are controlled through a web browser, both use the same kind of resin tray, and both work the same way. Where this article gives a number for only one of them, it says which.

## Question One: How Does Light Make a Solid?

A filament printer works with heat: it melts a solid plastic and lets it cool. A resin printer starts with a liquid and never heats it.

<figure>
  <img src="/images/printing/how_resin_printing_works/machine.svg" alt="A resin printer in cross-section. At the bottom, a 405 nanometre LED shines up through an LCD screen whose lit pixels form one layer's shape. Above it is a vat of liquid resin whose floor is a clear film. The part hangs upside down from a build platform above the vat, and its newest layer is hardening against the film where the light passes. An arrow shows the platform lifting by one layer." width="760" loading="lazy">
  <figcaption>The Bean, cut through the middle. Light comes up from below, through a screen that blocks it everywhere except the layer's shape.</figcaption>
</figure>

The liquid is a **photopolymer resin**: a liquid plastic mixed with a chemical that starts it hardening when light of a particular colour reaches it. UL Research Institutes' description is short: resin printers "use liquid photopolymer resins that are cured using light". **Curing** is the word for that hardening. Kudo3D's frequently asked questions (FAQ) page says its resin reacts to light between 365 and 420 nanometres (nm), at the violet end of the visible spectrum and just beyond it, and the Bean's 60-watt [LED](/electronics/diodes_and_leds/) shines at 405 nm, inside that range. Light is the same kind of wave as [a radio wave](/radio/what_is_a_radio_wave/), at a far higher frequency: 405 nm is about 740 terahertz.

The light has to harden only the layer's shape, and that's the job of the **LCD**, a liquid crystal display much like a phone's screen, laid between the LED and the resin. Each pixel can be switched to block the light or let it through, so the screen shows one layer as a picture: clear where the part should be, dark everywhere else. The light passes through the clear pixels, through the clear film on the floor of the resin tray (the **vat**), and hardens a thin layer of the resin just above the film. Every point of the layer is lit at the same moment, so a layer full of detail takes no longer to cure than a plain square.

This is also why resin printing reaches finer detail than filament.

<figure>
  <img src="/images/printing/how_resin_printing_works/pixels.svg" alt="Three one-millimetre squares, seen from above, to scale. In the first, the A1 mini's 0.42 mm lines fit about 2.4 across. In the second, the original Bean's 47 micrometre pixels fit 21 across. In the third, the Bean HR's 31 micrometre pixels fit 32 across." width="760" loading="lazy">
  <figcaption>The finest step each machine can make, in one square millimetre. A filament printer's line is set by its nozzle; a resin printer's pixel is set by its screen.</figcaption>
</figure>

A filament printer can't make a feature narrower than the line its nozzle lays, 0.42 mm in [Slicing](/printing/slicing/)'s standard profile. The Bean's smallest step is one pixel: 47 µm on the original, 31 µm on the HR, so 21 or 32 of them fit across a millimetre. Kudo3D aims the Bean at "microfabrications", tiny engineering parts, and lists jewellery, dental models and miniatures among its uses.

## Question Two: Why Does the Part Grow Upside Down?

The light comes from below, so each new layer is made at the bottom of the part, against the vat's floor. The part has to hang from something above.

That's the **build platform**: a flat metal plate that starts lowered into the resin, one layer's thickness above the film. The first layer cures between the film and the platform and sticks to the platform. Then the platform rises, the cured layer peels off the film, liquid resin flows back underneath, and the platform comes down again to one layer above the film for the next. The part grows downwards from the platform, and comes out of the vat upside down. Kudo3D describes its tray as "bottom-up" for this reason.

<figure>
  <img src="/images/printing/how_resin_printing_works/cycle.svg" alt="A timeline of one layer on the Bean HR, about 10.8 seconds: 3 to 5 seconds of light, drawn at 4, while the layer hardens; then the platform lifts and the layer peels off the film; then it lowers back down and resin flows in underneath." width="760" loading="lazy">
  <figcaption>One layer, about 10.8 seconds on the Bean HR. Only a third of that is light; the rest is moving the part to make room for the next layer.</figcaption>
</figure>

Kudo3D's numbers show where the time goes. The Bean HR prints about 10 mm of height an hour at 30 µm layers, which is about 333 layers an hour, or 10.8 seconds a layer. Only 3 to 5 seconds of that is light. The rest is the lift, the peel and the return, and they take time because pulling a freshly cured layer off the film is the hardest moment of every cycle.

### The Peel

Two forces hold a fresh layer to the film. The layer sticks to the film, and the thin film of resin between them resists being pulled apart, the way two wet panes of glass do: the Bean's manual calls it a **vacuum force**. Together they make the **separation force**, and almost every rule in Kudo3D's printing guide is about keeping it small:

- **Lift slowly.** "Separation force increases as lifting speed increases."
- **Keep each layer's area small.** A bigger layer takes more force to pull free, so tilting a part to shrink its largest layer helps.
- **Hollow big parts, and vent them.** A solid block has large layers; a hollow one has only its walls. But a hollow part with no hole can trap resin and act as a suction cup, a force the manual calls "catastrophic". The guide asks for walls at least 1.5 mm thick and vent holes at least 2 mm across, close to the platform.
- **Give the part supports.** Like overhangs on a filament printer, any point facing down needs something to hang from. The manual has the part raised 5 to 10 mm off the platform on supports, over a thin base 0.25 to 0.3 mm thick, because a thick base shrinks as it cures and can pull the part off the platform.

When the separation force is large, the Bean's tray lifts with the part and then drops back. The manual describes this as deliberate: "a peeling movement to reduce the separation force."

The first layer breaks the rule about light. It has to grip the platform harder than it grips the film, so the guide sets its exposure at "at least 10 times the baseline exposure time", with the next few layers stepped down to normal. When a part falls off the platform partway through, an underexposed first layer is one of the causes the manual's FAQ lists, alongside a base that's too thick, weak supports and too small a lift.

## Question Three: What Happens After the Print?

A part straight off the printer is covered in liquid resin, and isn't fully hard yet. Turning it into a finished part takes several more steps, and they're where most of the handling happens.

<figure>
  <img src="/images/printing/how_resin_printing_works/after.svg" alt="Six steps after a resin print, from the Bean's manual: 1, drip, tilting the platform so resin runs back into the vat; 2, wash in isopropyl alcohol, two minutes in a used bath and two in a clean one; 3, dry; 4, remove the part from the platform with the scraper, away from your fingers; 5, cure for 30 minutes under a UV lamp or an hour in the sun, turned every 15 minutes; 6, trim the supports. Gloves stay on until the part is cured." width="760" loading="lazy">
  <figcaption>The Bean manual's finishing steps. Until step 5, the part and everything it touches carries liquid resin.</figcaption>
</figure>

The manual's sequence:

1. **Drip.** Scrape the resin on top of the platform back into the vat, then tilt the platform so the resin on the part, and any hiding inside it, runs back too.
2. **Wash.** Soak the part in isopropyl alcohol (IPA), first for 2 minutes in a container of older, used IPA, then 2 minutes in a container of cleaner IPA. The printing guide warns that a part left soaking too long can be damaged.
3. **Dry.** Leave it, or blow it dry.
4. **Remove.** Lift the part off the platform with the blade or metal scraper. The manual's own warning: "Be careful not to cut your fingers."
5. **Cure.** Finish hardening it with ultraviolet light: "Usually, 30 minutes under an UV lamp is enough." Sunlight works too, turning the part every 15 minutes for an hour.
6. **Trim.** Cut the supports off.

The Bean's printing guide adds detail to two of those steps. Its wash is 2 to 5 minutes in clean IPA, then, if the part still isn't clean, further 2-minute soaks until it is, without shaking parts with fine, dangling features; like the manual, it warns that soaking too long can damage the surface. And it's explicit that the 30-minute post-cure "only dries up the surface". Full curing depends on the resin and the wall thickness, takes much longer for a solid part than a hollow one, and "could continue for weeks." [Designing for Print](/printing/design_for_print/#designing-for-resin) covers hollowing a part, with the vent holes it needs.

### Safety With Resin

Resin printing's hazards are different from a filament printer's. There's no hot nozzle; the risks are chemical, and they start before anything is printed.

:::danger[Resin Is a Skin Hazard]
UL Research Institutes' guidance is that resins and the solvents used to wash them "contain sensitizers that can cause allergic reactions and skin irritation". A **sensitizer** can cause an allergy that builds with repeated contact, so a splash that does nothing the first time can cause a reaction later. Wear nitrile or neoprene chemical-resistant gloves, as UL recommends, whenever you handle liquid resin, a printed part that hasn't been cured, the vat, the platform or the IPA. The Bean comes with gloves for this.
:::

The other points, each from the source named:

- **Fumes.** UL notes that uncured resin gives off volatile organic compounds (VOCs) "even when the printer is simply loaded and turned off", and that "standard dust masks are not effective" against them. Kudo3D says the Bean "should be operated in a clean open area with air circulation." A room you can air out, away from where anyone sleeps, is the place for it.
- **The alcohol.** Isopropyl alcohol is classified as a "Highly Flammable liquid and vapor" that "Causes serious eye irritation". Keep the wash containers closed when they're not in use, away from flames and heaters, and protect your eyes from splashes.
- **Waste.** Kudo3D's advice is not to pour used resin back into its original bottle, but into a separate dark bottle. For getting rid of liquid resin and used alcohol, follow your municipality's rules for household hazardous waste.
- **A young maker.** All of the above applies with extra force. The steps with liquid resin and alcohol, 1 to 4 above, are the ones for an adult to supervise.

### The Resin Itself

Resin doesn't keep forever. Kudo3D's answer to how long unused resin lasts is "around 6 months", and "well over 6 months" if it's "stored in a cool and totally dark space". Light is what hardens it, so a bottle that has been in a bright room, or open, may have started curing. Resin that has gone thick or lumpy, or that has been stored for years, is worth replacing rather than testing on a print.

Resin left in the vat needs looking after too. The printing guide's routine:

- **Strain it.** Pour used resin out through a funnel with a fine strainer or filter: solid bits of cured resin left in the vat can damage the film and the LCD when the platform comes down to zero.
- **Empty the vat between sessions.** If the printer won't be used for more than 2 days, recycle the resin into a bottle that blocks UV light and is chemically resistant (the FAQ's advice is a separate dark bottle, not the original). Clean the vat with dish detergent, gently: no excess force on the film and no abrasive cleaners, with IPA wiped on gently only if needed.
- **Mix with fresh.** When reusing recycled resin, Kudo3D recommends making at least half of the vat fresh resin, to keep the printing settings steady.

### Looking After the Machine

The Bean's manual lists the parts that wear out, and a second-hand Bean should be checked for each:

- **The film.** The clear film in the vat floor wears with every peel, and the manual gives steps for replacing it. Its life depends on the separation force: printing slowly lengthens it, and repeating the same shape on the same spot shortens it.
- **The LCD.** The manual calls the screen "a consumable": ultraviolet light wears it out, and it needs replacing "once dark spots appear". Keeping it cool and not printing on the same area every time extends its life. During printing the vat should hold at least 125 ml of resin, which keeps the screen from heating up.
- **Shutting down.** The Bean has a small computer inside, and the manual says to shut it down from the software before switching off: "If you switch off the printer directly, the system software may be corrupted."

## Where You Might Have Seen This

Gel nail polish is a photopolymer resin. It goes on as a liquid and stays liquid until the hand goes under a small ultraviolet lamp, which hardens it. A resin printer does the same thing to a thin layer of liquid, thousands of times, with a screen deciding where the light falls.

## Practice

These use the article's numbers: 31 µm pixels and about 10 mm of height an hour at 30 µm layers for the Bean HR, 47 µm pixels for the original Bean, and the printing guide's rules.

::::question[1. Layers in a Miniature]{collapsed}
A miniature is 20 mm tall. How many layers is that at 30 µm, and roughly how long will the Bean HR take?

:::tip[Solution]{collapsed}
20 mm ÷ 0.030 mm ≈ **667 layers**. At about 10 mm of height an hour, 20 mm takes about **2 hours**, whatever the miniature's shape, because each layer is lit all at once. Height decides the time, not detail.
:::
::::

::::question[2. A Fine Detail]{collapsed}
A model has a raised line 0.2 mm wide. How many pixels wide is it on each Bean, and could the A1 mini print it?

:::tip[Solution]{collapsed}
On the original Bean: 0.2 ÷ 0.047 ≈ **4 pixels**. On the Bean HR: 0.2 ÷ 0.031 ≈ **6 pixels**. With its standard 0.4 mm nozzle, the A1 mini's narrowest line is about 0.42 mm, more than twice the feature's width, so it **couldn't** draw it as a line at all.
:::
::::

::::question[3. The First Layer's Light]{collapsed}
A resin's normal exposure is 4 seconds. What does the printing guide say the first layer needs, and why?

:::tip[Solution]{collapsed}
"At least 10 times the baseline": **40 seconds or more**. The first layer has to stick to the metal platform more firmly than to the vat's film, or it stays behind on the film when the platform lifts, and the print fails.
:::
::::

::::question[4. Hollowing a Figure]{collapsed}
You hollow a large figure to save resin. What two things does the printing guide require, and what happens without the second?

:::tip[Solution]{collapsed}
Walls **at least 1.5 mm thick**, and **vent holes at least 2 mm across**, near the platform. Without a vent, the hollow fills with trapped resin and acts as a suction cup each time the platform lifts: the vacuum force the manual calls "catastrophic", which can tear the part or the film.
:::
::::

::::question[5. The Old Bottle]{collapsed}
A bottle of resin came with a second-hand printer, and nobody knows how old it is. What would you check, and what would you do with it?

:::tip[Solution]{collapsed}
Kudo3D puts unused resin's life at **around 6 months**, longer if it's kept cool and completely dark. Check whether it pours freely and has no lumps or skin, and whether the bottle was stored in the dark. If it's thick, lumpy or likely years old, replace it rather than risk a failed print and a dirty vat. Either way, handle it with gloves, and get rid of an old bottle under your municipality's household hazardous waste rules.
:::
::::

## Quick Recap

:::recap
- **Light, not heat**
  A photopolymer resin hardens where 405 nm light reaches it.
- **A screen shapes each layer**
  The LCD lets light through only the layer's pixels: 47 µm on the original Bean, 31 µm on the HR.
- **The part grows upside down**
  Each layer cures against the vat's film and is peeled off it as the platform lifts.
- **Keep the peel gentle**
  Slow lifts, small layers, vented hollows, supports, and a long first exposure.
- **Wash, then cure**
  Two IPA baths of 2 minutes, then 30 minutes under UV.
- **Gloves until it's cured**
  Resin can cause allergies; work in moving air, and keep IPA away from flames.
:::

::flashcards

## What's Next

Where a part's supports go, how to find a missing one before printing, and what a resin's safety data sheet asks of you: **[Resin Supports and Safety](/printing/resin_safety_and_supports/)**. For the other way to print a part, with melted plastic drawn in lines, [How FDM Printing Works](/printing/how_fdm_printing_works/) starts Printing Basics.

## Further Reading

**Kudo3D**

- [Bean 3D Printer](https://www.kudo3d.com/bean-3d-printer/) — the Bean HR's specifications
- [Bean User Manual v1.4](https://www.dropbox.com/s/bsbgpjf0hr418vl/Bean%20User%20Manual%20v1.4.pdf?dl=0) — set-up, the printing flow, finishing steps, film and LCD replacement
- [Bean Printing Guide v1.1](https://www.dropbox.com/s/khlvgefbmk0j4ew/Bean%20Printing%20Guide%20v1.1.pdf?dl=0) — supports, hollowing, exposure and the separation force
- [Kudo3D FAQ](https://www.kudo3d.com/faq/) — resin shelf life, storage, and where used resin goes

**Safety**

- [3D Printing — UL Research Institutes' Chemical Insights](https://chemicalinsights.ul.org/3d-printing/) — what resin and filament printers emit, and the gloves and ventilation to use
- [Isopropanol — PubChem](https://pubchem.ncbi.nlm.nih.gov/compound/Isopropanol) — the washing solvent's hazard classification

**Related Articles**

- [How FDM Printing Works](/printing/how_fdm_printing_works/) — the filament alternative: lines, layers and heat
- [Slicing](/printing/slicing/) — the 0.42 mm line this article compares the Bean's pixels with
