---
title: Dipoles and Verticals
source: src/content/radio/dipoles_and_verticals.md
---

Flux and Filament. Radio, Antennas and Feedlines. Article three: Dipoles and Verticals.

[pause 1]

A length of wire cut to the right size, hung between two trees and fed in the middle, is one of the best antennas an amateur can own. Stand a rod upright over a few more wires, and you have the other. A great many antennas on the air are one of these two, or a refinement of them, and both start from one number: the wavelength.

Two ideas cover them. First, an antenna is a resonant circuit you can see. Its length sets its resonant frequency. A half-wave dipole is about one hundred and forty-three divided by the frequency in megahertz, in metres. A quarter-wave vertical is about seventy-one point three divided by the frequency. Longer means lower, and a coil adds electrical length.

Second, shape sets the pattern and the polarization. A dipole radiates a donut around the wire, strongest broadside. A vertical radiates equally all the way around. And the direction of the wire is the direction of the wave's electric field.

Putting up an antenna and transmitting through it needs an Amateur Radio Operator Certificate for the band you transmit on. Building one and listening with it doesn't.

[pause 1]

First, the one rule that matters more than any other here. Keep every antenna clear of power lines. Contact with an overhead power line is the most dangerous mistake you can make putting up an antenna, and it kills. Site every antenna, mast and support so that if it falls, in any direction, it cannot reach a power line. The distance to the nearest line must be greater than the antenna's full height, plus a margin. Never throw a support line, raise a mast, or string a wire anywhere a line could be touched, and treat every overhead line as live.

## Idea one: length sets the frequency.

A wire antenna has inductance and capacitance spread along its length, so like any tuned circuit, it resonates at one frequency. The simplest resonant antenna is the half-wave dipole: a wire half a wavelength long, cut in the middle, and fed there.

In free space, half a wavelength is a hundred and fifty divided by the frequency in megahertz, in metres. A real wire resonates a little shorter, because of its thickness and the insulators at its ends, so the working formula shortens it by about five percent: a hundred and forty-three divided by the frequency for a half-wave dipole, and seventy-one point three divided by the frequency for a quarter wave.

That covers a huge range. At three point seven five megahertz, in the eighty metre band, a dipole is thirty-eight metres long, a wire to span a backyard. At seven point one five megahertz, on forty metres, it's twenty metres. On twenty metres, about ten. On ten metres, at twenty-eight point one five megahertz, it's five point zero eight metres. And on two metres, at a hundred and forty-six megahertz, the whole dipole is just under a metre.

A quarter-wave vertical for twenty-one point one two five megahertz, on fifteen metres, is seventy-one point three divided by twenty-one point one two five: about three point three eight metres.

These lengths are starting points. Cut a little long, measure with an antenna analyzer, and trim. The rules for trimming are the rules of any resonant circuit.

Longer resonates lower. A dipole resonant on three thousand nine hundred kilohertz must be made longer to move it down to three thousand six hundred.

Shorter resonates higher. Shortening the radiating element raises the resonant frequency.

A coil in series lowers it too. Adding inductance in series makes the antenna behave as if it were longer.

And the insulators set where it ends. The insulators at the ends of a suspended wire limit its electrical length to the wire you measured, instead of letting it continue into the supports.

## Idea two: shape sets the pattern and the polarization.

No real antenna radiates equally in every direction. The reference for comparing them is the isotropic radiator: an imaginary point source that does, with a radiation pattern that's a perfect sphere. It's the "i" in the d B i gain figures on antenna specifications.

### The half-wave dipole.

In free space, a dipole's pattern is a torus, a donut shape around the wire. It radiates most broadside to the wire, and almost nothing off its ends. So a horizontal dipole with its ends pointing north and south radiates mostly east and west, ignoring the effect of the ground.

Its feed impedance, the impedance the feedline sees where it connects, is about seventy-three ohms in free space: close enough to fifty ohm coax for a usable match, and closer still once the ground and the height of the wire come into play.

And its gain is about two point one five decibels over isotropic, written two point one five d B i. That's why the dipole is the reference for gain in d B d.

### Height above ground: the takeoff angle.

The donut is the free-space picture. A real horizontal dipole hangs over the Earth, and the ground reflects the half of its radiation that heads downward. At each upward angle, the direct wave and the reflected wave add or cancel, depending on how much farther the reflected one has travelled. That reshapes the donut into lobes at particular elevation angles, and the angle of the lowest lobe is the antenna's takeoff angle.

For a horizontal wire, the result depends only on its height measured in wavelengths. Over perfectly conducting ground, the lowest lobe peaks where the sine of the angle equals the wavelength divided by four times the height. So the same wire is a different antenna on every band.

Hang a dipole ten point six metres up, a common backyard height.

On forty metres, where a wavelength is about forty-two metres, ten point six metres is a quarter wavelength. The energy goes mostly straight up. That's near vertical incidence sky wave, or N V I S: excellent for regional contacts out to a few hundred kilometres, and poor for long distance.

On twenty metres, it's half a wavelength up, and the pattern peaks at thirty degrees.

On ten metres, it's a full wavelength up. The main lobe drops to fourteen and a half degrees, with a second lobe at about forty-nine.

Lower angles matter because of hop geometry. The lower the angle a wave leaves at, the farther it lands, so a low takeoff angle means fewer hops, and less loss, to reach another continent. That's why long-distance operators raise their H F antennas as high as they can. On the low bands, a wavelength is eighty to a hundred and sixty metres, and few hams can get a horizontal wire even half a wavelength up. That's one reason verticals, with their low-angle radiation and nothing straight up, are popular for distance work on eighty and a hundred and sixty metres.

Height also moves the feed impedance. The seventy-three ohm figure is for free space. The ground reflection swings it above and below seventy-three ohms as the height changes, and very close to the ground, it falls well below.

### Polarization.

An antenna's polarization is the orientation of its electric field relative to the Earth's surface, and the electric field lies along the radiating element.

With horizontal polarization, the electric lines of force are parallel to the Earth's surface. A dipole parallel to the ground, or a Yagi with its elements parallel to the ground, is horizontally polarized.

With vertical polarization, the electric lines of force are perpendicular to the Earth's surface. A half-wave antenna mounted vertically, a dipole stood on end, and a whip are all vertically polarized.

On V H F and U H F, where signals travel in straight lines or along the ground, the polarization arrives the way it left. A vertically polarized wave arriving by ground wave usually arrives still vertical, though reflections off hills and buildings can twist it. So the receiving antenna should match. A vertical antenna receives a vertically polarized wave more strongly than a horizontal one does, and a mobile station's vertical whip is best received on a vertical antenna, such as a ground plane.

## The vertical.

Half a dipole, stood on end over a reflecting surface, makes a quarter-wave vertical. The other half is supplied by the surface beneath it: a car roof, the earth, or a set of wires called radials.

A vertical radiates equally well in all horizontal directions. A quarter-wave whip on a car roof sends its energy out all the way around.

Radials set its impedance. A quarter-wave vertical with horizontal radials has a feed impedance of about thirty-six ohms, half a dipole's. Bending the radials downward brings the feed point impedance closer to fifty ohms, so downward-sloping quarter-wave radials match an elevated ground plane to fifty ohm coax.

A vertical mounted at ground level returns its current through the soil, which wastes power. A wire ground system, radials laid on or just under the ground at the base, reduces those losses.

And a five-eighths wavelength vertical has more gain than a quarter wave, concentrating its energy toward the horizon, which is why it's popular for V H F and U H F mobile antennas.

### Loading coils.

An H F mobile antenna can't be a quarter wave long on eighty metres; that would be nearly twenty metres. A whip much shorter than a quarter wave behaves like a capacitor at its operating frequency: it has capacitive reactance. A loading coil in series adds inductive reactance to tune it out, so a two metre whip can resonate on the eighty metre band. The price is a narrow bandwidth, and some loss in the coil.

## More than one band.

Three common designs get several bands from one antenna.

Trap dipoles. A trap is a coil and a capacitor in parallel, placed partway along each side. At its resonant frequency, it cuts off the wire beyond it. The advantage is operation on several bands. The disadvantage, as the question bank puts it, is that a trap antenna may radiate harmonics more readily, since it's resonant on more than one frequency.

The end-fed half-wave. A half-wave wire, fed at one end through a transformer, works on the bands where it's a whole number of half waves long. It's capable of multi-band operation from a single feed point.

And the random wire: a wire of no particular length, fed through a tuner. It's easy to put up, but much of the station's wiring becomes part of the antenna, and you may get radio-frequency feedback in the station: hot equipment cases, distorted audio, or a tingle from the microphone.

## Common misconceptions.

Six beliefs that are wrong.

"A dipole radiates equally all round." It's strongest broadside, and nearly silent off its ends.

"To lower the frequency, shorten it." Lengthen it, or add a series coil.

"A hundred and forty-three divided by the frequency gives the exact length." It's a starting point. Trim with an analyzer.

"Higher is always better." For long distance, mostly yes. For regional H F contacts, a low horizontal wire that sends its energy straight up is the better antenna.

"Polarization doesn't matter." On V H F and U H F, a mismatch costs a lot of signal.

And "a loading coil makes a short whip as good as a full-size one." It makes it resonant, not efficient.

## Practice.

Seven questions. Try each one before the answer.

Question one. About how long is a half-wave dipole for twenty-eight point one five megahertz?

[pause 5]

A hundred and forty-three, divided by twenty-eight point one five: about five point zero eight metres.

Question two. About how long is a quarter-wave vertical for twenty-one point one two five megahertz?

[pause 5]

Seventy-one point three divided by twenty-one point one two five: about three point three eight metres.

Question three. Your dipole resonates at three thousand nine hundred kilohertz. How do you move it to three thousand six hundred?

[pause 4]

Make it longer.

Question four. A horizontal dipole runs north to south. Ignoring ground effects, where does it radiate most?

[pause 4]

East and west, broadside to the wire.

Question five. Why slope a ground plane's radials downward?

[pause 4]

It brings the feed point impedance closer to fifty ohms.

Question six. Why does an H F mobile whip need a loading coil?

[pause 4]

To tune out its capacitive reactance, since it's much shorter than a quarter wave.

Question seven. A dipole is ten point six metres above the ground. On twenty metres, where a wavelength is twenty-one point one three metres, at what angle does its lowest lobe peak? And which band, forty metres or twenty, suits a contact three thousand kilometres away better?

[pause 6]

The sine of the angle is twenty-one point one three, divided by four times ten point six: about one half. So the angle is about thirty degrees. And twenty metres is the better band. On forty metres, the same wire is only a quarter wavelength up, and sends its energy nearly straight up, which suits contacts within a few hundred kilometres.

## Quick recap.

A half-wave dipole is about a hundred and forty-three divided by the frequency, in metres, and a quarter-wave vertical about seventy-one point three divided by it. Making either longer, or adding a coil in series, lowers its resonant frequency.

A dipole radiates in a donut-shaped pattern, strongest broadside to the wire, with about seventy-three ohms of feed impedance in free space and two point one five d B i of gain. Over the ground, its height in wavelengths sets the takeoff angle. A quarter wave up sends the energy straight up, and higher means lower angles and longer hops.

Polarization is the orientation of the electric field to the ground, and it lies along the antenna's element. On V H F and U H F, transmitting and receiving antennas should match.

A vertical radiates equally in all horizontal directions, and its radials complete it. Horizontal radials give about thirty-six ohms, drooping ones about fifty. Ground radials cut losses, and a five-eighths wave vertical has more gain than a quarter wave.

And traps, end-fed half-wave antennas and random wires all let one antenna cover several bands. Each has a cost. Traps may radiate harmonics more readily, and a random wire can bring radio-frequency energy into the shack.

[pause 1]

A dipole radiates equally to both sides. Add a few more rods beside it, and it can be made to favour one direction. The next article, Beam Antennas, covers Yagis, quads, and what antenna gain really means.

That's the end of Dipoles and Verticals.
