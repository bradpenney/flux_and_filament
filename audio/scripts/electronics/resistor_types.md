---
title: "Resistor Types: Fixed, Variable, Tapped, and Wire-Wound"
source: src/content/electronics/resistor_types.md
---

Flux and Filament. Electronics, Components. Article two: Resistor Types. Fixed, Variable, Tapped, and Wire-Wound.

[pause 1]

Turn an old stereo's volume knob halfway, and you'd expect the music at about half volume. With the right part inside, that's roughly what you get. With the wrong one, the knob is nearly at full volume by the quarter mark, and the rest of its travel barely changes anything. Both parts can be stamped with the same value, and look identical from the outside.

Two ideas explain why resistors come in so many kinds.

First, what a fixed resistor is made of matters as much as its value. Carbon, metal film, and wire each trade off precision, stability with temperature, power, noise, and behaviour at high frequencies.

Second, a third terminal makes a resistor adjustable. A potentiometer, a rheostat, a trimmer, and a tapped resistor are all the same resistive element with extra connection points, and how the resistance spreads along the element, its taper, decides how the knob feels.

## Idea one: what's inside a fixed resistor.

Every fixed resistor has a resistive element between two leads, and the material of that element sets its character. Here are the common types, opened up.

Carbon composition. Inside is a solid slug of carbon powder in a binder. It shrugs off brief high-energy pulses, but it drifts with age, temperature, and humidity, and it's electrically noisy. It's mostly found in older equipment now.

Carbon film. A thin carbon film on a ceramic rod, cut into a spiral. It's cheap: the everyday through-hole part. Its weakness is a large temperature coefficient.

Metal film. A thin metal film, spiral-cut more finely. It offers tight tolerances, with one percent routine, low noise, and a small temperature coefficient. It's the sensible default for anything that measures.

Wire-wound. Resistance wire wound around a ceramic core. It handles high power, and can be very precise and stable. But the winding is a coil, so it behaves a little like an inductor.

And the surface-mount chip. A thick or thin film printed onto a tiny ceramic chip. Small and cheap, it's what fills nearly every modern circuit board. It's marked with a short number code instead of colour bands.

In film resistors, the spiral cut sets the value: a longer spiral path means more resistance.

## Temperature coefficient.

Heat changes resistance. A resistor's datasheet puts a number on how much, as its temperature coefficient of resistance, usually given in parts per million per degree Celsius: how many millionths of its value it changes for each degree of temperature change.

A positive coefficient means the resistance rises with temperature, as in most pure metals.

A negative coefficient means it falls, as in many carbon resistors, and in semiconductors.

So whether a resistor's value goes up or down as the room warms depends on its temperature coefficient. Real datasheets show how different the types are. Yageo's common quarter watt carbon-film resistor is rated minus five hundred to plus three hundred and fifty parts per million per degree, below a hundred kilohms. Its metal-film series is rated plus or minus fifty, or a hundred.

Warm a ten kilohm carbon-film resistor by thirty degrees, and it can move anywhere from a hundred and fifty ohms down to a hundred and five ohms up: ten thousand ohms, times three hundred and fifty millionths, times thirty, is about a hundred and five. The same warming moves a fifty part per million metal-film part by only fifteen ohms. Up to one and a half percent drift for carbon film; a fifth of that, or less, for metal film. In an L E D circuit, nobody would notice. In a circuit that measures temperature, or divides a voltage precisely, it's the difference between a reading you can trust, and one that wanders with the weather.

## Wire-wound versus composition.

The two oldest constructions sit at opposite ends of most trade-offs.

Power: wire-wound is high, tens of watts or more; composition is modest.

Precision and stability: wire-wound is excellent; composition is poor, drifting with age, heat, and humidity.

Noise: wire-wound is very low; composition is relatively high.

Brief pulses: wire-wound can be damaged by sharp surges; composition handles them well.

And at high frequencies, the wire-wound's winding acts as a coil, with inductance, while composition is essentially non-inductive.

That last one matters for radio. A wire-wound resistor's winding is a coil of wire, and a coil resists rapid changes in current. At radio frequencies, a wire-wound part stops behaving like a plain resistor, which is why radio test loads are built from non-inductive resistors, never wire-wound ones.

## Idea two: resistors you can adjust.

A fixed resistor has two terminals, one at each end of its element. Add a third, on a contact that slides along the element, and the resistor becomes adjustable.

## The potentiometer.

A potentiometer, or pot, has a resistive track between two end terminals, and a wiper, the third terminal, that slides along it as a shaft turns.

The resistance between the two ends never changes. What changes is how it's split. As the wiper moves toward one end, the resistance on that side shrinks, and the other side grows by the same amount. The wiper splits one track into two resistances that always add up to the full value.

Connected across a supply, with the output taken from the wiper, a pot is an adjustable voltage divider: anywhere from zero volts to the full supply, set by the shaft. That's how a volume control or a brightness knob works, and wired to an Arduino's analog pin, it becomes the simplest analog input there is.

## Rheostats and trimmers.

Use only two of the three terminals, one end and the wiper, and the same part becomes a simple variable resistor, called a rheostat when it's controlling current. In a schematic, an arrow pointing into the resistor is a wiper; an arrow drawn through it means "variable".

A typical rheostat circuit puts a nine volt battery, the rheostat, a fixed three hundred and thirty ohm resistor, and an L E D in series. The fixed resistor is there for a reason. Turned all the way down, a rheostat is close to zero ohms, and without a fixed resistor, the L E D would be left with nothing limiting its current.

Variable resistors come in several physical forms.

Rotary and slide pots are panel controls, meant to be adjusted often.

Trimmers are small pots, set once during calibration, usually with a screwdriver, and then left alone.

Composition, or carbon-track, pots are cheap and smooth, with a fine, continuous adjustment.

And wire-wound pots use a track of wound resistance wire. They handle much more power, but the wiper steps from one turn of wire to the next.

## Trimmers: set once, then left alone.

A trimmer, or trimpot, is a potentiometer built to be adjusted a handful of times, and then forgotten. It has no knob or shaft, just a slot for a small screwdriver, and it solders straight onto the circuit board. Its job is calibration. Every part in a circuit has a tolerance, and a trimmer absorbs the combined error, so a reference voltage can be set to exactly two point five oh oh volts, or a sensor's threshold placed precisely where it's wanted. It also suits settings the owner shouldn't be fiddling with, which is why it hides inside the case.

Two kinds are common.

Single-turn trimmers cover their whole range in about three-quarters of a turn. They're quick to set, but coarse: on a ten kilohm part, a few degrees of screwdriver is a change of a couple of hundred ohms.

Multi-turn trimmers drive the wiper with a small lead screw, typically over twenty-five full turns, so each turn moves only a twenty-fifth of the range. They're the rectangular blue blocks with a brass screw on top, chosen when the setting has to be fine.

Trimmers often carry the same three-digit value code as surface-mount resistors: one oh three is ten followed by three zeros, ten kilohms; and five oh two is five kilohms. On hobby modules, they're everywhere. The contrast control on a sixteen by two character L C D module is a ten kilohm trimmer, and the sensitivity adjustment on cheap infrared, sound, and soil-moisture sensor boards is usually a blue multi-turn trimmer, setting a comparator's threshold.

The one thing a trimmer isn't built for is regular use. Manufacturers rate them for a limited number of adjustments, a few hundred full cycles for common parts, against tens of thousands for a panel pot. A setting that's changed every day belongs on a panel pot, with a knob.

## Tapers: the volume-knob puzzle.

A pot's taper describes how its resistance is spread along the track. In a linear pot, it's spread evenly: turn the shaft halfway, and the wiper is at half the resistance. In a logarithmic, or audio, pot, the resistance changes slowly at first and quickly at the end, so halfway might be only a tenth of the total.

That's the opening puzzle solved. Our ears judge loudness on a roughly logarithmic scale: each step that sounds equally louder is a multiplication of the power, not an addition. A linear pot as a volume control puts most of the audible change in the first part of its travel. An audio-taper pot spreads the change out, so each part of the knob's turn sounds like an even step. From the outside, they're identical; only the taper differs.

## Tapped resistors.

A tapped resistor is a fixed resistor with extra terminals partway along its element: a potentiometer whose wiper has been fixed in place, often several times over. Large wire-wound power resistors are commonly made this way, giving a few set fractions of a voltage, or a few set resistances, from one part. Fixed taps: a voltage divider with the choices built in.

## Safety: adjustable parts can be turned too far.

An adjustable resistor can always be turned to an extreme, and a circuit has to be safe at both ends of its range.

Protect the low end, and respect the wiper. A rheostat at zero is a short across whatever it was limiting, so always pair it with a fixed resistor that keeps the current safe at the minimum setting. And when a pot is used as a rheostat, all the current flows through a short section of its track, and the wiper contact. A small panel pot is often rated for only a fraction of a watt, so check its power rating before using one to control any real current.

## Practice.

Seven quick questions. Try each one before the answer.

Question one. A ten kilohm linear pot is connected across a five volt supply, with the output taken from the wiper. What's the output with the shaft turned exactly halfway?

[pause 4]

The wiper splits the track into two five kilohm halves, so the output is half the supply: two and a half volts.

Question two. A one kilohm metal-film resistor is rated plus or minus a hundred parts per million per degree. How far can its value move if it warms by fifty degrees?

[pause 5]

A thousand, times a hundred millionths, times fifty: five ohms. It stays within nine hundred and ninety-five to one thousand and five ohms.

Question three. A resistor's resistance falls as it warms. Does it have a positive or negative temperature coefficient?

[pause 3]

Negative. The resistance moves opposite to the temperature, as in many carbon resistors, and in semiconductors.

Question four. The rheostat circuit uses a nine volt battery, a red L E D at about two volts, a fixed three hundred and thirty ohm resistor, and a one kilohm rheostat. What's the L E D current at each end of the rheostat's range?

[pause 7]

The resistors share nine minus two, seven volts. With the rheostat at zero: seven over three thirty, about twenty-one milliamps, the safe maximum. With the rheostat at one kilohm: seven over one thousand three hundred and thirty, about five point three milliamps. Dim, but lit.

Question five. A radio test load must look like a pure resistance at radio frequencies. Why would a wire-wound resistor be a poor choice?

[pause 4]

Its winding is a coil of wire, which adds inductance. At radio frequencies, that inductance makes the part behave unlike a plain resistor. A non-inductive film or composition resistor is used instead.

Question six. A pot has its wiper and one end connected, and the other end left unconnected. What is it being used as?

[pause 3]

A variable resistor, a rheostat. Its resistance between the two connected terminals changes as the shaft turns. Using all three terminals would make it a voltage divider.

Question seven. A circuit's output has to be set to within ten millivolts of five volts, using a one kilohm trimmer in a divider that spans about two volts of adjustment. Would you choose a single-turn or a twenty-five turn trimmer, and why?

[pause 7]

A twenty-five turn trimmer. A single-turn part spreads two volts across about two hundred and seventy degrees of rotation, roughly seven millivolts per degree, so hitting a ten millivolt window means turning the screwdriver by about one degree. Spread over twenty-five turns, nine thousand degrees, the same two volts works out to about zero point two millivolts per degree, and the setting becomes easy to make, and stays put.

## Quick recap.

Fixed resistor types: carbon composition, carbon film, metal film, wire-wound, and surface-mount chips.

Temperature coefficient, in parts per million per degree: carbon film in the hundreds, metal film in the tens. Positive rises with heat; negative falls.

Wire-wound versus composition. Wire-wound gives power and precision, but it's inductive. Composition handles pulses, but drifts, and is noisy.

A potentiometer has three terminals: an adjustable voltage divider.

Rheostats and trimmers. Two terminals give a variable resistance. A trimmer is a board-mounted pot for calibration: set once, and rated for only a few hundred adjustments.

And taper: linear, or logarithmic, the audio taper, which makes a volume knob feel even.

[pause 1]

With the resistor family complete, the next component conducts in one direction only. Next comes Diodes and L E Ds: the one-way valve, why every L E D colour needs its own voltage, and how to size an L E D's resistor properly.

That's the end of Resistor Types.
