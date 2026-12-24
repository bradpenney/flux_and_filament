---
title: "Using a Multimeter: Dial, Jacks, Fuses, and Safety"
source: src/content/electronics/tools/multimeter.md
---

Flux and Filament. Electronics, Practical Tools. Using a Multimeter: Dial, Jacks, Fuses, and Safety.

[pause 1]

Touch a multimeter's probes across a twelve point six volt car battery, and the display reads twelve point six oh, while the meter draws about a millionth of an amp. Move the red lead one jack over, touch the same two terminals with the dial still on volts, and there's a snap, a spark at the probe tip, and a meter that no longer reads anything. Same meter, same battery, same dial setting.

Two ideas explain it.

First, the jacks decide what the meter is. With the red lead in the voltage jack, the meter is an enormous resistance placed across whatever it touches. In the current jack, it's a resistance of a few hundredths of an ohm, close to a plain wire. The dial selects the measurement and range, switching in the right internal parts as it does, but it can't undo what the jack has made the meter.

Second, the fuse and the measurement category are what make a mistake survivable. Every meter will eventually be connected wrongly. What happens next depends on parts most people never look at when they buy one.

The car battery puzzle is solved in the first half, and the parts that rescue it in the second. Each measurement itself is taught in the article for the quantity it measures; this one covers the meter.

## Anatomy of a multimeter.

Every handheld digital multimeter has the same four parts, whatever its price.

The display shows the reading and its unit, and O L, for overload, when the value is too big for the range.

The dial selects the function. The symbols are standard across brands: V with a straight line for D C volts, V with a wave for A C volts, the omega symbol for resistance, a sound-wave symbol for the continuity beeper, a diode symbol for the diode test, and A, with milliamps or microamps on some meters, for current.

The jacks take the probe leads. COM, for common, is the black lead's home, and it never moves. The red lead goes in the volts-and-ohms jack for nearly everything, and moves to an amps or milliamps jack only to measure current.

And the probe leads connect the meter to the circuit. Their insulation and finger guards carry their own safety rating, which matters as much as the meter's. The dial and the jacks are separate choices, and both have to be right.

Each function is taught where its quantity is. Volts: probes across a part, circuit intact. Amps: circuit broken, meter in the path, red lead moved. Ohms: power off, part isolated. Continuity: a beep for a complete path. The diode test: a forward voltage in one direction, and O L in the other. And on some meters, extras: capacitance, frequency, and temperature.

## Idea one: the jacks decide what the meter is.

A voltmeter must barely disturb the circuit it bridges, and an ammeter must barely disturb the loop it joins, so the two jobs need opposite designs. A real meter's specifications show how far apart those designs are. Fluke's specifications for its one fourteen to one seventeen meters give a D C volts input impedance, the resistance the meter presents to the circuit, of more than ten megohms. And they give a burden voltage, the voltage the meter itself drops while measuring current, on the ten amp input, of thirty-seven millivolts per amp, which works out to about zero point oh three seven ohms. The two roles are some two hundred and seventy million times apart.

Across a twelve point six volt battery, the volts jack's ten megohms allows one point two six microamps, which is harmless. The amps jack's zero point oh three seven ohms would allow about three hundred and forty amps: a short circuit that only the meter's eleven amp fuse stops.

A definition. Burden voltage is the voltage an ammeter itself takes from the circuit when current flows through it, because its internal resistance isn't quite zero. Dividing the burden voltage per amp by one amp gives the meter's resistance on that input. A good ammeter's burden is small enough not to change the current it's measuring.

## The jacks choose the role.

Which of the two the meter becomes is set by where the red lead is plugged in, not by the dial. Fluke's guide to meter safety makes the point directly: with the leads left in the amps terminals, "it doesn't matter if the selector dial is turned to volts; the leads are still physically connected to a low-impedance circuit."

Many meters have four jacks. For volts, ohms, continuity, and diode tests, the black lead goes in COM, and the red in volts-and-ohms. For small currents, the red lead moves to milliamps, which has a small fuse. For currents up to ten amps, it moves to amps, which has a large fuse. The black lead stays in COM every time.

## The car battery, solved.

With the red lead in the amps jack, touching the probes across twelve point six volts puts about zero point oh three seven ohms straight across the battery. The meter alone would allow twelve point six over zero point oh three seven: about three hundred and forty amps.

The battery's own internal resistance and the leads hold the real figure lower, but a car battery is built to deliver hundreds of amps to a starter motor, so it's still far beyond anything the meter is rated for. The spark is that current arriving. What stops it is the fuse behind the amps jack, which is idea two.

## Idea two: fuses and categories make mistakes survivable.

Leaving the red lead in the current jack is the most common way people damage meters, and measuring near mains wiring is the most dangerous. Two features decide how those go: the fuses inside, and the measurement category printed beside the jacks.

## The fuse behind the current jacks.

Each current jack has its own fuse. On the Fluke one fifteen and one seventeen, the amps input's fuse is rated eleven amps, a thousand volts, with an interrupting rating of seventeen thousand amps. The first number is the current that blows it. The last is the part people overlook: the largest fault current the fuse can safely break. An ordinary fuse of the same amp rating may not be able to break a high-energy fault at all. That's why Fluke's guide says to use only the high-energy fuses specified by the manufacturer, "rated at a voltage and with a short circuit interrupting capacity designed for your safety", and never a substitute.

So when a meter that worked yesterday reads zero on its current setting, check the fuse first; the meter's manual describes how. And before relying on a meter, check that its current inputs are fused at all. The jack markings usually say so, for example "ten amps max, fused". A budget meter with an unfused ten amp input has nothing between a mistake and its own circuit board.

Inside a meter, a fuse is doing the same job as anywhere else: protecting the meter, and the person holding it, from the meter's own low resistance.

## Measurement categories.

The second protection is against something a battery never produces: brief voltage spikes on mains wiring. Fluke's guide names motors, capacitors, and power-conversion equipment as common sources, along with lightning on outdoor lines, and says the spikes "can reach peak values in the many thousands of volts." A meter that's connected when one arrives has to survive it without its insides arcing over. The international safety standard for meters, I E C sixty-one oh ten, groups locations into measurement categories by how large those spikes can be. The further a point is from the utility supply, the smaller they are.

Following power from the utility into a building, for a six hundred volt meter:

Category four: the service drop, outdoor lines, and the electricity meter. The meter must survive eight thousand volt test spikes.

Category three: the distribution panel, fixed wiring, and short branch circuits. Six thousand volts.

Category two: outlets, long branch circuits, and plug-in appliances. Four thousand volts.

And category zero: protected electronics and battery-powered circuits. Two thousand five hundred volts.

Category zero covers circuits with no direct connection to the mains at all, which is where everything on a battery-powered breadboard sits. Older guides and meters label the same idea category one.

Two consequences follow.

The category matters more than the voltage. Fluke's guide compares a category three, six hundred volt meter with a category two, thousand volt one. Both are tested with six thousand volt spikes, but the category three test source has a sixth of the resistance, two ohms against twelve, so it delivers six times the current. The category three meter is the better-protected one, despite the lower voltage on its label.

And a rating is only as good as the testing behind it. Manufacturers can self-certify a category. Look for the mark of an independent testing laboratory, such as C S A, U L, or T U V, rather than wording like "designed to meet."

Every project in this section runs at low voltage, from batteries, U S B, or a bench power supply, so it sits in the lowest category. The rating matters the day a meter is used near the house wiring, which is also the day it most needs to be right.

## Ranges, resolution, and accuracy.

A digital meter's display has a fixed number of counts: the largest number it can show, ignoring the decimal point. The Fluke one fourteen to one seventeen are six thousand count meters, so their D C volts ranges are six point oh oh oh volts, sixty point oh oh volts, and six hundred point oh volts. Each range trades size for detail: the bigger the range, the fewer digits after the decimal point.

Reading a nine point two seven volt battery: on the six volt range, the display shows O L, for overload. On the sixty volt range, it shows nine point two seven, the range auto-ranging picks. On the six hundred volt range, it shows nine point three, which fits, but loses a digit. The best range is the smallest one that fits.

An auto-ranging meter picks that range itself, which is why it's the right choice for a first meter. A manual-ranging meter makes you choose with the dial: start on the highest range, and step down until the reading has as many digits as it can show without O L.

Every reading also carries an accuracy, given as a percentage of the reading, plus a number of counts. For D C volts, these Fluke meters specify plus or minus half a percent, plus two counts. On the sixty volt range, reading nine point two seven volts, that's half a percent of nine point two seven, plus two hundredths of a volt: about plus or minus zero point oh seven volts. So the true voltage is somewhere from about nine point two oh to nine point three four volts. The last digit on the display is resolution, not certainty; that's worth remembering when a reading disagrees with a calculation by a hundredth of a volt.

The same specification sheet explains a puzzle new meter owners often meet. On A C volts, a true R M S meter, one that computes the heating-equivalent value of any waveform, not just a clean sine wave, can show a small, wandering, non-zero number with its probes touching nothing. Its A C ranges are only specified from one percent of the range upward, so a few counts of noise on an open input are normal, not a fault.

## Habits that keep readings honest.

Most bad readings and most damaged meters come from a handful of habits.

One: set the jacks first, then the dial, then touch. Before the probes touch anything, look at where the red lead is plugged in. That's the step the car battery puzzle skipped.

Two: return to volts after measuring current. Move the red lead back, and the dial back to volts, as soon as a current measurement is done, so the meter's next use starts safe.

Three: measure resistance with the power off. On the ohms setting, the meter supplies its own small test current, under three hundred and fifty microamps on these Fluke meters, and computes resistance from it. Any other voltage in the circuit corrupts the reading, and can damage the meter.

Four: short the probes before a low resistance reading. Touch the probe tips together on the ohms setting, and note what it shows. That's the leads' own resistance, to subtract from small readings.

Five: test the meter on something known. Before trusting a reading that says "dead", check the meter on a known live source, then the circuit, then the known source again. Fluke's guide calls this the three-point test: it proves the meter worked before and after the measurement that mattered.

And six: change the meter's battery when it says so. A low internal battery can make readings drift before the meter stops working altogether.

## Choosing a meter.

Price is a poor guide to what matters in a multimeter. These features are the ones worth checking, roughly in order.

Fused current inputs: the fuse is all that stands between the most common mistake and a destroyed meter. Look for "fused" by each current jack.

An independently tested category: even if every project is battery-powered, a meter is eventually used near mains. Category three covers everything up to a home's distribution panel.

Auto-ranging: one less setting to get wrong, and the best resolution chosen automatically.

A continuity beeper, for checking wiring without looking at the display. The Fluke one fifteen, for example, beeps for anything under twenty ohms.

True R M S: correct A C readings for waves that aren't pure sines.

And diode test and capacitance: two quick checks that otherwise need a separate tool.

## Safety.

The meter is a safety device as much as a measuring one, and it only protects someone who uses it within its limits.

Mains measurements need a rating, and training. A wall outlet can drive a lethal current through the body, and the mains wiring behind it carries spikes that a cheap meter can't survive. Measuring mains takes a meter and leads rated for the category, category two for an outlet and category three at the panel, from an independent laboratory, and someone trained to do it. Every project in this section runs on batteries or a U S B supply; leave mains measurements to an electrician.

And damaged leads mean a damaged meter. Cracked probe insulation, a missing finger guard, or a meter case that's been dropped and cracked all reduce the protection the ratings promise. Replace damaged leads with leads of the same or higher category, and replace blown fuses only with the exact type the manual specifies.

## Practice.

Six quick questions. Try each one before the answer.

Question one. A meter's dial is on D C volts, but the red lead is still in the amps jack from an earlier current measurement. You touch the probes across a nine volt battery. What happens, and why doesn't the dial setting help?

[pause 5]

The amps jack connects the probes through the meter's current-measuring resistance, a few hundredths of an ohm, whatever the dial says. Across the battery, that's a near-short: a large current flows, limited mostly by the battery's internal resistance, and the meter's fuse should blow. The dial only selects what the display shows; the jacks set the meter's internal wiring.

Question two. A meter with a ten megohm input measures a nine volt battery. How much current does it draw?

[pause 4]

Nine volts over ten million ohms: zero point nine microamps. Under a millionth of an amp; the battery doesn't notice. That's why a voltmeter can be connected across almost anything without changing it.

Question three. A manual-ranging meter has D C ranges of two, twenty, and two hundred volts. You expect about five volts. Which range do you choose, and what would the two volt range show?

[pause 4]

The twenty volt range: the smallest that fits five volts, so it gives the most digits. On the two volt range, the meter would show O L, overload. If you didn't know what to expect, you'd start on two hundred volts, and step down.

Question four. A meter specified at plus or minus half a percent, plus two counts, reads twelve point six oh volts on its sixty volt range. What range of true voltages is consistent with the reading?

[pause 5]

Half a percent of twelve point six, plus two hundredths: about plus or minus zero point oh eight volts. The true voltage is between about twelve point five two and twelve point six eight volts.

Question five. One meter is rated category two, a thousand volts; another, category three, six hundred volts. Which is better protected for checking wiring at the distribution panel, and why?

[pause 5]

The category three, six hundred volt meter. The panel is a category three location, with bigger spikes behind it than a category two outlet. The category, not the voltage, is what says the meter was tested against those spikes, and Fluke's guide notes that the category three meter withstands a far lower-impedance test source than the category two, thousand volt one.

Question six. You've switched off a circuit, and your meter reads zero volts across it. Before touching it, what else should you check?

[pause 4]

That the meter works. Test it on a known live source, then the circuit, then the known source again: the three-point test. A meter with a dead battery, a broken lead, or the dial on the wrong function can read zero volts on a live circuit.

## Quick recap.

Dial and jacks: the dial chooses what's displayed; the jacks choose the meter's internal wiring. Black in COM, always; red moves.

Huge or tiny: on volts, more than ten megohms across; on amps, a few hundredths of an ohm in the path. Hundreds of millions of times apart.

The fuse is a safety part. Current inputs must be fused, with the exact high-energy fuse the manual specifies.

Category over voltage: categories four, three, two, and zero; the closer to the utility supply, the bigger the spikes. Look for an independent lab's mark.

Counts and ranges: the smallest range that fits gives the most digits. O L means the range is too small.

Accuracy has a spec: a percentage of the reading, plus counts. The last digit is resolution, not certainty.

Habits: jacks first; back to volts after current; resistance with the power off; and test the meter on a known source.

And mains needs a rating, and training. Batteries are category zero. Leave mains to someone trained and equipped for it.

[pause 1]

Next on the tools shelf comes Bench Power Supplies: Constant Voltage, Constant Current.

That's the end of Using a Multimeter.
