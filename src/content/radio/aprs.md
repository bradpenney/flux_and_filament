---
date: "2026-12-24 06:00"
title: "APRS: Positions, Messages and Paths on 144.390 MHz"
description: "How APRS uses packet radio: broadcasts with no connection, reading a position packet, WIDEn-N paths and hop counts, and IGates linking the air to the internet."
heading: "APRS"
level: Intermediate
section: radio
deck:
  file: /downloads/radio/aprs.apkg
  cards: 12
  blurb: "Packet radio as a broadcast: position packets, messages and acks, WIDEn-N paths, and IGates."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *Radio*, in *Digital Modes & SDR*, beside the cards from any other article you've added."
---

:::about
The third article in **[Digital Modes & SDR](/radio/digital_modes_and_sdr/)**, after [Software-Defined Radio](/radio/software_defined_radio/). Beyond the Basic exam. It builds on packet radio from [Digital Modes](/radio/digital_modes/#idea-three-packet-radio-asks-again): AX.25 frames, digipeaters and ARQ. The details come from John Langner (WB2OSZ)'s APRS documentation project, which gathers the protocol's working practice, and its creator Bob Bruninga (WB4APR)'s own description.
:::

Tune a 2 m receiver to 144.390 MHz, the national APRS frequency in the [Radio Amateurs of Canada band plan](/radio/repeaters_and_simplex/#the-band-plan), and every few seconds a short burst of tones comes and goes. Each burst is a packet, and most of them are stations saying where they are. APRS, the **Automatic Packet Reporting System**, is the packet radio from [Digital Modes](/radio/digital_modes/), put to a different use.

Bruninga, who developed it from the 1980s, described it as "a real-time tactical digital communications protocol for exchanging information between a large number of stations covering a large (local) area," and insisted that it is not a vehicle tracking system. Three ideas cover how it works:

1. **APRS broadcasts.** A packet is sent once to everyone in range, with no connection and no acknowledgement; repetition makes up for losses.
2. **A packet is a line of text with fixed fields.** The addresses say who sent it and how far it may travel; the information part, here a position, follows a published format.
3. **The path limits the spread.** Digipeaters use up a hop count carried in the packet, and IGates pass what they hear to the internet.

## Idea One: APRS Broadcasts

Packet radio as [Digital Modes](/radio/digital_modes/#automatic-repeat-request) describes it is a conversation between two stations: each packet is acknowledged, and one that isn't gets sent again. APRS drops that. It uses **unnumbered** AX.25 frames, sent to no one in particular, with no connection set up and no acknowledgement expected. Wikipedia's account puts it this way: APRS "operates entirely in an unconnected broadcast fashion."

That would be unreliable for a file transfer. For APRS it isn't, because the information is short-lived and repeated. A station sends its position again a little later anyway, every digipeater and station in range gets a copy, and digipeaters multiply the copies further. A lost packet is replaced by the next one.

On 2 m, the usual signal is **1,200 bit/s AFSK** (audio frequency-shift keying) using the **Bell 202** tones, 1,200 Hz for a 1 and 2,200 Hz for a 0, sent through an ordinary FM transmitter. The radio carries audio, and a modem turns it into bits: a terminal node controller (TNC), a radio with APRS built in, or a computer's sound card running free software such as Dire Wolf.

Every station shares that one channel, and all of them hear one another. That's what makes APRS useful at an event or an emergency, its original purpose: anyone with information sends it, and everyone in range receives it, like a voice net with no one controlling it.

## Idea Two: A Packet Is a Line of Text With Fixed Fields

Monitoring software shows a packet as one line of text. This is an example from WB2OSZ's *Understanding APRS Packets*:

```text title="A position report as heard"
W1KU-2>APDW16,W1MRA,N3LLO-3*:!4220.00N/07138.00W-PHG2020Northborough MA
```

<figure>
  <img src="/images/radio/aprs/packet.svg" alt="An APRS position report split into fields. Addresses: the source W1KU-2, a call sign with SSID 2; APDW16, the device identifier for Dire Wolf version 1.6; and the digipeaters W1MRA and N3LLO-3, with an asterisk marking the one being heard. Information: an exclamation mark meaning a position without messaging; 4220.00N, 42 degrees 20 minutes north; a slash choosing the symbol table; 07138.00W, 71 degrees 38 minutes west; a hyphen, the house symbol; and a free-text comment." width="900" loading="lazy">
  <figcaption>Everything before the colon is the AX.25 addresses; everything after is APRS.</figcaption>
</figure>

The **addresses** come before the colon:

- **Source** — the sender's call sign. The `-2` is a **substation identifier** (SSID), a number from 0 to 15, so one operator can run up to 16 stations under one call sign; an SSID of 0 isn't shown. AX.25 allows six characters for the call sign; WB2OSZ notes that a longer one has to go in the comment.
- **Destination** — in connected packet, the station being called. APRS sends to everyone, so the field names the software or device instead: `APDW16` is Dire Wolf version 1.6.
- **Digipeater path** — the stations the packet may pass through, and those it already has. The `*` marks the one being heard.

The **information part** starts with a **data type indicator**: `!` and `=` are positions without a timestamp, without and with support for messages; `:` is a message; `;` an object. A position packs latitude and longitude as degrees and minutes run together, `4220.00N` for 42° 20.00′ N and `07138.00W` for 71° 38.00′ W, the format a GPS receiver sends. Two characters around them choose the map symbol, `/` and `-` for a house, and the rest is a free-form comment.

### Messages Are the Exception

One kind of APRS packet does ask again. A **message** names an addressee and can end with a message number:

```text title="A message and its acknowledgement, from WB2OSZ"
WB2OSZ-7>APK003::N2GH     :Hi, Dave!{001
N2GH>APK003::WB2OSZ-7 :ack001
```

The `{001` asks for an acknowledgement. The receiver replies `ack001`, and until it does, the sender repeats the message, up to a set number of tries, then tells its operator whether it got through. It's the ARQ from [Digital Modes](/radio/digital_modes/#automatic-repeat-request), applied to one packet type.

## Idea Three: The Path Limits the Spread

A digipeater that repeated everything it heard, heard by other digipeaters that did the same, would flood the channel; a packet could even loop back to be repeated again. APRS controls that in the path. Instead of naming digipeaters, a station uses generic aliases of the form **WIDEn-N**:

- **n** — the class of digipeater: 1 for a local **fill-in** digipeater covering a gap, 2 for a well-sited **wide-area** one.
- **N** — the **hops** left: how many more times the packet may be repeated.

A digipeater that answers to an alias with hops left counts N down by one and inserts its own call sign, so the path records the route. At N = 1, it uses the alias up and leaves only its call:

<figure>
  <img src="/images/radio/aprs/hops.svg" alt="Four stations in a row. WB2OSZ sends a packet with the path WIDE1-1,WIDE2-2. N2GH, a fill-in digipeater, uses up WIDE1-1 and puts its own call in its place, marked with an asterisk. W2UB, a wide-area digipeater, inserts its call and counts WIDE2-2 down to WIDE2-1. WA2NRE uses the last hop, leaving N2GH, W2UB, WA2NRE in the path and nothing left to repeat." width="900" loading="lazy">
  <figcaption>Three hops, three call signs left in the path, and no hops remaining.</figcaption>
</figure>

WB2OSZ's examples use `WIDE1-1,WIDE2-1` as the typical path: one hop through a nearby fill-in digipeater if there is one, then one through a wide-area digipeater. Two more safeguards keep the channel clear. A digipeater remembers what it has sent and doesn't send the same packet again within a set time, usually 30 seconds, and it never repeats a packet with its own call sign as the source.

### IGates and the Internet

An **IGate** (internet gateway) is a station that passes the packets it hears to the **APRS Internet Service** (APRS-IS), a worldwide network of servers. Websites such as aprs.fi map that traffic, so you can see what's on the air near you without a radio. The path also works the other way: a message can travel through APRS-IS to an IGate near its addressee and back onto the air, and its acknowledgement can return the same way.

<figure>
  <img src="/images/radio/aprs/network.svg" alt="Two areas on the air and the internet between them. In one area, your station's packet goes through a digipeater, which repeats it on the same frequency, to an IGate, which passes it to the APRS Internet Service. Websites such as aprs.fi map that traffic without a radio. A message can travel on through APRS-IS to an IGate in another area and back onto the air to the station it's addressed to, which sends an acknowledgement back the same way." width="900" loading="lazy">
  <figcaption>The local network works on its own; the internet joins distant ones.</figcaption>
</figure>

APRS isn't only on the ground: the International Space Station and some amateur satellites carry APRS digipeaters.

## APRS Under Canada's Rules

In Canada, an APRS packet meets the same rules as any other amateur transmission.

- **Who may transmit:** the 2 m band, 144–148 MHz, is open to the Basic Qualification, with a 30 kHz bandwidth limit, from [What You May Transmit](/radio/what_you_may_transmit/).
- **Identification:** RBR-4 asks for the assigned call sign. In a packet whose source is a call sign, every transmission identifies itself. APRS software also lets a station use a descriptive **tactical** name as its source, at an event for example; such a packet doesn't carry the call sign by itself.
- **No secret codes:** the Regulations allow only codes "that are not secret," as [What You May Say](/radio/what_you_may_say/) explains. APRS's formats are published, including Mic-E, the compact encoding that packs part of a position into the destination field.
- **The frequency:** 144.390 MHz comes from the band plan, a convention among amateurs rather than a regulation, like the rest of the plan in [Repeaters and Simplex](/radio/repeaters_and_simplex/#the-band-plan).

## Common Misconceptions

Four beliefs about APRS that the protocol doesn't bear out.

- **"APRS is a vehicle tracking system."** Its creator said plainly that it isn't: positions are one kind of information among weather reports, objects, messages, bulletins and telemetry, all shared with everyone in the area.
- **"Every APRS packet is acknowledged."** Only messages with a message number are. Positions and other broadcasts are sent and repeated, never acknowledged.
- **"A longer path reaches more people."** Every hop is retransmitted by every digipeater that hears it, so each extra hop adds traffic over a wider area on a channel everyone shares. The path limits exist to keep that from swamping it.
- **"aprs.fi shows everything on the air."** It shows what IGates heard and passed to APRS-IS. A packet that no IGate hears never appears.

## Practice

Four questions on broadcasts, packets and paths.

::::question[1. No Connection]{collapsed}
A connected packet transfer resends anything unacknowledged. Why can APRS positions do without that?

:::tip[Solution]{collapsed}
A position is **short-lived and repeated**: the station sends a fresh one later anyway, and every station and digipeater in range gets its own copy. A lost packet is replaced by the next one, so resending the old one would only add traffic.
:::
::::

::::question[2. Reading the Position]{collapsed}
A packet's information part begins `!4512.50N/06336.00W`. Where is the station, in degrees and minutes?

:::tip[Solution]{collapsed}
**45° 12.50′ N, 63° 36.00′ W.** Latitude is two digits of degrees then minutes; longitude is three digits of degrees, with a leading zero, then minutes. The `!` says it's a position without a timestamp.
:::
::::

::::question[3. Counting Hops]{collapsed}
A packet leaves with the path `WIDE1-1,WIDE2-1`. A fill-in digipeater VE1AAA repeats it, then a wide-area digipeater VE1BBB. What does the path read after each, and can anyone repeat it after that?

:::tip[Solution]{collapsed}
After VE1AAA: **`VE1AAA*,WIDE2-1`**, the WIDE1-1 used up and replaced by its call. After VE1BBB: **`VE1AAA,VE1BBB*`**, the last hop used. **No:** no hops are left, so no digipeater will repeat it again.
:::
::::

::::question[4. The Message That Retries]{collapsed}
You send `:VE1XYZ   :At the gate{12`, and no reply comes. What does your radio do, and what would stop it?

:::tip[Solution]{collapsed}
The `{12` asks for an acknowledgement, so the radio **sends the message again**, up to its set number of attempts. An **`ack12`** from VE1XYZ stops it; if none arrives, it gives up and tells you the message wasn't delivered.
:::
::::

## Quick Recap

:::recap
- **APRS**
  Automatic Packet Reporting System: one shared channel, everyone hears everyone. Not a vehicle tracker; positions are one data type among many.
- **Broadcast**
  Unnumbered AX.25 frames, no connection, no acknowledgement. Repetition and digipeaters replace lost packets.
- **The signal**
  On 2 m, 1,200 bit/s Bell 202 AFSK (1,200 and 2,200 Hz) through FM; 144.390 MHz in the band plan.
- **Addresses**
  Source call sign with SSID 0–15; destination names the device; the path, with * marking the station heard.
- **Information**
  Starts with a data type indicator: ! or = position, : message. Positions as ddmm.mm and dddmm.mm.
- **Messages**
  A {number asks for an ack; the sender retries until it gets one or gives up.
- **WIDEn-N**
  n is the class (1 fill-in, 2 wide-area), N the hops left. Typical path WIDE1-1,WIDE2-1. Duplicates dropped for about 30 s.
- **IGate, APRS-IS**
  IGates pass packets to the internet service; aprs.fi maps them; messages can cross it and return to the air.
:::

::flashcards

## What's Next

That completes the [Digital Modes & SDR](/radio/digital_modes_and_sdr/) topic. An SDR from **[Software-Defined Radio](/radio/software_defined_radio/)** tuned to 144.390 MHz, with decoding software, is a way to watch APRS packets arrive before transmitting any. The [Practical Tools](/radio/tools/flashcards/) shelf has the decks for every Radio article.

## Further Reading

**Sources**

- [WB2OSZ: Understanding APRS Packets (PDF)](https://github.com/wb2osz/aprsspec/raw/main/Understanding-APRS-Packets.pdf) — addresses, SSIDs, the path, position reports and messages, field by field
- [WB2OSZ: APRS Digipeater Algorithm (PDF)](https://github.com/wb2osz/aprsspec/raw/main/APRS-Digipeater-Algorithm.pdf) — WIDEn-N, hop counts and duplicate suppression
- [WB2OSZ: What is APRS? (PDF)](https://github.com/wb2osz/aprsspec/raw/main/What-is-APRS.pdf) — Bruninga's description, the data types, IGates and APRS-IS
- [Wikipedia: Automatic Packet Reporting System](https://en.wikipedia.org/wiki/Automatic_Packet_Reporting_System) — history, the broadcast design, and frequencies by region
- [Wikipedia: Bell 202](https://en.wikipedia.org/wiki/Bell_202) — the 1,200 and 2,200 Hz tones

**Related Articles**

- [Digital Modes](/radio/digital_modes/) — AX.25, digipeaters and ARQ in connected packet radio
- [Repeaters and Simplex](/radio/repeaters_and_simplex/) — the 2 m band plan and voice repeaters
- [What You May Say](/radio/what_you_may_say/) — Canada's rules on codes and content
