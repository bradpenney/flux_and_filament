---
title: APRS
source: src/content/radio/aprs.md
---

Flux and Filament. Radio, Digital Modes and S D R. Article three: APRS.

[pause 1]

Tune a two metre receiver to a hundred and forty-four point three nine megahertz, the national APRS frequency in the Radio Amateurs of Canada band plan, and every few seconds a short burst of tones comes and goes. Each burst is a packet, and most of them are stations saying where they are. APRS, the Automatic Packet Reporting System, is the packet radio from Digital Modes, put to a different use.

Bob Bruninga, W B four eh P R, who developed it from the nineteen eighties, described it as "a real-time tactical digital communications protocol for exchanging information between a large number of stations covering a large (local) area." And he insisted that it is not a vehicle tracking system. The details here come from John Langner, W B two O S Z, and his APRS documentation project. Three ideas cover how it works.

First, APRS broadcasts. A packet is sent once, to everyone in range, with no connection and no acknowledgement; repetition makes up for losses.

Second, a packet is a line of text with fixed fields. The addresses say who sent it and how far it may travel; the information part, here a position, follows a published format.

And third, the path limits the spread. Digipeaters use up a hop count carried in the packet, and I gates pass what they hear to the internet.

## Idea one: APRS broadcasts.

Packet radio, as Digital Modes describes it, is a conversation between two stations. Each packet is acknowledged, and one that isn't gets sent again. APRS drops that. It uses unnumbered AX twenty-five frames, sent to no one in particular, with no connection set up, and no acknowledgement expected. Wikipedia's account puts it this way: APRS "operates entirely in an unconnected broadcast fashion."

That would be unreliable for a file transfer. For APRS it isn't, because the information is short-lived and repeated. A station sends its position again a little later anyway, every digipeater and station in range gets a copy, and digipeaters multiply the copies further. A lost packet is replaced by the next one.

On two metres, the usual signal is twelve hundred bits per second AFSK, audio frequency-shift keying, using the Bell two oh two tones: twelve hundred hertz for a one, and twenty-two hundred hertz for a zero, sent through an ordinary F M transmitter. The radio carries audio, and a modem turns it into bits: a terminal node controller, a radio with APRS built in, or a computer's sound card running free software, such as Dire Wolf.

Every station shares that one channel, and all of them hear one another. That's what makes APRS useful at an event or an emergency, its original purpose. Anyone with information sends it, and everyone in range receives it, like a voice net with no one controlling it.

## Idea two: a packet is a line of text with fixed fields.

Monitoring software shows a packet as one line of text. Here's an example from W B two O S Z's Understanding APRS Packets, read out piece by piece.

The source is W one K U, dash two. Then the destination, eh P D W sixteen. Then two digipeaters, W one M R eh, and N three L L O, dash three, with an asterisk on the second. Then a colon. And after the colon: an exclamation mark, four two two oh point oh oh N, a slash, oh seven one three eight point oh oh W, a hyphen, and a comment ending "Northborough M eh". Everything before the colon is the AX twenty-five addresses; everything after it is APRS.

The addresses come first.

The source is the sender's call sign. The dash two is a substation identifier, an S S I D, a number from zero to fifteen, so one operator can run up to sixteen stations under one call sign. An S S I D of zero isn't shown. AX twenty-five allows six characters for the call sign; W B two O S Z notes that a longer one has to go in the comment.

The destination, in connected packet, is the station being called. APRS sends to everyone, so the field names the software or device instead. eh P D W sixteen is Dire Wolf, version one point six.

And the digipeater path lists the stations the packet may pass through, and those it already has. The asterisk marks the one being heard.

The information part starts with a data type indicator. An exclamation mark, or an equals sign, is a position without a timestamp, without and with support for messages. A colon is a message, and a semicolon an object.

A position packs latitude and longitude as degrees and minutes run together. Four two two oh point oh oh N is forty-two degrees, twenty minutes north. And oh seven one three eight point oh oh W is seventy-one degrees, thirty-eight minutes west: the format a G P S receiver sends. Two characters around them choose the map symbol, here a slash and a hyphen for a house, and the rest is a free-form comment.

## Messages are the exception.

One kind of APRS packet does ask again. A message names an addressee, and can end with a message number. In W B two O S Z's example, W B two O S Z dash seven sends N two G H the message "Hi, Dave!", ending with an open brace and oh oh one. N two G H replies with a message back to him: ack oh oh one.

The open brace and number ask for an acknowledgement. The receiver replies "ack", with the number, and until it does, the sender repeats the message, up to a set number of tries, then tells its operator whether it got through. It's the ARQ from Digital Modes, applied to one packet type.

## Idea three: the path limits the spread.

A digipeater that repeated everything it heard, heard by other digipeaters that did the same, would flood the channel. A packet could even loop back to be repeated again. APRS controls that in the path. Instead of naming digipeaters, a station uses generic aliases of the form wide, small n, dash, capital N.

The small n is the class of digipeater: one for a local fill-in digipeater covering a gap, and two for a well-sited wide-area one.

The capital N is the hops left: how many more times the packet may be repeated.

A digipeater that answers to an alias with hops left counts N down by one, and inserts its own call sign, so the path records the route. At N equals one, it uses the alias up, and leaves only its call.

Picture four stations in a row. W B two O S Z sends a packet with the path wide one, one, then wide two, two. N two G H, a fill-in digipeater, uses up wide one, one, and puts its own call in its place. W two U B, a wide-area digipeater, inserts its call, and counts wide two, two down to wide two, one. And W eh two N R E uses the last hop, leaving three call signs in the path, and nothing left to repeat.

W B two O S Z's examples use wide one, one, then wide two, one, as the typical path: one hop through a nearby fill-in digipeater, if there is one, then one through a wide-area digipeater.

Two more safeguards keep the channel clear. A digipeater remembers what it has sent, and doesn't send the same packet again within a set time, usually thirty seconds. And it never repeats a packet with its own call sign as the source.

## I gates and the internet.

An I gate, an internet gateway, is a station that passes the packets it hears to the APRS Internet Service, APRS I S: a worldwide network of servers. Websites such as APRS dot F I map that traffic, so you can see what's on the air near you without a radio. The path also works the other way. A message can travel through APRS I S to an I gate near its addressee, and back onto the air, and its acknowledgement can return the same way. The local network works on its own; the internet joins distant ones.

APRS isn't only on the ground: the International Space Station, and some amateur satellites, carry APRS digipeaters.

## APRS under Canada's rules.

In Canada, an APRS packet meets the same rules as any other amateur transmission.

Who may transmit: the two metre band, a hundred and forty-four to a hundred and forty-eight megahertz, is open to the Basic Qualification, with a thirty kilohertz bandwidth limit.

Identification: R B R four asks for the assigned call sign. In a packet whose source is a call sign, every transmission identifies itself. APRS software also lets a station use a descriptive tactical name as its source, at an event for example, and such a packet doesn't carry the call sign by itself.

No secret codes: the Regulations allow only codes "that are not secret." APRS's formats are published, including Mic-E, the compact encoding that packs part of a position into the destination field.

And the frequency: a hundred and forty-four point three nine megahertz comes from the band plan, a convention among amateurs rather than a regulation, like the rest of the plan.

## Common misconceptions.

Four beliefs about APRS that the protocol doesn't bear out.

"APRS is a vehicle tracking system." Its creator said plainly that it isn't. Positions are one kind of information, among weather reports, objects, messages, bulletins and telemetry, all shared with everyone in the area.

"Every APRS packet is acknowledged." Only messages with a message number are. Positions and other broadcasts are sent and repeated, never acknowledged.

"A longer path reaches more people." Every hop is retransmitted by every digipeater that hears it, so each extra hop adds traffic over a wider area, on a channel everyone shares. The path limits exist to keep that from swamping it.

And "APRS dot F I shows everything on the air." It shows what I gates heard and passed to APRS I S. A packet that no I gate hears never appears.

## Practice.

Four questions on broadcasts, packets and paths. Try each one before the answer.

Question one. A connected packet transfer resends anything unacknowledged. Why can APRS positions do without that?

[pause 5]

A position is short-lived and repeated. The station sends a fresh one later anyway, and every station and digipeater in range gets its own copy. A lost packet is replaced by the next one, so resending the old one would only add traffic.

Question two. A packet's information part begins with an exclamation mark, then four five one two point five oh N, a slash, and oh six three three six point oh oh W. Where is the station, in degrees and minutes?

[pause 7]

Forty-five degrees, twelve point five minutes north; sixty-three degrees, thirty-six minutes west. Latitude is two digits of degrees, then minutes. Longitude is three digits of degrees, with a leading zero, then minutes. The exclamation mark says it's a position without a timestamp.

Question three. A packet leaves with the path wide one, one, then wide two, one. A fill-in digipeater, V E one eh eh eh, repeats it, then a wide-area digipeater, V E one B B B. What does the path read after each? And can anyone repeat it after that?

[pause 8]

After the first, V E one eh eh eh, starred, then wide two, one: the wide one, one used up, and replaced by its call. After the second, V E one eh eh eh, then V E one B B B, starred: the last hop used. And no: no hops are left, so no digipeater will repeat it again.

Question four. You send a message to V E one X Y Z: "At the gate", ending with an open brace and twelve. No reply comes. What does your radio do, and what would stop it?

[pause 5]

The open brace and twelve ask for an acknowledgement, so the radio sends the message again, up to its set number of attempts. An ack twelve from V E one X Y Z stops it. If none arrives, it gives up, and tells you the message wasn't delivered.

## Quick recap.

APRS, the Automatic Packet Reporting System, is one shared channel, where everyone hears everyone. It's not a vehicle tracker: positions are one data type among many.

It broadcasts unnumbered AX twenty-five frames, with no connection and no acknowledgement. Repetition and digipeaters replace lost packets.

On two metres, the signal is twelve hundred bits per second Bell two oh two AFSK, twelve hundred and twenty-two hundred hertz, through F M, on a hundred and forty-four point three nine megahertz in the band plan.

The addresses are the source call sign, with an S S I D from zero to fifteen; a destination that names the device; and the path, with an asterisk marking the station heard.

The information part starts with a data type indicator: an exclamation mark or equals sign for a position, a colon for a message. Positions are degrees and minutes, run together.

A message ending in an open brace and a number asks for an ack, and the sender retries until it gets one, or gives up.

In wide n dash N, small n is the class, one for fill-in, two for wide-area, and capital N the hops left. The typical path is wide one, one, then wide two, one, and duplicates are dropped for about thirty seconds.

And I gates pass packets to the APRS Internet Service. APRS dot F I maps them, and messages can cross it, and return to the air.

[pause 1]

That completes Digital Modes and S D R, the last topic in the Radio section. An S D R tuned to a hundred and forty-four point three nine megahertz, with decoding software, is a way to watch APRS packets arrive, before transmitting any.

That's the end of APRS.
