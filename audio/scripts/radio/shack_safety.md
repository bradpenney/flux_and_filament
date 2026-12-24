---
title: Shack Safety
source: src/content/radio/shack_safety.md
---

Flux and Filament. Radio, Station and Safety. Article two: Shack Safety.

[pause 1]

A station is a room full of power supplies, batteries and transmitters, and anyone who can reach the switch can use it. Shack safety comes down to two kinds of control, and this article is built on them.

First, control of the station: nobody transmits on it unless you're there, and they're allowed to.

Second, control of the energy: nobody touches a circuit until it's dead, and nobody touches a person caught in one until the circuit is dead.

Two terms come up throughout. Mains is the household alternating current supply at the wall outlet: a hundred and twenty volts in Canada, with two hundred and forty volts for some appliances. A power supply converts it to the low direct current a transceiver runs on, usually thirteen point eight volts. The physics of shock, and why current rather than voltage does the damage, is in the Electronics section. This article applies it to a radio station.

## Idea one: keep the station yours.

Transmitting on the amateur bands takes an Amateur Radio Operator Certificate, issued by I S E D. Under section forty-six of the Radiocommunication Regulations, someone without one may take part in operating an amateur station only "under the supervision and in the presence of" a certificate holder. A transmitter that anyone in the house can switch on is a violation waiting for a curious visitor, and the holder shares responsibility for what it sends.

The reliable cure is to take away the one thing the station can't work without.

At home, put a key-operated switch in the main power line feeding the station. With the key in your pocket, the power supply, transceiver and any amplifier are all dead, and children can't reach a live supply either.

In the car, take the microphone with you when you leave. A mobile transceiver without its microphone can't transmit voice, and the radio itself can stay installed.

A locked door to the shack does the same job. Neither one makes the equipment safe to open, though. A key switch keeps the station off, but working inside a unit takes a pulled plug, which is where the second idea starts.

## Idea two: respect the energy.

A station holds three kinds of dangerous energy: the mains wiring, the high voltage stored inside some power supplies and amplifiers, and the enormous current a battery can deliver. Each one hurts people in a different way.

## Why thirty volts.

The question bank gives thirty volts as the lowest voltage usually considered hazardous. The number makes sense once it's run through Ohm's law, with the body figures from the United States National Institute for Occupational Safety and Health, N I O S H: skin resistance of about a hundred thousand ohms when dry, and as low as a thousand ohms when wet, and current thresholds measured for sixty hertz AC.

Through wet skin, thirty volts drives thirty volts divided by a thousand ohms: thirty milliamps. That's past the twenty milliamps at which N I O S H puts paralysis of the breathing muscles, which is fatal if the current isn't stopped. The same sum at twelve volts gives twelve milliamps, under the sixteen milliamps at which an average man can still let go of what he's gripping. Dry skin holds thirty volts to a third of a milliamp, below the one milliamp that can barely be felt. Sweat, a wet hand, or broken skin takes that protection away, so the hazard threshold is set by the wet case.

N I O S H's table describes two ways a small current kills. At about twenty milliamps, the muscles that work the lungs lock up, for as long as the current flows. At about a hundred milliamps, the heart's rhythm breaks down into ventricular fibrillation, a quivering that pumps no blood. The heart is especially exposed, because its rhythm is itself run by small electrical signals, and how much current reaches it depends on the path. A current from one hand to the other runs straight across the chest, which is why people who work near live equipment keep one hand away from it.

A note for the exam. The question bank asks two separate questions: the smallest current that can be fatal, twenty milliamps, and the organ a very small current can fatally affect, the heart. In N I O S H's table, twenty milliamps is the breathing-paralysis figure, and the heart's fibrillation threshold is about a hundred milliamps. So the two answers describe two different ways the same small current kills.

## Batteries: low voltage, huge current.

A twelve volt car starter battery, six lead-acid cells, can't push a dangerous current through your skin. But it can deliver hundreds of amps into a short circuit. A wrench that bridges its terminals gets red-hot in seconds, and can make the battery explode. The hazard is burns, fire and flying acid, not shock. Keep metal tools and jewellery away from the terminals. A mobile radio's positive lead gets a fuse close to the battery, so that a cable chafed through to the car's metal body blows the fuse, instead of turning the whole cable into a heating element.

## Interlocks and stored charge.

A linear amplifier is a separate box that raises a transceiver's output power, and one built around vacuum tubes runs them at hundreds or thousands of volts. Its power supply converts mains to that high D C with a transformer and a rectifier, then smooths the result with large filter capacitors. Many such units have an interlock: a switch on the cover that cuts the power when the cabinet is opened, so that whoever opens it isn't shocked.

An interlock disconnects the supply, but the filter capacitors keep their charge after the power is gone, for minutes, or for days. A bleeder resistor wired across them is meant to drain that charge, slowly, and it can fail open without any sign. The interlock removes the supply, not the stored charge. The safe way to discharge a high-voltage capacitor is through a resistor, on an insulated shorting stick: never with a screwdriver, where the sudden current welds and spatters metal.

Low-voltage equipment isn't free of this. A switching power supply, the light kind most thirteen point eight volt supplies now are, rectifies mains directly into its input capacitors, so they charge to at least the peak of the hundred and twenty volt AC waveform: a hundred and twenty times the square root of two, about a hundred and seventy volts. The output may be thirteen point eight volts, but the inside of the case is not.

## Troubleshooting: dead first.

The risk of troubleshooting a live power supply is electric shock. So before checking a fault in a mains-operated supply, turn it off, and unplug the power cord. The front-panel switch isn't enough. It may break only one side of the line, and it does nothing about stored charge. The order is: unplug, open, discharge the filter capacitors, and confirm zero volts with a meter before touching anything.

The Canadian Centre for Occupational Health and Safety describes the workplace version of this as lockout: isolate every energy source, lock it off, relieve any stored energy, and verify before work starts. The Centre is explicit that push buttons and control switches don't count as isolation, which is the same reason a front-panel switch doesn't. At home, a pulled plug, in sight of the bench, is the equivalent.

And never open mains or high-voltage equipment you aren't trained to service. Mains wiring at a hundred and twenty and two hundred and forty volts, and the stored high voltage in amplifiers and switching supplies, can kill. If a repair needs the cover off a mains-powered unit, it needs someone trained for it.

## When someone is caught.

When a person is in contact with a live circuit, the instinct to grab them is the one that makes two victims. Touch them while the current is flowing, and it flows through you too. The Canadian Centre for Occupational Health and Safety's guidance sets the order. Make the circuit dead before you make contact.

One: call nine one one for medical help, immediately. Two: don't touch them with bare hands while they're still in contact. Three: turn off the power at the breaker panel or fuse box, or unplug the equipment. The guidance warns that just switching the equipment off isn't enough. And four: give first aid, and C P R only if you're trained. If someone else is there, steps one and three can happen together.

If the power truly can't be cut, cover your hands, stand on something dry and insulating, such as dry wood or cardboard, and push them clear with a dry wooden broom handle. A downed power line is different: stay well back, call nine one one, and let the utility make it safe.

Two details from the same guidance matter after the person is free. Don't move them if a fall may have injured their neck or spine, unless you must. And treat any electrical burn as serious. There may be one where the current entered, and another where it left, and the damage underneath is often far worse than the skin shows. Anyone who has taken a real shock needs medical attention, even if they seem fine.

## Common misconceptions.

"Twelve volts can't hurt me, so the car battery is safe." It can't shock you through dry skin, but its short-circuit current starts fires and melts tools.

"The interlock made it safe to touch." It removed the supply. The filter capacitors stay charged until you've discharged them, and measured zero volts.

And "it's a thirteen point eight volt supply, so there's nothing dangerous inside." The output is thirteen point eight volts. A switching supply's input capacitors charge to about a hundred and seventy volts from the mains.

## Practice.

Five quick questions. Try each one before the answer.

Question one. A friend without a certificate is staying at your house while you're at work. What's the simplest way to make sure your station can't be used, and why is it necessary?

[pause 5]

A key-operated switch in the station's main power line, with the key in your pocket. Section forty-six allows someone without a certificate to operate only under the supervision and in the presence of a certificate holder. So with you at work, any transmission they made would be unlawful.

Question two. Your car, with a mobile transceiver installed, is parked on the street. Turning the radio off doesn't stop someone using it. What does, and why?

[pause 4]

Take the microphone with you. Anyone can turn a radio back on, but a mobile transceiver without its microphone can't transmit voice.

Question three. Using N I O S H's figure of a thousand ohms for wet skin, how much current would forty-eight volts push through a person? And how does that compare with the twenty milliamps that can paralyze breathing?

[pause 6]

Forty-eight volts divided by a thousand ohms is forty-eight milliamps: more than twice twenty milliamps.

Question four. You've opened the cover of an amplifier's high-voltage supply, and the interlock has cut the mains. Is it safe to touch?

[pause 4]

No. The filter capacitors can still hold a lethal charge, and the bleeder resistor that should drain them may have failed. Unplug it, discharge the capacitors through a resistor on an insulated shorting stick, and confirm zero volts with a meter first.

Question five. You find someone slumped against a power supply, still holding a live lead. What do you do, in order?

[pause 5]

Call for help, don't touch them, turn off the power at the panel or unplug the supply, then give first aid. If the power can't be cut, insulate yourself, and push them clear with something dry and non-conducting.

## Quick recap.

A station that anyone can switch on can be used by someone who isn't allowed to transmit, so take away what it needs to work: the power key at home, and the microphone in the car.

Wet skin lowers the body's resistance enough for thirty volts to drive about thirty milliamps, more than the twenty milliamps that can stop breathing.

A small current can paralyze the breathing muscles, or throw the heart into fibrillation, and current across the chest is the most dangerous path.

A car battery is a fire and burn hazard rather than a shock hazard, because of the hundreds of amps it can push into a short circuit.

An interlock or a pulled plug removes the supply, but not the charge in the filter capacitors, which has to be discharged and measured before anyone touches the circuit.

And contact with a live person puts you in the circuit too, so the power comes off before anyone touches them.

[pause 1]

The hazards so far come from inside the shack. Next comes Why Interference Happens, which turns outward, to what a station's signal does to the televisions, stereos and telephones around it.

That's the end of Shack Safety.
