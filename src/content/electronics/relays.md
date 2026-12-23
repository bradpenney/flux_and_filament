---
date: "2026-12-23 20:00"
title: "Relays: A Small Current Moving a Separate Switch"
description: "How a relay's coil moves its contacts, why its two sides carry separate ratings, driving one from an Arduino, and when a relay beats a transistor."
heading: "Relays"
level: Beginner
section: electronics
deck:
  file: /downloads/electronics/relays.apkg
  cards: 12
  blurb: "A coil that moves a separate switch: COM, NO and NC, coil and contact ratings, driving a module, and relay or transistor."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *Electronics*, in *Components*, beside the cards from any other article you've added."
---

:::about
Follows [Transistors](/electronics/transistors/#switching-bigger-loads-with-a-mosfet), which switches a load from a pin with a MOSFET. It uses [Magnetism and Electromagnetism](/electronics/magnetism/) (a coil carrying current is a magnet) and the [flyback diode](/electronics/diodes_and_leds/#taming-a-coil-the-flyback-diode) from Diodes and LEDs. The numbers come from the datasheets for the Songle SRD-05VDC-SL-C, the blue relay on most hobby relay modules, and Omron's G5LE.
:::

A transistor switches a load electrically: a small voltage on its gate or base lets current through. A relay does the same job mechanically. A small current through a coil makes a magnet, the magnet pulls a strip of iron, and the iron moves a real switch with metal contacts. It's an older and slower way to switch, and it has one property a transistor doesn't: the circuit doing the switching and the circuit being switched share no wire at all.

Three ideas cover it:

1. **A coil moves a switch.** Current in the coil pulls the contacts over; a spring pushes them back when it stops.
2. **Two circuits, two sets of ratings.** The coil has a voltage and current to be driven at; the contacts have a voltage and current they can switch. The datasheet lists them separately because they're separate circuits.
3. **A relay or a transistor?** The relay switches AC or DC with near-zero resistance and full isolation; the transistor switches faster, silently, and without wearing out.

## Idea One: A Coil Moves a Switch

A relay is a coil around an iron core, a hinged iron **armature**, a spring and a set of contacts ([Wikipedia, Relay](https://en.wikipedia.org/wiki/Relay)). With no current in the coil, the spring holds the armature away from the core. Current turns the coil into an electromagnet, as [Magnetism and Electromagnetism](/electronics/magnetism/) describes, and the field pulls the armature in against the spring. The armature carries a contact with it, and the click you hear is that contact moving.

<figure>
  <img src="/images/electronics/relays/inside.svg" alt="Two views of a relay. A copper-wound coil sits under a pivoting iron armature held up by a spring; the armature carries the common contact, COM. With the coil off, the spring holds COM against the normally closed contact, NC. With current in the coil, its magnetic field pulls the armature down, and COM moves to the normally open contact, NO." width="900" loading="lazy">
  <figcaption>The moving contact, COM, rests on NC until the coil pulls it over to NO.</figcaption>
</figure>

The contacts are named for where they sit with the coil off. The moving one is **COM** (common). **NC** (normally closed) touches COM until the coil is powered; **NO** (normally open) touches it only while the coil is powered. A relay with all three, like the SRD-05VDC-SL-C, is called **form C**, a changeover: it can connect a load in either state. Wire the load between COM and NO and it runs only while the coil is on; between COM and NC, it runs except when the coil is on.

Moving metal takes time. Omron's G5LE datasheet gives its operate time as 10 ms at most and its release time as 5 ms at most. That's fine for switching a lamp or a pump on and off, and far too slow for [PWM](/electronics/pwm_and_servos/), where an Uno's pin switches 490 times a second.

## Idea Two: Two Circuits, Two Sets of Ratings

A relay's coil and contacts are two separate circuits, and its datasheet rates them separately.

<figure>
  <img src="/images/electronics/relays/isolation.svg" alt="Two circuits side by side, separated by a dashed line. On the left, an Arduino pin drives a transistor through a 1 kilohm resistor; the transistor switches the relay's 5 volt coil, 70 ohms drawing 71.4 milliamps, with a flyback diode across it. On the right, a 12 volt supply feeds a lamp through the relay's COM and NO contacts. No wire crosses between the two sides; only the coil's magnetic field reaches the contacts." width="900" loading="lazy">
  <figcaption>The Arduino's circuit ends at the coil. The lamp's circuit runs through the contacts. Only the magnetic field crosses between them.</figcaption>
</figure>

### The Coil Side

The coil is what the Arduino has to drive. Songle's coil table for the 5 V SRD-05VDC-SL-C gives a nominal current of **71.4 mA** through a coil resistance of **70 Ω**, about 0.36 W. That's [Ohm's law](/electronics/ohms_law/): 5 V ÷ 70 Ω = 71.4 mA. The table also gives the coil's tolerances: it pulls in by 75% of its rated voltage (3.75 V), drops out only below 10% (0.5 V), and can take up to 120% (6 V).

71.4 mA is three and a half times the 20 mA an Uno pin is rated for, so a pin can't drive the coil directly. It needs a transistor between them, switched by the pin, exactly like the fan in [Transistors](/electronics/transistors/#switching-bigger-loads-with-a-mosfet). And the coil is an inductor: when the transistor turns it off, the collapsing field produces a voltage spike that can destroy the transistor, so a **flyback diode** goes across the coil, as [Diodes and LEDs](/electronics/diodes_and_leds/#taming-a-coil-the-flyback-diode) explains.

A **relay module** packages all of that. Components101's description of a typical 5 V single-channel module lists the relay, a switching transistor, the flyback diode, an LED that lights when the coil is powered, and screw terminals for COM, NO and NC. The module's input then draws only what the transistor needs, and the module takes about 70 mA from its 5 V supply while the relay is on.

### The Contact Side

The contacts are rated for what they can switch, and the rating depends on the load. Songle's contact table for the form C version gives **7 A at 28 V DC** and 10 A at 125 V AC for resistive loads such as lamps and heaters, but only **3 A at 28 V DC** for inductive loads such as motors and solenoids. An inductive load is harder on the contacts as they open, so the rating drops.

Contacts also wear with use. Omron rates the G5LE for at least 10,000,000 operations with no load (the mechanism) but at least 100,000 at its full rated load (the contacts), and gives a contact resistance of at most 100 mΩ.

### Isolation

Nothing but the magnetic field connects the coil to the contacts. Omron tests the G5LE's insulation between coil and contacts at 2,000 V AC for a minute. That separation is the relay's most useful property: the controlling circuit and the switched circuit can be at different voltages, AC and DC, or on entirely unrelated supplies.

### Driving a Module

With a module, the sketch is the same as blinking an LED: the pin goes high, the module's transistor powers the coil, and COM moves to NO.

```cpp title="Switching a relay module"
const int relayPin = 7;   // (1)

void setup() {
  pinMode(relayPin, OUTPUT);
}

void loop() {
  digitalWrite(relayPin, HIGH);   // (2)
  delay(5000);
  digitalWrite(relayPin, LOW);    // (3)
  delay(5000);
}
```

1. The module's IN pin. Its VCC and GND go to the Uno's 5 V and GND; the coil's current comes from that 5 V, not from the pin.
2. On Components101's module, a HIGH input activates the relay: COM moves to NO, and a lamp wired through COM and NO comes on. Check your own module's listing, since some are built to switch on with LOW instead.
3. LOW releases the coil, and the spring puts COM back on NC.

## Idea Three: A Relay or a Transistor?

Both switch a big load from a small signal, and each is better at different things.

| | Relay | MOSFET |
|---|---|---|
| Switches | AC or DC, either direction | DC, one direction |
| Isolation | Complete: separate circuits | Shares ground with the controller |
| Speed | 10 ms to operate, 5 ms to release (G5LE) | Fast enough for PWM |
| Wear | 100,000 operations at full load (G5LE) | None from switching |
| Control current | 71.4 mA for the coil (SRD-05VDC) | Almost none at the gate |
| Noise | Clicks | Silent |

A relay suits a load that switches occasionally and needs AC, isolation, or a separate supply: a pump, a lamp on its own supply, a heater. A transistor suits anything that switches often or fast, like a motor's speed through PWM, which is what [DC Motors and H-Bridges](/electronics/dc_motors/) does.

## Where You Might Have Seen This

Every car has relays. Wikipedia's example is the starter: a starter relay lets the large current of the cranking motor be switched by the small wiring and contacts of the ignition key. It also notes that some automotive relays carry a diode inside the case, the flyback diode built in.

## Safety: The Contacts Aren't the Whole Circuit

A relay's contacts may be rated for mains voltage, but a relay module's exposed screw terminals and bare solder joints on the back of the board are not a safe enclosure, and a breadboard circuit isn't either. Keep relay projects to low-voltage DC loads, such as 12 V from a bench supply or a plug-in adapter. As [Using a Multimeter](/electronics/tools/multimeter/#safety) says of measuring, leave mains wiring to someone trained and equipped for it.

## Practice

Four questions on coils, contacts and choices.

::::question[1. Straight From the Pin?]{collapsed}
Why can't an Uno pin drive an SRD-05VDC-SL-C coil directly?

:::tip[Solution]{collapsed}
The coil draws **5 V ÷ 70 Ω = 71.4 mA**, three and a half times the pin's 20 mA rating. A transistor between pin and coil carries the coil current; the pin only switches the transistor. And the coil needs a flyback diode across it.
:::
::::

::::question[2. On Unless Told Otherwise]{collapsed}
A fan should run all the time except when the Arduino turns the relay on. Which two terminals does it go between?

:::tip[Solution]{collapsed}
**COM and NC.** NC touches COM whenever the coil is off, so the fan runs until the coil pulls COM over to NO.
:::
::::

::::question[3. PWM Through a Relay]{collapsed}
Someone tries `analogWrite()` on a relay module's input to dim a lamp, on a pin that switches 490 times a second. What happens, and how long would a G5LE's contacts last if they did follow it?

:::tip[Solution]{collapsed}
The relay **can't keep up**: each cycle is about 2 ms, and the G5LE takes up to 10 ms to operate and 5 ms to release, so it chatters or sits in one position. If the contacts did switch 490 times a second at full load, 100,000 operations would last **100,000 ÷ 490 ≈ 204 seconds**, under three and a half minutes. Dimming is a transistor's job.
:::
::::

::::question[4. A Motor on the Contacts]{collapsed}
A 12 V DC motor draws 4 A while running. Can an SRD-05VDC-SL-C (form C) switch it?

:::tip[Solution]{collapsed}
**No.** Its 7 A at 28 V DC rating is for resistive loads; for inductive loads such as motors, Songle's table gives only **3 A at 28 V DC**. A motor is inductive, so 4 A is over the rating. Use a relay rated for the motor, or a MOSFET.
:::
::::

## Quick Recap

:::recap
- **A coil moves a switch**
  Coil on: the armature pulls COM from NC to NO. Coil off: the spring puts it back.
- **COM, NO, NC**
  Named for the coil-off state. Form C has all three. Load on COM–NO runs while powered; COM–NC, while not.
- **The coil side**
  SRD-05VDC: 70 Ω, 71.4 mA at 5 V. Too much for a pin: a transistor and a flyback diode, or a module.
- **The contact side**
  SRD form C: 7 A at 28 V DC resistive, 3 A inductive. Motors and solenoids get the lower rating.
- **Slow and finite**
  G5LE: 10 ms to operate, 5 ms to release; 100,000 operations at full load. No PWM.
- **Isolation**
  Coil and contacts share no wire (G5LE: tested at 2,000 V AC). Different supplies, AC or DC.
- **Relay or MOSFET**
  Relay for occasional switching, AC, isolation. MOSFET for fast, frequent, silent switching.
:::

::flashcards

## What's Next

A relay moves metal with a magnet; a vacuum tube controls a current with no moving parts at all, and did the transistor's work before the transistor existed. **[Vacuum Tubes](/electronics/vacuum_tubes/)** shows how.

## Further Reading

**Datasheets**

- [Songle SRD relay datasheet (via Components101)](https://components101.com/sites/default/files/component_datasheet/5V%20Relay%20Datasheet.pdf) — the coil data chart and contact ratings for the SRD series
- [Omron G5LE datasheet](https://omronfs.omron.com/en_US/ecb/products/pdf/en-g5le.pdf) — operate and release times, contact resistance, insulation, and durability

**Reference**

- [Wikipedia: Relay](https://en.wikipedia.org/wiki/Relay) — the parts of a relay, its contact forms, and the car starter relay
- [Components101: 5V Single Channel Relay Module](https://components101.com/switches/5v-single-channel-relay-module-pinout-features-applications-working-datasheet) — what a module adds to the bare relay

**Related Articles**

- [Transistors](/electronics/transistors/) — the electronic switch, and the one a relay needs in front of its coil
- [Diodes and LEDs](/electronics/diodes_and_leds/) — the flyback diode
- [Inductors](/electronics/inductors/) — why switching a coil off makes a spike
- [DC Motors and H-Bridges](/electronics/dc_motors/) — switching a motor fast enough to set its speed
