---
title: VHF and UHF Antennas to Build
source: src/content/radio/vhf_uhf_antennas.md
---

Flux and Filament. Radio, Antennas and Feedlines. Article five: V H F and U H F Antennas to Build.

[pause 1]

An H F dipole is a project for a weekend and two tall supports. An antenna for the two metre band fits on a workbench. A quarter wave there is under half a metre, so a good one can be built in an evening from a coax connector and some brass rod. This article builds two published designs: the A R R L's quarter-wave ground plane, and a three-element Yagi cut from steel tape measure, designed by the radio amateur W B two H O L. Then it tunes them with an S W R meter.

Two ideas sit underneath both builds. First, at V H F and U H F, the antenna is small. V H F runs from thirty to three hundred megahertz, and U H F from three hundred megahertz to three gigahertz. Their wavelengths are a few metres or less, so the length formulas from Dipoles and Verticals give dimensions you can measure with a tape.

Second, polarization has to match. V H F and U H F signals mostly travel by line of sight and keep the polarization they left with, so a vertical antenna hears a vertical one best.

[pause 1]

A safety note first. Cut steel tape measure has edges sharp enough to cut you badly. The tape-measure Yagi's instructions call for safety glasses while cutting, sanding off the burrs, and taping the cut ends. Brass rod soldered with a torch stays hot long after it stops glowing. And wherever either antenna goes up, the power-line rule applies: nothing on a mast should be able to reach a line if it falls.

## Idea one: small enough to build.

A wavelength in metres is three hundred divided by the frequency in megahertz, so the middle of the two metre band, a hundred and forty-six megahertz, has a wavelength of about two point oh five metres. A quarter-wave vertical for it, by the seventy-one point three rule, comes to forty-eight point eight centimetres. The seventy centimetre band, four thirty to four fifty megahertz in Canada, is three times higher, and its antennas are a third the size.

The A R R L's published ground planes land close to that rule. For a hundred and forty-six megahertz, its vertical is forty-nine point one centimetres, and its radials forty-seven point five. For four forty-five megahertz, where the rule gives sixteen centimetres, its vertical is sixteen point two, and its radials fourteen point six.

So the formula is a starting point, not a finished length. The A R R L's own lengths differ from it by a few millimetres, and its radials are shorter than its vertical. Treat any formula length as a first cut. The last step of every build here is to measure and trim.

Small also means quick to change. A two metre beam is light enough to hold in one hand and turn, which is what makes the tape-measure Yagi useful for finding a hidden transmitter.

## Idea two: match the polarization.

An antenna's polarization is the direction of the electric field it radiates, and it's set by the direction of its elements. Elements perpendicular to the ground radiate a vertically polarized wave, and elements parallel to it a horizontally polarized one.

On V H F and U H F, polarization matters much more than on H F. The question bank gives the reason. On H F, refraction in the ionosphere changes a wave's polarization on the way, so the sending and receiving antennas rarely line up anyway. A V H F signal travelling by line of sight or ground wave arrives with the polarization it left with, so a receiving antenna turned the other way hears it weakly.

F M and repeaters are vertical. Handhelds and mobile whips stand upright, so a station that wants to hear them uses a vertical antenna. In the question bank's example, a mobile station's vertical whip is best received with a vertical ground plane.

And turn a beam to match. A Yagi with its elements parallel to the ground is horizontally polarized. Hold the tape-measure Yagi with its elements upright to work vertical F M stations.

## Build one: a quarter-wave ground plane.

A quarter-wave ground plane is a vertical element with its own artificial ground: a few radials spreading out from the base. The A R R L's simplest version needs nothing but an S O two thirty-nine coax connector, four screws, and some rod.

Step one, cut the rod. The A R R L specifies three thirty-seconds or one sixteenth inch brass welding rod, with three thirty-seconds preferred for two metres. Number ten or number twelve copper wire also works on two metres. Cut the vertical to forty-nine point one centimetres, nineteen and five sixteenths inches, and four radials to forty-seven point five centimetres, eighteen and eleven sixteenths inches.

Step two, attach the radials. Form a small loop at the inside end of each one, and bolt it to one of the connector's four mounting holes, with number four forty hardware.

Step three, solder. A large soldering iron or a propane torch solders each radial and its hardware to the connector, and the vertical to the centre pin.

Step four, bend the radials down forty-five degrees.

Step five, mount and seal. The A R R L mounts it by passing the coax up through a plastic or aluminum mast, three quarters of an inch inside, with a hose clamp holding the coax plug in the end of the mast. Outdoors, put a little R T V sealant around the centre pin, to keep water out of the connector and the coax.

The forty-five degree bend is what makes this a fifty ohm antenna. With flat radials, a quarter-wave vertical's feed point is about thirty-six ohms. Sloping the radials down brings it close to fifty ohms, the impedance of ordinary coax.

## Build two: a tape-measure Yagi.

W B two H O L designed this three-element beam for hidden transmitter hunts, where you point a directional antenna to find a transmitter someone has hidden. Its elements are cut from one inch steel tape measure: stiff enough to hold their shape, and springy enough to fold when you put the antenna into a car. The boom and supports are half-inch P V C pipe, crosses and tees.

The reflector is forty-one and three eighths inches, a hundred and five point one centimetres. The driven element is two halves of seventeen and three quarter inches, forty-five point one centimetres each. The director is thirty-five and an eighth inches, eighty-nine point two centimetres. The boom pipe is seven inches from the reflector to the driven element, and eleven and a half inches from the driven element to the director.

The element order is the one from Beam Antennas. The reflector is the longest, the director the shortest, and only the driven element connects to the feedline. But the lengths don't follow that article's hundred and fifty, hundred and forty-three, and hundred and thirty-six rules, and the spacing is closer than the two tenths of a wavelength usually given for a three-element Yagi. The design was built with Yagi modelling software, for this material, and chose the cleanest pattern and the deepest rear null over the most forward gain. Build it to its own numbers, not the formulas.

The hairpin match. Without it, the designer found the antenna showed capacitive reactance at its feed point. A five inch length of wire across the two feed points, bent into a U, adds enough inductance to cancel it, since inductive and capacitive reactance pull in opposite directions. Almost any wire works, from twenty-two gauge hookup wire to fourteen gauge house wire.

The feedline. R G fifty-eight coax connects straight to the driven element halves. Scrape the paint off the tape where the coax attaches: tape measure paint is tough enough to insulate the joint. Soldering to steel tape is possible but slow, and the heat melts the P V C, so tin the elements before mounting them, or clamp the coax under the hose clamps instead.

Tuning. The driven element halves are held to their P V C cross with hose clamps, so they slide. Moving them closer together or further apart tunes the match. The prototype reached one to one S W R at a hundred and forty-six point five six five megahertz, with the halves about an inch apart.

The modelled performance shows what the design trades for: seven point three D B d of forward gain, about nine point four D B i, and a front-to-back ratio of more than fifty decibels. The antenna was built for that deep notch toward the rear. Turn the back of the beam toward the transmitter, and its signal nearly disappears, which marks the bearing.

## Tuning by S W R.

Both builds end the same way: measure where the antenna is resonant, and trim it if it's off. An S W R meter between the radio and the antenna, or an antenna analyzer on its own, shows the match across the band.

The lowest S W R marks the frequency the antenna is resonant at. Length and frequency are inversely proportional. So if the dip is below the band, the antenna is too long; shorten it. If the dip is above the band, it's too short; lengthen it, or rebuild that piece a little longer.

How much? The new length is the old length, times the measured frequency, divided by the wanted frequency. A vertical of fifty centimetres that dips at a hundred and forty-three megahertz needs fifty times a hundred and forty-three, divided by a hundred and forty-six: about forty-nine centimetres.

Trimming only goes one way. A cut rod can't be made longer. So cut the first piece a little long, then remove a few millimetres at a time, and measure again. On the tape-measure Yagi, slide the driven element halves first. And make the final measurement with the antenna mounted where it will be used.

## Common misconceptions.

Five mistakes that are easy to make with a first V H F antenna.

"Polarization doesn't matter." On H F the ionosphere scrambles it. On V H F and U H F, a cross-polarized antenna hears a line-of-sight signal weakly.

"A ground plane needs to be on the ground." Its radials are its ground. The A R R L's version mounts on top of a mast.

"The formula is the finished length." It's a starting point. Measure and trim.

"Any Yagi follows the hundred and fifty, hundred and forty-three, and hundred and thirty-six rules." Those are starting points for rod elements. A modelled design like the tape-measure Yagi uses its own lengths and spacing.

And "a dip below the band means the antenna is too short." It's too long: a longer antenna resonates lower.

## Practice.

Six quick questions. Try each one before the answer.

Question one. About how long is a quarter-wave vertical for a hundred and forty-six megahertz, by the rule of thumb?

[pause 5]

Seventy-one point three divided by a hundred and forty-six: about forty-eight point eight centimetres. The A R R L's design uses forty-nine point one.

Question two. Why are the radials of the A R R L ground plane bent down at forty-five degrees?

[pause 4]

Sloping the radials down brings the feed point impedance closer to fifty ohms, a good match to fifty ohm coax. Flat radials give about thirty-six ohms.

Question three. A mobile station is using a vertical whip on two metres. Which antenna will receive it best: a horizontal dipole, or a vertical ground plane?

[pause 4]

The vertical ground plane. On V H F, the signal keeps its vertical polarization by line of sight, so the receiving antenna should be vertical too.

Question four. Why does polarization matter more on V H F and U H F than on H F?

[pause 4]

On H F, refraction in the ionosphere changes the wave's polarization, so it rarely matches the transmitting antenna anyway. V H F line-of-sight signals keep theirs.

Question five. Your new ground plane's S W R is lowest at a hundred and forty-three megahertz. Is the vertical too long or too short, and about how long should a fifty centimetre vertical be for a hundred and forty-six?

[pause 6]

Too long. A dip below the band means it resonates too low. Fifty times a hundred and forty-three, divided by a hundred and forty-six, is about forty-nine centimetres, so trim about a centimetre, a little at a time.

Question six. What does the five inch hairpin across the tape-measure Yagi's feed points do?

[pause 4]

Its inductance cancels the capacitive reactance at the driven element's feed point, giving a good match to the coax.

## Quick recap.

A two metre wavelength is about two metres, so a quarter-wave vertical is about forty-nine centimetres; on seventy centimetres, about sixteen. The seventy-one point three rule gets you close, and measuring finishes the job.

V H F and U H F signals keep their polarization by line of sight, while the ionosphere scrambles it on H F. F M and repeater stations are vertical, so their antennas should be too.

The A R R L's ground plane is an S O two thirty-nine connector, a vertical of forty-nine point one centimetres, and four radials of forty-seven point five bent down forty-five degrees, which brings the feed point close to fifty ohms. Seal the centre pin outdoors.

The tape-measure Yagi uses steel tape elements on a P V C boom, with a five inch hairpin cancelling the feed point's capacitive reactance. It was modelled for a deep rear null: seven point three D B d forward, and more than fifty decibels front to back.

And when trimming, an S W R dip below the band means too long, and above it too short. Scale the length by the measured frequency over the wanted one, and cut a little at a time.

[pause 1]

That completes Antennas and Feedlines. How a signal travels once it leaves the antenna, by ground wave, line of sight, or off the ionosphere, is the subject of the Propagation topic, starting with Ground Wave and Line of Sight.

That's the end of V H F and U H F Antennas to Build.
