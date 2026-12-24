---
title: "Breadboards: Prototype Circuits Without Soldering"
source: src/content/electronics/tools/breadboards.md
---

Flux and Filament. Electronics, Practical Tools. Breadboards: Prototype Circuits Without Soldering.

[pause 1]

A new circuit rarely works on the first try. Without a breadboard, testing it means soldering components together, and solder is semi-permanent: get a connection wrong, or choose the wrong resistor, and everything has to be desoldered to try again. It's slow, it stresses components, and it discourages experimenting.

A breadboard removes all of that. Push components into holes, connect them with jumper wires, and the circuit works, with no heat and no commitment. Pull everything out, and the board resets. Every circuit in this section starts on one.

A full-size eight hundred and thirty point breadboard costs five to fifteen dollars, and will last years. It's the first thing to buy alongside any microcontroller kit.

## How the holes connect.

Picture the component area: the dense grid of holes between the power rails. It's divided into a left half, columns a through e, and a right half, columns f through j, separated by the channel running down the middle. Rows are numbered starting from one.

Inside the board, each row of five holds a metal clip. Anything inserted into holes a five, b five, c five, d five, or e five touches the same clip, so they're all one electrical node. Holes f five through j five are a separate clip, on the other side of the gap. Nothing connects across the centre gap.

The centre gap is designed for components that intentionally span it. Integrated circuits, small chips with a row of pins on each side, are the most common example: one row lands in columns a to e, the other in columns f to j, keeping both sides electrically separate. Tactile switches are designed the same way. So the rule is to know whether a component is meant to span the gap.

## Power rails.

The red and blue strips along each long edge are the power rails. Unlike the component rows, they run the length of the board. The plus rail, with the red stripe, carries the supply voltage: three point three volts, five volts, or whatever the circuit needs. The minus rail, with the blue stripe, is ground: the zero volt reference.

Connect power once to the rails, then use short jumper wires to bring it into the component area wherever you need it.

A breadboard is for low-voltage, low-current circuits. The spring clips have a rating: BusBoard's B B eight thirty, for example, is rated at thirty-six volts and two amps, and unbranded boards often publish no rating at all. Never put mains wiring on one. The long parallel clips also add capacitance between neighbouring rows, which upsets radio-frequency circuits; those are built on a printed or soldered board instead.

A warning: the rail break. Many breadboards, especially full-size boards, have a break in the middle of each power rail, often marked by a gap in the red and blue lines. The two halves are not connected. A multimeter in continuity mode settles it: probe from one end of the plus rail to the other, and no beep means a break. If your circuit spans the full board, bridge the gap with a short jumper. Miss this, and that half of the rail won't have power, and nothing connected to it will work.

## A circuit on a breadboard.

The article's photo shows a real circuit: an Arduino Uno connected to a half-size breadboard, with two tactile buttons, a resistor, and an L E D, wired as the parallel switch circuit from Series and Parallel Circuits. Jumper wires carry power and ground from the Arduino into the rails, and each component occupies its own rows. Components sharing a row are electrically connected through the clip inside the board, with no wires needed between them.

## Common mistakes.

Most breadboard faults come down to five mistakes.

Assuming the two halves of a row are connected. There's no connection across the centre gap: e ten and f ten are separate nodes. A component can span the gap perfectly well, with each leg joining its own row, but nothing else crosses it. A wire in a ten and a wire in j ten aren't connected, however much the shared row number suggests they are. Add a jumper when a signal needs to cross.

Off-by-one rows. Row ten and row eleven look identical. Miscounting by one row creates a broken circuit, or an accidental short. Count carefully. On large circuits, different-coloured jumper wires help track what connects to what.

Ignoring the rail break: the most common reason a circuit works on one half of the board, but not the other. Test your rails once in continuity mode before trusting them.

Partially seated components. A leg pushed in at an angle may not be making contact with the internal clip. Push straight down until it stops. Intermittent connections, working when you press on them and failing when you don't, are almost always a seating problem.

And running out of row space. Each row has five holes. When a row fills up, bridge to an adjacent empty row with a short jumper. Don't force two legs into one hole: it spreads the clip, and damages the board permanently.

## Practice.

Three quick questions. Try each one before the answer.

Question one. On a standard breadboard, which of these pairs share an electrical connection? a five and e five; a five and a six; f five and j five; and a five and f five.

[pause 6]

a five and e five: yes, same row, same side of the gap. a five and a six: no; same column letter, but different rows, and columns don't connect. f five and j five: yes, same row, same side of the gap. And a five and f five: no; same row number, but opposite sides of the centre gap.

Question two. A circuit isn't working. Tracing the wiring: the L E D's anode is in e ten, its cathode is in f ten, and a resistor runs from a ten to the plus rail. What's wrong?

[pause 6]

The L E D's cathode has nowhere to go. The L E D itself is placed correctly: spanning the gap puts the anode in the left half of row ten, with the resistor, and the cathode in the right half, two separate nodes, which is exactly what an L E D needs. But nothing else sits in f ten to j ten, so current has no path back to ground. Add a jumper from any free hole in that half, say j ten, to the minus rail. Moving both legs into the left half would be the real mistake: both legs in one node shorts the L E D out, so it never lights.

Question three. Components on one half of your board work; the other half is dead. Power and ground are confirmed good on the working side. What's the most likely cause, and how do you fix it?

[pause 5]

The power rail break. Many full-size breadboards have a gap midway along each rail, and the two halves are not connected. Check continuity along both the plus and minus rails, with a multimeter in continuity mode. If either doesn't beep end to end, bridge the gap with a short jumper wire connecting the two halves.

## Quick recap.

Component rows: holes a to e in a row are connected. Holes f to j in the same row are a separate node. The centre gap separates the two halves.

Power rails: the red plus and blue minus strips run the length of the board. Watch for a break in the middle, and bridge it with a jumper if your circuit spans both halves.

The centre gap is deliberate: it's there for components designed to span it, like I C chips and tactile switches. The question is whether your component is meant to bridge it.

And no commitment: pull everything out, and start over. Breadboards are for prototyping. Once a circuit works, move to something permanent.

[pause 1]

Next on the tools shelf comes arduino C L I, which programs an Arduino from the command line.

That's the end of Breadboards.
