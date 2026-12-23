---
title: Feedlines
source: src/content/radio/feedlines.md
---

Flux and Filament. Radio, Antennas and Feedlines. Article one: Feedlines, coax, ladder line, and baluns.

[pause 1]

Between every transmitter and its antenna is a cable, and the cable isn't just a wire. Thirty metres of the wrong coax at four hundred megahertz, just below the seventy centimetre band, turns a hundred watts from the radio into about fifteen watts at the antenna. The right coax at ten megahertz loses only about an eighth. A feedline is a component with its own impedance, its own speed, and its own loss, and choosing it is part of designing the station.

Two ideas cover it. First, a transmission line has a characteristic impedance, set by its geometry. The sizes and spacing of its conductors, and the insulation between them, fix a number in ohms that doesn't change with length. Transmitting coax for amateur radio is fifty ohms; seventy-five ohm coax, made for television, also turns up in amateur stations.

Second, every line loses some power, and the loss grows with length and with frequency. It's measured in decibels per unit length, so it adds up exactly like the gains and losses in the Decibels article.

Transmitting needs an Amateur Radio Operator Certificate with the right qualification for the band. Choosing and installing a feedline doesn't.

## Idea one: impedance from geometry.

A transmission line carries radio-frequency energy from the transceiver, the combined transmitter and receiver at the heart of most stations, to the antenna. Amateurs use three main kinds.

Coaxial cable, or coax, is a centre wire inside an insulating layer called the dielectric, covered by a metal shield, usually braid, and an outer jacket. The field is contained between the two conductors.

Window line is two wires side by side, embedded in a ribbon of insulation with windows cut out of it, to reduce weight and loss. Twin-lead is the same idea with a solid ribbon.

And open-wire line, also called ladder line, is two bare wires held a constant distance apart by insulated rods called spreaders.

So: one conductor inside another, or two side by side.

### Characteristic impedance.

A wave travelling down a line sees a fixed ratio of voltage to current, set by the line's construction. That ratio is the line's characteristic impedance. It's determined by the physical dimensions and positions of the conductors, together with the insulation between them. Length plays no part. Cut ten metres off a twenty metre piece of fifty-two ohm coax, and both pieces are still fifty-two ohms.

For coax, what matters is the ratio of the shield's inside diameter to the centre conductor's diameter, and the dielectric. The formula is: the impedance is about one hundred and thirty-eight, divided by the square root of the dielectric's relative permittivity, times the base-ten logarithm of that ratio of diameters.

Here's a real cable. R G fifty-eight has a zero point eight one millimetre centre conductor, inside two point nine five millimetres of polyethylene, which has a relative permittivity of about two and a quarter. That works out to about fifty-one and a half ohms, which matches Belden's datasheet. And because only the ratio counts, a thin cable and a thick one can have the same impedance. R G two thirteen is more than twice as thick as R G fifty-eight, and it's also a fifty ohm cable.

For open-wire line, the impedance depends on the diameter of the wires and the distance between their centres. It's about two hundred and seventy-six, times the base-ten logarithm of twice the spacing divided by the wire diameter. Two wires, two millimetres thick and a hundred and fifty millimetres apart, come to about six hundred ohms. Wider spacing, or thinner wire, raises the impedance.

### What the transmitter sees.

The characteristic impedance matters most at the far end. If a fifty ohm line ends in a purely resistive fifty ohm load, the transmitter sees fifty ohms at its end, whatever the length of the line. If the load is very different from the line's impedance, the impedance at the transmitter's end becomes a value that depends on the line's length, and the energy doesn't all reach the antenna cleanly. That mismatch is measured as standing wave ratio, which is the next article.

### Velocity factor.

Signals travel more slowly in a cable than in free space, by a fraction called the velocity factor. The major influence is the dielectric. The velocity factor is about one divided by the square root of its relative permittivity, so polyethylene, at two and a quarter, gives one divided by one and a half: about zero point six six. Both of the Belden cables in this article list a velocity of sixty-six percent. Foam dielectrics contain air, so they're faster, and they lose less.

The velocity factor matters whenever a length of cable has to be a particular fraction of a wavelength. A wave in R G fifty-eight travels only two-thirds as far in each cycle as it would in free space.

## Idea two: loss grows with length and frequency.

Some power is always lost in a feedline, as heat in the conductors and in the dielectric. Line loss is stated in decibels per unit length, usually per hundred feet or per hundred metres, so it scales directly with length. Double the length, and you double the loss in decibels. And loss increases with frequency.

Here are Belden's figures, for a hundred watts fed into thirty metres, a hundred feet, of each cable.

At ten megahertz, R G fifty-eight loses one point one decibels, leaving about seventy-eight watts. The thicker R G two thirteen loses about half a decibel, leaving eighty-eight watts.

At a hundred megahertz, R G fifty-eight loses three point eight decibels, leaving about forty-two watts. R G two thirteen loses one point nine, leaving about sixty-five.

And at four hundred megahertz, R G fifty-eight loses eight point four decibels, leaving fourteen and a half watts. R G two thirteen loses four point one, leaving about thirty-nine.

So the thinner cable is tolerable on H F, and a poor choice at U H F. Three rules follow.

Use only the length you need. If the antenna is fifteen metres away, a sixty metre coil of R G fifty-eight loses four times the decibels of a fifteen metre run. Cut off the excess.

Go thicker as the frequency rises. R G fifty-eight is acceptable for a short run on H F. At four hundred megahertz, it loses more than eighty-five percent of the power in thirty metres.

And open-wire line has the lowest loss on H F. It also tolerates a high standing wave ratio without excessive loss, which is why it's used with multiband antennas fed through a tuner.

## Coax in practice.

Coax dominates amateur stations because it's usable almost anywhere. Its field is confined inside the shield, so it can run along a metal fence, through walls, or near gutters without being affected, which open-wire and window line can't. Direct-burial cable can go underground for some distance, and coax copes with icing far better than ladder line, whose impedance changes when ice coats it. Of the shield types, a solid shield, as in hardline, shields best.

Four connectors are worth knowing.

The P L two fifty-nine, also called the U H F series, is the common connector on H F transceivers, and on R G two thirteen and similar cables. It mates with the S O two thirty-nine socket on the radio.

The type N connector was designed to resist moisture, with a constant impedance all the way through. It's a common choice outdoors, and at U H F.

The B N C has a quick bayonet lock, and is common on low-power transceivers and test instruments.

And the S M A is small and threaded, and joins most modern handhelds to their antennas.

Clean and tighten connectors regularly, to keep their contact resistance low. Outdoors, water getting into a connector is a common way for a good feedline to go bad.

## Balanced and unbalanced: the balun.

A line is unbalanced when one of its conductors is connected to ground. Coax is unbalanced: its shield is grounded at the radio. A line made of two parallel wires, carrying equal and opposite currents, like window line and open-wire line, is balanced. So is a dipole antenna, with its two equal halves.

Connect coax straight to a dipole, and the two don't agree. Some current flows back down the outside of the shield. That's called a common-mode current, and it makes the feedline itself part of the antenna. It radiates, it distorts the antenna's pattern, and it can bring radio-frequency energy back into the station.

A balun, short for balanced to unbalanced, connects a balanced system to an unbalanced one. To feed a dipole with fifty ohm coax, the balun goes between the coax and the antenna, at the feed point. A balun can also join coax to window line, or join an antenna tuner without a balanced output to a balanced line.

A simple and effective form is the choke balun: coax wound through a ferrite ring, whose high reactance at radio frequencies blocks the common-mode current, exactly as the Reactance and Impedance article describes. Solid-dielectric coax is preferred for winding one. In foam coax, the centre conductor can migrate through the softer insulation at a tight bend, and short to the shield.

## Common misconceptions.

Five beliefs that are wrong.

"Shorter coax has a different impedance." It doesn't. Characteristic impedance doesn't depend on length.

"Thicker coax has a higher impedance." Only the ratio of the diameters matters.

"Coax loss is the same on every band." It rises with frequency. R G fifty-eight that's fine on H F is poor at four hundred and forty megahertz.

"A spare coil of coax does no harm." Every extra metre adds loss.

And "coax can connect straight to a dipole." It works, but without a balun, the shield carries current and radiates.

## Practice.

Six quick questions. Try each one before the answer.

Question one. A twenty metre piece of R G fifty-eight, fifty-one and a half ohms, has ten metres cut off. What's the impedance of what's left?

[pause 4]

Fifty-one and a half ohms. Characteristic impedance doesn't depend on length.

Question two. Why can coax of different diameters have the same characteristic impedance?

[pause 4]

Because its impedance depends on the ratio of the conductor diameters, and on the dielectric, not on the size.

Question three. You lengthen a coax run from twenty metres to forty. How does the loss in decibels change?

[pause 4]

It doubles.

Question four. Your antenna is fifteen metres from the radio, joined by sixty metres of R G fifty-eight. How do you reduce the loss?

[pause 4]

Shorten the excess cable.

Question five. Where does the balun go, when you feed a dipole with fifty ohm coax?

[pause 4]

Between the coax and the antenna, at the feed point.

Question six. A feedline has to run several metres along a metal fence. Which type won't be affected?

[pause 4]

Coax. Its field is contained inside the shield.

## Quick recap.

Amateurs use three kinds of line: coax, window line, and open-wire line.

A line's impedance is set by its geometry, not its length. For coax, it's the ratio of the two diameters and the dielectric between them. For open wire, it's the spacing and the thickness of the wire.

Signals travel more slowly in a cable, mainly because of the dielectric: about two-thirds of free-space speed in solid polyethylene. Foam is faster, and loses less.

Loss is stated in decibels per unit length, so twice the cable loses twice the decibels, and loss rises with frequency. On H F, open-wire line loses least.

And for connectors: the P L two fifty-nine on H F radios, the type N where moisture is a worry, the B N C for low power and test gear, and the S M A on handhelds.

[pause 1]

A feedline delivers its power cleanly only when the antenna matches its impedance. What happens when it doesn't, and how tuners fix it, is the next article: S W R and Matching.

That's the end of Feedlines.
