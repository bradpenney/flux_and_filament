---
title: "Diodes and LEDs: One-Way Valves for Current"
source: src/content/electronics/diodes_and_leds.md
---

Flux and Filament. Electronics, Components. Article three: Diodes and L E Ds. One-Way Valves for Current.

[pause 1]

Wire a red L E D and a blue L E D to two pins of an Arduino Uno, each through its own two hundred and twenty ohm resistor. Both light, but the red one is clearly brighter, drawing about fourteen milliamps against the blue's eight. Same pin voltage, same resistor. Move both to a three point three volt board, like an E S P thirty-two, and the red still glows, while the blue barely lights at all.

Two ideas explain it.

First, a diode is a one-way valve. Current passes in one direction only, and only once the voltage across it reaches the diode's forward voltage. Above that, the diode's voltage hardly changes, however much current flows.

Second, the forward voltage is set by what the diode is made of, and for an L E D, that means by the colour of its light. Bluer light needs a higher voltage, which leaves less for the resistor, and the resistor is what sets the current.

## Inside a diode: the P N junction.

A diode is a single slab of silicon, or another semiconductor, doped two ways. There are two kinds of doped silicon: N-type, with spare free electrons, and P-type, with holes where electrons are missing. A diode is one of each, joined at a P N junction.

Right at the junction, free electrons from the N side drift across, and fill holes on the P side. That leaves a thin layer on either side of the boundary with no free carriers at all, the depletion zone, which behaves like an insulator. What happens next depends on which way a voltage is applied.

Forward biased, with positive on the P side and negative on the N side, the supply pushes electrons and holes toward the junction. The depletion zone shrinks, and once the push is strong enough, current flows.

Reverse biased, the other way round, the supply pulls the carriers away from the junction. The zone widens, and only a tiny leakage current flows: a few microamps for a typical L E D.

The P side is the anode, and the N side is the cathode. Conventional current flows anode to cathode. The electrons themselves drift the other way, cathode to anode.

## Idea one: a one-way valve.

A plumber's check valve is the physical picture: a hinged flap, held shut by a light spring. Push water forward hard enough to beat the spring, and the flap swings open. Push backward, and the water presses the flap against its seat, sealing it tighter. The spring is the forward voltage. Breakdown is the flap finally giving way.

## Reading the part and the symbol.

Because direction matters, every diode is marked. On the schematic symbol, the triangle points the way conventional current flows, and the bar is the cathode. On the part itself, a painted band marks the cathode, so the band and the bar match. An L E D's longer leg is its anode, and the rim around its base has a flat edge on the cathode side.

## The forward voltage.

An L E D's current behaves like a wall: almost nothing, then a near-vertical climb. Every diode has that wall; they differ in where it stands.

Silicon diodes conduct from about zero point six volts, and sit around zero point seven at small currents. The one N four one four eight small-signal diode is rated at zero point six two to zero point seven two volts at five milliamps. The one N four oh oh one rectifier is rated at zero point nine three volts typical, and one point one maximum, when carrying a full amp.

Schottky diodes join a metal to silicon, instead of P to N silicon, and drop much less. The one N five eight one seven is rated at zero point three two volts at a hundred milliamps, and zero point four five volts at one amp.

L E Ds are made from compound semiconductors, such as gallium arsenide and gallium nitride, and their forward voltages run from under two volts to over three, depending on colour.

At twenty milliamps, roughly: a Schottky at about a quarter of a volt, a silicon diode at zero point seven, a red L E D at one point eight five, green at two point two, and blue at three point three.

The steepness is the important part. Once a diode conducts, its voltage changes by only a fraction of a volt, while the current changes many times over. A diode behaves less like a resistor, and more like a small, fixed voltage drop, and that one fact explains most of what diodes are used for.

## Reverse: blocking, then breakdown.

In reverse, a diode blocks until the voltage reaches its reverse breakdown, where the junction gives way and current rushes through. Rectifier diodes are built to block a lot: the one N four oh oh one to four oh oh seven family runs from fifty volts up to a thousand. L E Ds are not. Kingbright's datasheets for its common five millimetre L E Ds rate them for just five volts in reverse. Breakdown usually destroys an ordinary diode, but one family, the Zener diode, is built to work there.

## Idea two: colour sets the voltage.

An L E D makes light at the junction itself. Each electron that crosses and drops into a hole gives up a fixed amount of energy, and in an L E D, that energy leaves as a single particle of light, a photon. The energy per photon depends on the semiconductor, and the photon's energy is its colour: shorter wavelengths, toward blue, carry more energy than longer ones, toward red.

The energy of one photon is Planck's constant times the speed of light, divided by the wavelength. Measured in electron-volts, the energy one electron gains crossing one volt, that energy turns out to be close to the L E D's forward voltage. Each electron has to be pushed through at least that many volts, to have that much energy to give.

Kingbright's datasheets show it. Red, at six hundred and forty nanometres: a photon energy of one point nine four electron-volts, and a forward voltage of one point eight five volts typical, two and a half maximum, at twenty milliamps. Green, at five hundred and sixty-eight nanometres: two point one eight electron-volts, and two point two volts typical, two and a half maximum. Blue, at four hundred and sixty-five nanometres: two point six seven electron-volts, and three point three volts typical, four maximum.

Red and green sit close to their photon energy. Blue needs well over, about zero point six volts more, because the gallium nitride it's made from loses more along the way, in the resistance of its own layers and contacts. White L E Ds are blue L E Ds coated with a phosphor that turns some of the blue into yellow, so they share the blue's forward voltage. Past blue, violet photons carry more energy still: the four hundred and five nanometre L E D in a resin printer delivers three point oh six electron-volts a photon, the colour its liquid resin is made to harden under.

## The puzzle, solved.

The resistor gets whatever voltage the L E D doesn't take, and Ohm's Law turns that into the current. The current is the supply voltage, minus the forward voltage, divided by the resistance.

From a five volt pin, through two hundred and twenty ohms: the red L E D gets five minus one point eight five, divided by two twenty, about fourteen milliamps. The blue gets five minus three point three, divided by two twenty, about eight.

From a three point three volt pin: the red gets about seven milliamps. The blue gets three point three minus three point three: about zero.

On a three point three volt board, the blue L E D has almost nothing left over for the resistor. In practice it glows faintly, because at well under a milliamp, its forward voltage is a little lower than the twenty milliamp figure, but it's dim, and its brightness varies from one L E D to the next. The fix is a smaller resistor, or a supply with more headroom.

## Sizing an L E D resistor.

The same formula, turned round, sizes the resistor for any L E D, from any supply: the resistance is the supply voltage minus the forward voltage, divided by the current you want.

First, take the forward voltage from the datasheet, at the current you plan to use. Without one, use about two volts for red, yellow, or green, and about three point two for blue or white.

Second, choose a current comfortably inside the L E D's rating. Kingbright's red is rated for thirty milliamps continuous. Ten to fifteen milliamps is plenty bright for an indicator, and much kinder to a microcontroller pin.

Third, round up to the next standard value from the E-series, which keeps the current at or below your target.

And fourth, check the worst case with the datasheet's maximum forward voltage, and check the resistor's power, as the current squared, times the resistance.

Three worked examples.

A red L E D on a five volt Arduino pin, at fifteen milliamps. Five minus one point eight five, divided by zero point oh one five, is two hundred and ten ohms, so two hundred and twenty, giving fourteen milliamps. At the two and a half volt maximum forward voltage, it would still get eleven milliamps: no visible difference.

A blue L E D on the same pin, at fifteen milliamps. Five minus three point three, divided by zero point oh one five, is about a hundred and thirteen ohms, so a hundred and twenty, giving fourteen milliamps. At the four volt maximum, it drops to eight milliamps, still clearly lit.

Two red L E Ds in series from nine volts, at fifteen milliamps. The string needs twice one point eight five, three point seven volts, so nine minus three point seven, divided by zero point oh one five, is about three hundred and fifty-three ohms, so three hundred and ninety, giving thirteen point six milliamps. The resistor dissipates five point three squared, over three ninety, about seventy-two milliwatts: well inside a quarter watt part.

The article has a calculator that does this sizing for any L E D.

## Why a resistor, and not just the right voltage?

If a red L E D wants one point eight five volts, why not feed it exactly one point eight five and skip the resistor? Because the wall is too steep to stand on. A tiny change in voltage makes a large change in current, and the forward voltage itself moves with temperature: Kingbright's red falls by one point nine millivolts for every degree it warms.

Warm an L E D held at exactly one point eight five volts by thirty degrees, which an L E D running near its limit easily manages, and its forward voltage drops by about fifty-seven millivolts. Fed from a fixed voltage, the modelled current roughly triples, from twenty milliamps to about sixty, double its rating. More current means more heat, which lowers the forward voltage further: a runaway that ends with a dead L E D. With a two hundred and twenty ohm resistor in series, the same fifty-seven millivolt shift changes the current by zero point two six milliamps. The resistor turns the wall into a gentle slope that holds the current steady.

The same steepness rules out a common shortcut for several L E Ds. Each L E D with its own resistor is correct. Several L E Ds in series with one resistor is correct too: one current through all of them. But several L E Ds in parallel, sharing one resistor, is wrong. No two L E Ds have exactly the same forward voltage, so the one with the lowest takes most of the current, and glows brightest.

## The diode family.

All diodes are one-way valves; they differ in what they're optimized for. And every one of them carries its band on the cathode end.

The rectifier is built for current and reverse voltage. The one N four oh oh one to four oh oh seven carry one amp, survive a thirty amp surge for one cycle, and block fifty to a thousand volts in reverse. That reverse rating is the peak inverse voltage: the largest reverse voltage the diode can block without breaking down. The onsemi datasheet calls it the peak repetitive reverse voltage. Rectifiers turn AC into DC in power supplies, and give reverse-polarity protection.

The small-signal diode is built for speed at small currents. The one N four one four eight switches off in four nanoseconds, and blocks a hundred volts. It's used in logic, protecting inputs, and signal circuits.

The Schottky is built for a low forward drop. A metal-to-silicon junction gives the one N five eight one seven zero point four five volts at one amp, half a silicon rectifier's, but only twenty volts of reverse blocking. It's used in low-voltage power circuits, where every tenth of a volt wasted is heat.

The Zener is built for a precise, survivable reverse breakdown. The one N four seven three three eh breaks down at five point one volts, plus or minus five percent, and is meant to sit there. It's used as a simple voltage reference or regulator, connected in reverse.

The L E D is built for light. Its forward voltage is set by colour, with only five volts of reverse blocking. It's used in indicators, displays, and lighting.

And two more. The photodiode is a junction built to catch light rather than make it. Held in reverse, it passes a current proportional to the light falling on it. The varactor is a reverse-biased junction used as a capacitor whose value changes with the voltage, because the depletion zone is a gap between two conductors. Varactors tune radios electronically.

## What diodes do in circuits.

Almost every diode in a circuit is doing one of a handful of jobs, and each is a direct use of the one-way valve, or the fixed drop.

## Reverse-polarity protection.

Connect a radio's power leads the wrong way round, and its electronics can be destroyed in an instant. A diode in series with the positive lead stops that: connected correctly, it conducts; reversed, it blocks. This is the reason a diode appears in the power lead of so much mobile gear, and it's a question on the Canadian amateur radio Basic exam.

The price is the forward drop, all the time. A silicon rectifier drops close to a volt, so a radio drawing ten amps loses about ten watts in the diode as heat, and gets a volt less supply. A Schottky diode halves the loss. High-current equipment often uses a fuse, with a diode connected across the supply instead, cathode to positive. In normal use, it does nothing; connected backwards, it shorts the supply, and blows the fuse.

## Rectification: AC to DC.

AC reverses direction many times a second, and a diode only lets one direction through. That's rectification, the first step of every power supply that turns mains into DC.

A single diode passes only the positive half-cycles. That's half-wave rectification, which leaves pulsating DC: always one direction, but bumping between zero and the peak. Four diodes arranged in a bridge steer both halves of the cycle the same way through the load: full-wave rectification. A capacitor then fills on each peak, and smooths the bumps.

In a bridge, the AC feeds two opposite corners of a diamond of four diodes. The cathodes meet at one corner, the positive DC output, and the anodes at the other, the negative. On each half-cycle, current passes through two diodes in series, so the output is two forward drops below the AC peak. Twelve volts AC peaks at about seventeen volts, and the bridge's two drops leave roughly fifteen and a half.

## Voltage reference: the Zener.

A Zener diode connected in reverse, with a resistor to limit its current, holds the voltage across it close to its rated breakdown voltage, even as the supply varies. Feed a one N four seven three three eh from a nine volt battery through a three hundred and ninety ohm resistor, and take the output across the Zener. The resistor drops nine minus five point one, three point nine volts, and passes three point nine over three ninety: ten milliamps, shared between the Zener and whatever is connected to the output. The Zener takes whatever current keeps its voltage at five point one volts. It's simple and robust, but wasteful, and it only works for light loads. The voltage regulators that power real projects are a later article.

## Taming a coil: the flyback diode.

A changing magnetic field makes a voltage. Switch off the current to a relay or motor coil, and its collapsing field produces a reverse spike many times the supply voltage, enough to destroy the transistor that switched it. A diode connected across the coil, cathode to the positive side, does nothing in normal use, and gives that spike a harmless path to die away. Every relay a microcontroller drives needs one.

## Detection.

A diode also pulls the audio out of an AM radio signal, by passing only one half of the rapidly alternating radio wave, so that its average follows the sound. The oldest radio receivers, the crystal sets, used little more than an antenna, a tuned circuit, and a diode. This job is called detection.

## Measuring a diode.

Most multimeters have a diode test setting, marked with the diode symbol. It pushes a small current, about a milliamp, through the part, and displays the voltage across it.

With the red probe on the anode and black on the cathode, a good silicon diode reads about zero point five to zero point seven volts, a Schottky about zero point two to zero point three, and a red L E D around one point six to one point eight, often glowing faintly as it does.

With the probes reversed, the meter reads O L, "over limit", meaning open.

Low readings both ways means the diode has failed short. O L both ways means it has failed open. Some meters can't push enough voltage to light a blue or white L E D, so they read O L both ways on a perfectly good one.

Readings are lower than the datasheet's twenty milliamp figures, because the meter's test current is so small: further down the wall.

## Safety.

Diodes and L E Ds at hobby voltages are harmless to touch. The risks are to the parts, and to eyes.

Respect reverse voltage, current, and heat. An L E D is rated for only five volts in reverse, so never connect one backwards across a supply higher than that, and never run one without a series resistor. Rectifier diodes carrying real current get hot: a one N four oh oh one at its full one amp dissipates close to a watt. Very bright L E Ds, especially high-power white and blue ones, can harm eyes at close range. Don't stare into one, and never into a laser diode. And rectifiers inside mains-powered supplies sit at mains voltage, and the capacitor safety rules apply to the smoothing capacitors beside them.

## Practice.

Six quick questions. Try each one before the answer.

Question one. A diode's symbol has the triangle pointing right, with the bar on the right. Which side is the cathode, and which way does conventional current flow through it?

[pause 4]

The bar, on the right, is the cathode. Conventional current flows the way the triangle points: left to right, anode to cathode. Electrons drift the other way, cathode to anode.

Question two. A green L E D, two point two volts at twenty milliamps, should run at ten milliamps from a five volt supply. What resistor, and what current does the standard value give?

[pause 6]

Five minus two point two, divided by zero point oh one, is two hundred and eighty ohms. Round up to the next E twelve value, three hundred and thirty ohms, which gives about eight and a half milliamps. In the E twenty-four series, three hundred ohms would give nine point three.

Question three. Why does a white L E D struggle on a three point three volt supply, while a red one is fine?

[pause 4]

A white L E D is a blue L E D with a phosphor coating, so its forward voltage is about three point two to three point three volts. On a three point three volt supply, that leaves almost nothing for the resistor, so the current, and the brightness, is tiny and unpredictable. A red L E D needs only about one point eight five volts, leaving one point four five for the resistor to work with.

Question four. A mobile radio draws eight amps through a series silicon diode with a zero point nine volt drop. How much power does the diode waste? What would a Schottky, with a zero point four five volt drop, waste?

[pause 5]

Power is voltage times current: zero point nine times eight is seven point two watts for the silicon diode, which needs a heatsink. The Schottky: zero point four five times eight, three point six watts. Half as much.

Question five. A single diode feeds a resistor from an AC supply. What does the voltage across the resistor look like, and what is it called?

[pause 4]

Only the positive half-cycles pass, with gaps where the negative halves were blocked: half-wave rectified, pulsating DC. It always flows the same way, but it isn't steady until a capacitor smooths it.

Question six. Someone wires four L E Ds in parallel, and feeds them through a single resistor sized for four times one L E D's current. One L E D is much brighter than the rest, and after a while it fails, then another. Why?

[pause 5]

The L E Ds' forward voltages differ slightly, and because the wall is so steep, the one with the lowest forward voltage takes most of the current. It runs over its rating, heats up, which lowers its forward voltage further, and fails. Its share then goes to the others, and the next weakest fails too. Each L E D needs its own resistor, or the L E Ds go in series.

## Quick recap.

A one-way valve. A P N junction: forward biased, it conducts; reverse biased, it blocks until breakdown.

Band equals bar equals cathode. Current flows anode to cathode, the way the triangle points. On an L E D, the long leg is the anode, and the flat edge is the cathode.

Forward voltage: silicon about zero point seven volts, Schottky about zero point three to zero point four five, L E Ds from one point eight for red, to three point three for blue and white.

Colour sets the voltage: bluer light, more energy per photon, higher forward voltage.

The resistor is the supply minus the forward voltage, divided by the current. Round up to a standard value, and check the worst case. One resistor per L E D, or L E Ds in series.

The family: rectifier, small-signal, Schottky, Zener, used in reverse, L E D, photodiode, and varactor.

The jobs: reverse-polarity protection, rectification, voltage reference, flyback protection, and detection.

And testing. In diode-test mode, about zero point six volts one way, O L the other. Low both ways is shorted; O L both ways is open.

[pause 1]

Put two P N junctions back to back, with a very thin layer between them, and something new happens: a small current through one junction controls a large one through both. Next comes Transistors, which builds that idea into the switch and the amplifier.

That's the end of Diodes and L E Ds.
