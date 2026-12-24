---
title: "Package Types: Reading a Component's Physical Shape"
source: src/content/electronics/package_types.md
---

Flux and Filament. Electronics, Components. Article eight: Package Types. Reading a Component's Physical Shape.

[pause 1]

A small transistor and the M C P ninety-seven hundred eh temperature sensor do completely different jobs, yet in a parts bin, they're hard to tell apart: the same black, three-legged half-cylinder. What a component does, and what it looks like, are separate design decisions, and the second one, its package, is standardized across thousands of unrelated parts.

This article covers the handful of package families that account for almost everything you'll meet, and the one distinction that matters most on a beginner's bench: whether a part plugs into a breadboard at all.

Take the ATmega328P, the microcontroller at the heart of the Arduino Uno. In the Uno, it's a black rectangular body with two rows of legs. Now take a different microcontroller doing the same job, an S T M thirty-two: a flat square body with fine metal legs on all four sides, soldered down to a board by machine. Same job, two completely different packages. Neither shape tells you what the part does. Each tells you how it's built, and how it connects to a board, which is exactly what a package describes.

## Two families.

Every package falls into one of two families, and the difference is entirely about how the part physically attaches to a board.

Through-hole parts have long metal legs, meant to pass all the way through holes in a circuit board, and get soldered on the other side; or, on a breadboard, held by the board's internal spring clips. Every part used hands-on anywhere in this section so far has been through-hole, for exactly one reason: it's the only family a breadboard can hold.

Surface-mount parts have short metal legs, or no legs at all, just flat metal pads, and sit on top of a board, soldered to pads on its surface. They're smaller, cheaper to produce in volume, and what almost all modern commercial electronics actually use. No project in this section uses one, deliberately: a breadboard has nothing for a flat pad to grip.

The ATmega328P in the Uno happens to be through-hole, but the same chip, running the same code, also ships in a surface-mount package with legs on all four sides: it's what's inside an Arduino Nano. Package and function are independent choices, and nothing proves it faster than one chip sold in both families. The N E five five five timer chip, for one, comes in a larger eight-pin through-hole body, and a much smaller eight-pin surface-mount body. Same silicon, same function, two completely different packages.

## Through-hole: what you start exploring with.

Through-hole parts are the ones that fit a breadboard, and the ones every project in this section uses. Three shapes cover most of them.

The T O ninety-two. A small black or clear half-cylinder with a flat face, and three legs in a single row. It's used for small transistors, and simple analog I Cs like the M C P ninety-seven hundred eh temperature sensor.

The T O two twenty. A larger plastic body, with a metal tab for bolting to a heatsink, and three thick legs. It's used for voltage regulators and power transistors: anything handling enough current to generate real heat. In this section, the seventy-eight oh five and L M three seventeen regulators come in it, and their heat is the reason for the tab.

And the DIP, the dual in-line package. A black rectangular body, with two parallel rows of legs bent at right angles, one row per side. It's the classic hobbyist I C shape: logic chips, op-amps, and the Arduino Uno's ATmega328P.

## Surface-mount: what's inside nearly everything else.

Surface-mount parts are the other family: smaller, flatter, and soldered onto a board's surface. At the same scale as a through-hole part, you need a magnifying lens to see them properly.

The S O T twenty-three. A few millimetres long, roughly the size of a grain of rice, with three to six short legs splayed out from a small rectangular body. It's the surface-mount equivalent of the T O ninety-two: small transistors, and tiny regulators.

The S O I C, Q F N, and T Q F P family. These range from a small rectangle with legs down both long sides, the S O I C, or small-outline integrated circuit; to a flat square with legs on all four edges, the T Q F P, or thin quad flat pack; to one with no visible legs at all, the Q F N, quad flat no-lead. They hold almost every I C in a modern phone, laptop, or commercial product.

And chip components, named by size, like oh eight oh five, or oh six oh three. No legs: just a tiny rectangular block with two metal end-caps. The numbers are the size in hundredths of an inch: an oh eight oh five is eight hundredths by five hundredths. They're the resistors and capacitors on virtually every modern circuit board: the surface-mount version of the banded resistor. Their value is printed in digits instead of bands. Eight two two means eight, two, then two zeros: eight thousand two hundred ohms, or eight point two kilohms.

Electrostatic discharge can kill a bare I C. Static electricity from your own body can silently damage an integrated circuit, through-hole or surface-mount, before it's ever powered. It's unlikely on a casual breadboard project, but anyone handling bare I Cs regularly should use an anti-static wrist strap or mat, and store spare chips in anti-static foam, or their original packaging, rather than a loose parts bin.

## Why package choice isn't random.

A manufacturer's choice of package is a trade-off between size, heat handling, and how the part gets assembled.

Smaller usually wins for surface-mount: less board space, lower cost at volume, and it's what automated pick-and-place assembly machines, robots that set parts onto boards, are built around.

Through-hole survives more mechanical stress. A leg soldered through a board is harder to rip off than a pad on its surface, which is why connectors and large components often stay through-hole, even in otherwise all surface-mount designs.

And heat dictates the biggest packages. The T O two twenty's metal tab, and the Q F N's exposed thermal pad, both exist to move heat out of the part faster than tiny legs could.

The one trade-off that matters most for where you are right now: through-hole is what a breadboard can hold, full stop. That's why every part in this section so far, the resistors, the L E Ds, the temperature sensor, the Uno's ATmega328P, is through-hole. Surface-mount parts aren't more advanced; they simply don't fit the one piece of prototyping equipment this section relies on. Working with surface-mount means either soldering directly, with a finer-tipped iron and steadier hands than through-hole demands, or using a breakout board: a small adapter circuit board that brings its pads back out to breadboard-friendly pins.

## Reading a package off a datasheet or a parts listing.

Package is one of the first things listed for any component: on a datasheet's cover page, and as a filterable column, usually "Package", or "Package slash Case", on any parts distributor's site. Check it before ordering. The electrical specs of a through-hole and a surface-mount version of the same chip can be identical, and the most common ordering mistake is a part that arrives too small to plug into anything.

## Practice.

Three quick questions. Try each one before the answer.

Question one. A friend describes a part as "a tiny black square, no visible legs, with metal pads only on the underside." Through-hole or surface-mount, and roughly which package family?

[pause 4]

Surface-mount: no legs at all rules out every through-hole family. A tiny black square with pads underneath is a good description of a Q F N package.

Question two. You want to prototype a circuit using a chip that's only sold in an S O I C package. What are your options?

[pause 4]

Either solder it directly onto a custom board or perfboard, with no breadboard, or buy a breakout board: a small adapter printed circuit board, with the chip already soldered on, and its pads broken back out to a row of breadboard-friendly through-hole pins.

Question three. If surface-mount is smaller and cheaper at volume, why does the ATmega328P on an Arduino Uno ship in the bulkier DIP package instead?

[pause 4]

The Uno is a hobbyist and prototyping board, and DIP is what a breadboard and a socket can hold. The Uno even sockets its chip, so it can be pulled out, and reused in a separate project. Arduino sells other boards using the same silicon in surface-mount packages for production use, where board space and cost matter more than breadboard compatibility.

## Quick recap.

Package is not function. What a part does, and how it's physically built, are separate decisions. Unrelated parts, a sensor and a transistor, can share the exact same package.

Two families: through-hole, with long legs through the board, and surface-mount, with flat pads on top of the board. It's the split that decides breadboard compatibility.

This site has been all through-hole. Every part used hands-on so far is through-hole, because that's the only family a breadboard can hold.

And package is a datasheet field. It's listed on every datasheet cover page and distributor listing. Check it before ordering: electrical specs can be identical across packages that aren't interchangeable.

[pause 1]

That completes Components. Every component from here on has a package worth a glance before you buy or wire it. The section continues with Microcontrollers, starting with What Is an Arduino? The Board and Its First Sketch.

That's the end of Package Types.
