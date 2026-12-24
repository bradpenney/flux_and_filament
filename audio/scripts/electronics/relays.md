---
title: "Relays: A Small Current Moving a Separate Switch"
source: src/content/electronics/relays.md
---

Flux and Filament. Electronics, Components. Article five: Relays. A Small Current Moving a Separate Switch.

[pause 1]

A transistor switches a load electrically: a small voltage on its gate or base lets current through. A relay does the same job mechanically. A small current through a coil makes a magnet, the magnet pulls a strip of iron, and the iron moves a real switch with metal contacts. It's an older and slower way to switch, and it has one property a transistor doesn't: the circuit doing the switching and the circuit being switched share no wire at all.

The numbers in this article come from the datasheets for two common relays: the blue Songle relay found on most hobby relay modules, and Omron's G five L E.

Three ideas cover it.

First, a coil moves a switch. Current in the coil pulls the contacts over; a spring pushes them back when it stops.

Second, two circuits, two sets of ratings. The coil has a voltage and current to be driven at; the contacts have a voltage and current they can switch. The datasheet lists them separately, because they're separate circuits.

And third, a relay or a transistor? The relay switches AC or DC, with near-zero resistance and full isolation. The transistor switches faster, silently, and without wearing out.

## Idea one: a coil moves a switch.

A relay is a coil around an iron core, a hinged iron armature, a spring, and a set of contacts. With no current in the coil, the spring holds the armature away from the core. Current turns the coil into an electromagnet, and the field pulls the armature in against the spring. The armature carries a contact with it, and the click you hear is that contact moving.

The contacts are named for where they sit with the coil off. The moving one is the common contact. The normally closed contact touches common until the coil is powered. The normally open contact touches it only while the coil is powered. A relay with all three, like the Songle, is called form C: a changeover, which can connect a load in either state. Wire the load between common and normally open, and it runs only while the coil is on. Wire it between common and normally closed, and it runs except when the coil is on.

Moving metal takes time. Omron's datasheet gives the G five L E's operate time as ten milliseconds at most, and its release time as five milliseconds at most. That's fine for switching a lamp or a pump on and off, and far too slow for P W M, where an Uno's pin switches four hundred and ninety times a second.

## Idea two: two circuits, two sets of ratings.

A relay's coil and contacts are two separate circuits, and its datasheet rates them separately. Picture an Arduino pin driving a transistor, which switches the relay's five volt coil, with a flyback diode across it. On the other side, a twelve volt supply feeds a lamp through the relay's contacts. No wire crosses between the two sides; only the coil's magnetic field reaches the contacts.

## The coil side.

The coil is what the Arduino has to drive. Songle's coil table for the five volt relay gives a nominal current of seventy-one point four milliamps, through a coil resistance of seventy ohms: about a third of a watt. That's Ohm's law: five volts over seventy ohms is seventy-one point four milliamps. The table also gives the coil's tolerances. It pulls in by seventy-five percent of its rated voltage, three point seven five volts; drops out only below ten percent, half a volt; and can take up to a hundred and twenty percent, six volts.

Seventy-one point four milliamps is three and a half times the twenty milliamps an Uno pin is rated for, so a pin can't drive the coil directly. It needs a transistor between them, switched by the pin, exactly like the fan in Transistors. And the coil is an inductor. When the transistor turns it off, the collapsing field produces a voltage spike that can destroy the transistor, so a flyback diode goes across the coil.

A relay module packages all of that. A typical five volt single-channel module has the relay, a switching transistor, the flyback diode, an L E D that lights when the coil is powered, and screw terminals for the three contacts. The module's input then draws only what the transistor needs, and the module takes about seventy milliamps from its five volt supply while the relay is on.

## The contact side.

The contacts are rated for what they can switch, and the rating depends on the load. Songle's contact table for the form C version gives seven amps at twenty-eight volts DC, and ten amps at a hundred and twenty-five volts AC, for resistive loads such as lamps and heaters. But it gives only three amps at twenty-eight volts DC for inductive loads, such as motors and solenoids. An inductive load is harder on the contacts as they open, so the rating drops.

Contacts also wear with use. Omron rates the G five L E for at least ten million operations with no load, which tests the mechanism, but at least a hundred thousand at its full rated load, which tests the contacts. It gives a contact resistance of at most a hundred milliohms.

## Isolation.

Nothing but the magnetic field connects the coil to the contacts. Omron tests the G five L E's insulation between coil and contacts at two thousand volts AC, for a minute. That separation is the relay's most useful property: the controlling circuit and the switched circuit can be at different voltages, AC and DC, or on entirely unrelated supplies.

## Driving a module.

With a module, the sketch is the same as blinking an L E D. The pin goes high, the module's transistor powers the coil, and common moves to normally open. The article's short sketch sets the pin high, waits five seconds, sets it low, and waits five seconds again, forever. The module's power comes from the Uno's five volt pin, so the coil's current comes from that supply, not from the signal pin. On a typical module, a high input activates the relay, but some are built to switch on with low instead, so check your own module's listing. Low releases the coil, and the spring puts common back on normally closed.

## Idea three: a relay or a transistor?

Both switch a big load from a small signal, and each is better at different things.

A relay switches AC or DC, in either direction. A MOSFET switches DC, in one direction.

A relay gives complete isolation, with separate circuits. A MOSFET shares ground with the controller.

A relay takes ten milliseconds to operate and five to release. A MOSFET is fast enough for P W M.

A relay wears out, at about a hundred thousand operations at full load. A MOSFET has no wear from switching.

A relay's coil needs seventy-one point four milliamps. A MOSFET's gate needs almost none.

And a relay clicks, where a MOSFET is silent.

A relay suits a load that switches occasionally, and needs AC, isolation, or a separate supply: a pump, a lamp on its own supply, a heater. A transistor suits anything that switches often or fast, like a motor's speed through P W M, which is what DC Motors and H-Bridges does.

## Where you might have seen this.

Every car has relays. The classic example is the starter: a starter relay lets the large current of the cranking motor be switched by the small wiring and contacts of the ignition key. Some automotive relays even carry a diode inside the case: the flyback diode, built in.

## Safety: the contacts aren't the whole circuit.

A relay's contacts may be rated for mains voltage, but a relay module's exposed screw terminals and bare solder joints on the back of the board are not a safe enclosure, and a breadboard circuit isn't either. Keep relay projects to low-voltage DC loads, such as twelve volts from a bench supply or a plug-in adapter. Leave mains wiring to someone trained and equipped for it.

## Practice.

Four questions on coils, contacts, and choices. Try each one before the answer.

Question one. Why can't an Uno pin drive the Songle relay's coil directly?

[pause 4]

The coil draws five volts over seventy ohms, seventy-one point four milliamps: three and a half times the pin's twenty milliamp rating. A transistor between pin and coil carries the coil current; the pin only switches the transistor. And the coil needs a flyback diode across it.

Question two. A fan should run all the time, except when the Arduino turns the relay on. Which two terminals does it go between?

[pause 4]

Common and normally closed. Normally closed touches common whenever the coil is off, so the fan runs until the coil pulls common over to normally open.

Question three. Someone tries to dim a lamp with P W M on a relay module's input, on a pin that switches four hundred and ninety times a second. What happens, and how long would a G five L E's contacts last if they did follow it?

[pause 6]

The relay can't keep up. Each cycle is about two milliseconds, and the G five L E takes up to ten milliseconds to operate and five to release, so it chatters, or sits in one position. If the contacts did switch four hundred and ninety times a second at full load, a hundred thousand operations would last a hundred thousand over four ninety, about two hundred and four seconds: under three and a half minutes. Dimming is a transistor's job.

Question four. A twelve volt DC motor draws four amps while running. Can the Songle form C relay switch it?

[pause 4]

No. Its seven amp rating at twenty-eight volts DC is for resistive loads. For inductive loads such as motors, Songle's table gives only three amps. A motor is inductive, so four amps is over the rating. Use a relay rated for the motor, or a MOSFET.

## Quick recap.

A coil moves a switch. Coil on: the armature pulls common from normally closed to normally open. Coil off: the spring puts it back.

The contacts are named for the coil-off state, and form C has all three. A load on common and normally open runs while the coil is powered; on common and normally closed, while it's not.

The coil side. The Songle's coil is seventy ohms, seventy-one point four milliamps at five volts. That's too much for a pin, so it gets a transistor and a flyback diode, or a module.

The contact side. Seven amps at twenty-eight volts DC for resistive loads, three for inductive ones. Motors and solenoids get the lower rating.

Slow and finite. The G five L E takes ten milliseconds to operate and five to release, and lasts a hundred thousand operations at full load. No P W M.

Isolation. Coil and contacts share no wire, so they can use different supplies, AC or DC.

And relay or MOSFET: a relay for occasional switching, AC, and isolation; a MOSFET for fast, frequent, silent switching.

[pause 1]

A relay moves metal with a magnet. A vacuum tube controls a current with no moving parts at all, and did the transistor's work before the transistor existed. Next comes Vacuum Tubes, which shows how.

That's the end of Relays.
