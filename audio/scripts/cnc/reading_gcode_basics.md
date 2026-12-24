---
title: "Reading G-code: What Those Lines Actually Mean"
source: src/content/cnc/reading_gcode_basics.md
---

Flux and Filament. C N C, Reading G-code. Article one: Reading G-code. What Those Lines Actually Mean.

[pause 1]

G-code is the plain-text language a C N C controller reads: one instruction per line, telling the machine where to move, how fast, and when to run the spindle. Most of it isn't written by hand. A CAM program, computer-aided manufacturing, works out the cutting paths for a part, and its post-processor, the last step, writes those paths out as G-code, in the dialect a particular controller understands. Open a file straight out of one, and it looks like noise: thousands of lines of letters and numbers, with at most a few comments.

G-code's vocabulary is small, a lot smaller than a file suggests. What makes a real file feel unreadable is volume: a single curved cut gets flattened into hundreds of nearly identical lines. Once you can see past that, a two thousand line file reads as a flat list of "go here, then here, then here."

By the end of this article, you'll be able to open a generated file, and tell what it's doing without reading every line.

## A line is just a set of words.

Every line of G-code is built from words, each a letter followed by a number. Anything after a semicolon, or between parentheses, is a comment: the controller skips it, and G R B L accepts both styles. Here are seven lines from a real toolpath, read one at a time. They assume work zero is at a top corner of the stock.

G twenty-one: every number is in millimetres. G twenty switches to inches. G R B L starts in millimetres, but a file should say which it means: the same Z minus five is five millimetres in one mode, and five inches in the other.

G ninety: absolute positioning, so every coordinate is measured from work zero, not from wherever the machine last was.

G fifty-four: use the work coordinate system you set.

G zero, X zero, Y zero: a rapid move, at the machine's top speed, with nothing being cut. This one returns to work zero in X and Y.

G one, Z minus five, F three hundred: a straight move at a set feed rate, the speed the bit moves through material, so this is an actual cut. It plunges straight down to Z minus five, at three hundred millimetres a minute.

G one, X fifty, F eight hundred: still G one; the only thing that changed is a new feed rate. The move cuts a straight line out to X fifty.

And M five: stop the spindle.

A definition. A modal command stays in effect on every line after it, until it's explicitly changed. The feed rate of three hundred stays active until something sets a new one, which is what happens on the next line. The controller is keeping state: what a line does depends on the lines before it, the idea behind a finite state machine.

So a line without an F doesn't mean "no feed rate"; it means "whatever feed rate was set most recently." The same holds for the motion mode, whichever of G zero, one, two, or three was last; the units; and the active work coordinate system.

## The small vocabulary behind almost everything.

G zero and G one: movement. Every cut is movement. G zero rapids between cuts, with no cutting; G one feeds in a straight line while cutting. G R B L moves a rapid in a straight line too, but not every controller does: some move each axis at its own top speed, so the path can bend. The tell: a G one paired with a small Z move is almost always a plunge into the material.

G two and G three: arcs. Curves aren't always flattened into tiny straight segments. G two, clockwise, and G three, counterclockwise, can cut a true arc in one line. The tell: look for an I and J pair alongside the endpoint. That's the arc's centre, relative to the start point. I and J are X and Y offsets because the active plane is X Y, set by G seventeen, which G R B L starts in; G eighteen and G nineteen select the other two planes.

G fifty-four through G fifty-nine: work offsets. These select which work zero is active, as Axes and Coordinate Systems covers. The tell: it usually appears once, near the top of a file, right after G ninety.

And M three and M five: spindle on and off. These bracket the cutting. M three, S eighteen thousand, starts the spindle at eighteen thousand R P M; M five stops it. The tell: M three near the top, M five at the very bottom: the skeleton of a job.

## Why a generated file looks like a wall of numbers.

A CAM program doesn't write G-code the way a person would. Ask it to cut a rounded pocket, and it may flatten that curve into hundreds of straight-line segments, each one a separate G one line, moving the tool a fraction of a millimetre.

An excerpt from a generated pocket reads: G one, X twelve point four oh oh, Y eight point two two one. Then X twelve point four one two, Y eight point two oh four. Then X twelve point four three one, Y eight point one eight three. And so on.

None of these lines has an F: the feed rate was set once, several lines earlier, and every line here inherits it. The coordinates barely change from line to line, because that's how a smooth curve gets approximated: many small straight steps, standing in for one continuous arc.

This is the "volume, not complexity" problem. Individually, every one of these lines is trivial. There are just a lot of them.

## Reading without getting lost.

You don't read a generated file top to bottom, like prose. Instead:

One: scan for M codes first. They're rare, and structural. M three and M five, spindle on and off, and M two or M thirty, end of program, mark the skeleton of the whole job. An M six tool change, or a G four pause, a dwell, in the middle splits it into stages.

Two: treat a run of G one lines as one continuous cut, not as individual moves to inspect one by one. If the coordinates change by fractions of a millimetre, it's a curve being approximated.

And three: watch for a new F or S value. That's where the feed rate or spindle speed changes; everything between changes is more of the same.

That's the shape of nearly every job. M three turns the spindle on at a safe height. A G zero rapid moves to the start point, never through material. A G one plunges into the stock, a long run of G one lines does the actual cut, then the bit retracts, and a rapid moves to the next area, where the pattern repeats. M five turns the spindle off at the end. Once you can spot that shape, the thousands of lines in between are the details of a cut you already understand.

## Safety: read before you run.

A file goes from your computer to the machine through a sender: a program that streams it to the controller line by line, and shows what's happening. This site uses Universal G-code Sender.

Preview before you cut. Preview every new G-code file in your sender's visualizer before running it on the machine. A mis-set work zero, or a rapid move that passes through material because Z wasn't lifted first, can snap a bit, or gouge the spoilboard, the sacrificial board on the machine's bed. It happens in the first few seconds, at full rapid speed.

Before the first real cut of a new file, run it once in the air. Set work zero as usual, then set Z zero again a safe height above the stock, twenty-five millimetres or so, with the spindle off, and run the file. The whole job traces itself out above the material, so a wrong move shows up as a wrong move, and not as a broken bit. Set Z zero back on the surface before cutting.

Know your stops too. Feed hold pauses the motion, and can be resumed. The emergency stop, a large button that cuts power to the motors and spindle, is for when something is going wrong faster than a pause can help. Know where yours is before you press start.

And stay near the feed hold on a first run. The first time you run a file you didn't write yourself, keep a hand near the feed-hold or stop control, and watch the first several moves closely. If the machine heads somewhere you don't expect, stop it. A wrong work offset is cheap to fix before the bit reaches the stock.

## Practice.

Four quick questions. Try each one before the answer.

Question one. A line reads G one, X twenty, Y ten, with no F anywhere on the line. What feed rate does the machine actually use, and why?

[pause 4]

Whatever feed rate was most recently set by an earlier F word. Feed rate is modal: it persists across lines until a new F value appears, so a line without one isn't running "no feed rate"; it's running the last one that was specified.

Question two. One toolpath is a single straight cut; the other is a curved pocket. Why does the curved one produce vastly more lines of G-code?

[pause 4]

A straight cut is genuinely one motion, and one G one line covers it. A curve, unless the post-processor emits true G two or G three arcs, has to be approximated as a series of very short straight-line segments, each one its own G one line. The line count reflects how the shape was approximated, not how long the cut takes: that depends on the length of the path, and the feed rate.

Question three. A file has M three, S eighteen thousand, near the top, and M five at the very bottom, with a large block of G one lines in between. Without reading every line, what do you already know about this file?

[pause 5]

The spindle spins up to eighteen thousand R P M before any cutting starts, and stops at the very end, with the bulk of the cutting in between. What the skeleton alone can't tell you is whether the middle holds an M six tool change, a G four pause, or a second M five and M three pair; a quick search of the file for those codes settles it.

Question four. Explain why a job typically uses G zero to rapid to X zero, Y zero at the very start, but never uses G zero to plunge into the material for an actual cut.

[pause 5]

G zero is a rapid move at the machine's top speed, with no regard for cutting forces, because it assumes the tool isn't touching material. That's fine above the stock, moving to a starting position. Plunging into material at rapid speed ignores the chip load, the thickness of material each cutting edge takes per revolution, and can snap the bit, or stall the spindle. Any move that removes material has to be a G one, or an arc, at a set feed rate, never a G zero.

## Quick recap.

G words are motion and setup: G zero rapid, G one feed, G two and three arcs, and G fifty-four, the work offset.

M words are the machine's on and off state: M three and M five for the spindle, M two or M thirty for the end of the program.

Modal state: a value, such as the feed rate, motion mode, units, or work offset, stays active until a line explicitly changes it. A line that doesn't mention it isn't turning it off.

And read the skeleton first. Scan the M codes for structure, then treat long runs of G one as one continuous cut, rather than individual lines.

[pause 1]

Each line here leaned on things the controller remembered from earlier ones: the units, absolute distances, the work offset. Next comes G-code Arcs, Modes and Offsets: What the Machine Remembers.

That's the end of Reading G-code.
