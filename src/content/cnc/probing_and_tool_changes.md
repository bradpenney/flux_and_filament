---
date: "2026-12-22 20:30"
title: "Probing and Tool Changes: Finding Z Again for Every Bit"
description: "Z zero belongs to the bit as it's clamped. Find it with a touch plate and G38.2, and split a two-bit job into one file per bit, probing Z again between them."
heading: "Probing and Tool Changes"
level: Beginner
section: cnc
deck:
  file: /downloads/cnc/probing_and_tool_changes.apkg
  cards: 12
  blurb: "Why Z zero belongs to the bit, touch plates and G38.2, setting Z with G10 L20, and running a multi-bit job on GRBL as one file per bit."
  detail: "10 concept cards and 2 practice problems. They join your *Flux & Filament* deck under *CNC*, in *Machine Control*, beside the cards from any other article you've added."
---

:::about
Builds on [Running a Job](/cnc/running_a_job/) (homing, work zero and GRBL's alarms) and [Router Bits](/cnc/router_bits/) (how a bit sits in the collet). The sender is Universal Gcode Sender (UGS) Platform, talking to a GRBL controller.
:::

A sign takes two bits: a 1/4-inch bit clears the background, then a 1/8-inch bit cuts the fine detail. The first file runs perfectly. After the bit change, the second file cuts every line 1.6 mm deeper than it should, and the detail is ruined.

Nothing in the file was wrong. The work zero for Z was set by touching the first bit to the stock, and the second bit sits a different distance out of the collet. The controller has no way to know: the Z zero it holds is the position of one particular tip, clamped one particular way. That's the idea this article follows. Finding Z quickly and exactly, with a touch plate, makes it cheap to find it again, and finding it again is what a tool change on a hobby machine comes down to.

## Idea One: Z Zero Belongs to the Bit, Not the Stock

Before any probing, it helps to see why X and Y survive a bit change and Z doesn't. Work zero, as [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) explains, is an offset from machine zero. For X and Y, that offset points at the spindle's centre line, and every bit turns on the same centre line, so the X and Y zero stay true whatever bit is clamped.

Z is different. Its zero is set by bringing the bit's tip to the stock, so it records where the tip was. Clamp another bit and its tip is somewhere else: a different length, or the same bit seated a little higher or lower in the collet. [Router Bits](/cnc/router_bits/) gives the DeWalt DWP611's rule of inserting a bit fully then backing it out 1/16 inch (1.6 mm). Do that a little differently with the second bit and the tip moves by as much.

<figure>
  <img src="/images/cnc/probing_and_tool_changes/stickout.svg" alt="Two bits sent to the same Z zero. The first was zeroed on the stock's top and stops there. The second was clamped sticking 1.6 mm further out of the collet; with the old zero it goes 1.6 mm below the stock's top, so every pass cuts 1.6 mm too deep. Only a new probe tells the controller where the new tip is." width="860" loading="lazy">
  <figcaption>The 1.6 mm is a worked example. Any difference in how far the tip sticks out becomes the same error in every depth.</figcaption>
</figure>

So the rule for a bit change is short: keep X and Y, find Z again.

## Idea Two: A Touch Plate Closes a Circuit

Finding Z by eye, by lowering the bit until it just grips a sheet of paper, works but varies from one try to the next. A **touch plate** turns the same job into a measurement. It's a flat metal block of known thickness with a wire to the controller's probe input, plus a second wire ending in a clip that goes on the bit. Lay the plate on the stock and lower the bit onto it: when the tip touches the plate, the circuit closes, and the controller sees the probe input trip.

GRBL's documentation describes the input: the probe pin is held high by a resistor inside the controller, and GRBL reads the probe as triggered when the pin is pulled low. The plate and clip do the pulling when they touch. Before trusting a plate, test it: with the clip on the bit, touch the plate to the clip by hand and watch the sender. GRBL's status report lists triggered inputs after `Pn:`, and `P` there is the probe.

## Idea Three: G38.2 and Setting Z From the Plate

With a working plate, the G-code to use it is a probing move. **`G38.2`** moves toward a target at the current feed rate and stops when the probe trips. GRBL supports all four of the probing variants that the LinuxCNC G-code reference defines. `G38.2` is the one that raises an error if anything goes wrong:

- If the probe is **already triggered** when the move starts, GRBL raises alarm 4 without moving. The clip resting on the plate does this.
- If the move reaches its target **without touching**, GRBL raises alarm 5. The plate wasn't under the bit, or the bit started too high.

Once the bit has touched, the tip sits exactly one plate thickness above the stock. That's the fact the last step uses. **`G10 L20`** sets a work coordinate so that the current position *becomes* a given value; `P1` selects `G54`. So for a 15 mm plate, by hand in the sender's console:

```gcode
G91 G38.2 Z-20 F100   ; move down at most 20 mm, stop on contact
G10 L20 P1 Z15        ; the tip is 15 mm above the stock: call this Z15
G90 G0 Z25            ; back to absolute, lift clear
```

The first line uses `G91`, relative distances, so `Z-20` means at most 20 mm down from wherever the bit starts. After the second line, Z zero is the top of the stock, exactly where the first bit's zero should have been.

<figure>
  <img src="/images/cnc/probing_and_tool_changes/sequence.svg" alt="A Z probe in four steps, with a 15 mm touch plate lying on the stock. 1: the bit moves down at the fast feed until it touches the plate. 2: it backs off a few millimetres. 3: it touches again slowly, and that contact is the reading kept. 4: the tip is 15 mm above the stock, so G10 L20 P1 Z15 makes the current position Z 15, which puts Z zero on the stock's top. A clip on the bit completes the circuit when they touch." width="900" loading="lazy">
  <figcaption>UGS Platform's Z probe, step by step. Its settings ask for the plate's thickness and how far to probe.</figcaption>
</figure>

UGS Platform's probe module does the same thing with buttons, and a little more carefully. Its Z probe touches at a fast feed, backs off, touches again at a slow feed, and sets Z from that second, slow contact. It asks for two numbers: the **plate thickness**, and the **probe distance**, how far down it will search. Both matter:

- **The thickness is the zero.** Measure the plate with calipers instead of trusting a printed number. If the plate is really 15.4 mm and the sender is told 15, Z zero lands 0.4 mm above the stock, and every cut is 0.4 mm shallow.
- **The distance is the safety margin.** Start the bit a few millimetres above the plate and keep the search short. If the plate isn't under the bit, the bit keeps going until the distance runs out, and wood doesn't trip a probe.

## Idea Four: One File per Bit

Z found reliably, the last piece is the job itself. In G-code, a tool change is `M6`, but GRBL doesn't support it: its source code lists tool changes among what it leaves out, and a line with `M6` comes back as error 20, an unsupported command. FreeCAD's GRBL post-processor knows this, and by default writes the tool change as a comment, not as `M6`.

So the dependable way to run a multi-bit job on GRBL is to make each bit its own file. In FreeCAD, the Job's **Order Output By** setting can be set to **Tool**, and its **Split Output** setting writes a separate G-code file for each part of that order, so each file holds one bit's operations. Then, at the machine:

1. Run the first bit's file.
2. Raise Z well clear, and stop the spindle at its own switch.
3. Change the bit. Don't touch X or Y: their zero is still right.
4. Probe Z again with the plate, then remove the clip.
5. Run the second bit's file.

Re-homing between files is fine if it's needed, since homing restores machine zero and the `G54` offset survives it, as [Running a Job](/cnc/running_a_job/) explains. What must never happen is zeroing X and Y again for the second bit: the two files share one origin, and moving it shifts the detail away from the background.

GRBL also supports `G43.1`, a tool length offset that shifts Z for the current tool without changing the work zero. The probe-and-reset routine above reaches the same result with less to keep track of, which is why a sender's probe button is the common hobby route.

## Where You Might Have Seen This

A 3D printer faces the same problem from the other side. Before every print, the Bambu Lab A1 mini measures the height of its build plate at a series of points, because its first layer depends on the nozzle's height to a tenth of a millimetre, as [First Print and Calibration](/printing/first_print/) explains. The CNC router probes for the same reason: the controller knows where the motors are, but only a measurement tells it where the tip is.

## Safety: The Clip Comes Off Before the Spindle Starts

Probing puts a wire on the bit and a hand near it, so the order of steps matters.

:::warning[Probe With the Spindle Off, and Remove the Clip]
Probe only with the spindle switched off at the router, never just stopped by G-code. Keep hands away from the bit while it moves toward the plate. Before starting the next file, take the clip off the bit and the plate off the stock: a clip still attached when the spindle starts will be wound up and thrown.
:::

## Practice

Four questions on touch plates, probing and changing bits.

::::question[1. A Thicker Plate]{collapsed}
A touch plate measures 19.05 mm with calipers. After a `G38.2` touch, what `G10 L20` line puts Z zero on the top of the stock in `G54`?

:::tip[Solution]{collapsed}
`G10 L20 P1 Z19.05`. At contact the tip is one plate thickness above the stock, so calling the current position Z 19.05 makes the stock's top Z 0. `P1` selects `G54`.
:::
::::

::::question[2. The Wrong Thickness]{collapsed}
The sender is set to a plate thickness of 12 mm, but the plate is really 12.7 mm. A pocket is meant to be 5 mm deep. How deep does it come out?

:::tip[Solution]{collapsed}
At contact the tip is really 12.7 mm above the stock, but the sender calls that position Z 12. So Z 0 is 0.7 mm *above* the stock's top, and a move to Z −5 goes only 4.3 mm into the wood. The pocket comes out **4.3 mm** deep: telling the sender a thinner plate than the real one makes every cut shallow by the difference.
:::
::::

::::question[3. Alarm Before It Moves]{collapsed}
You click the Z probe button, and GRBL raises alarm 4 without the bit moving at all. What's the likely cause?

:::tip[Solution]{collapsed}
The probe was **already triggered** when the cycle started. GRBL checks the input first, and `G38.2` refuses to start if it's tripped. Usually the bit is already resting on the plate, or the clip is touching the plate. Lift the bit a few millimetres clear and try again.
:::
::::

::::question[4. Which Zeros After a Bit Change?]{collapsed}
After the first bit's file finishes, you change bits. Which of X, Y and Z zero do you set again, and why?

:::tip[Solution]{collapsed}
**Only Z.** Every bit turns on the spindle's centre line, so the X and Y zero still point at the same place on the stock. The new bit's tip is at a different height, so Z is probed again. Zeroing X and Y again would move the second file's origin away from the first's.
:::
::::

## Quick Recap

:::recap
- **Z zero belongs to the bit**
  It records where one tip was, clamped one way. X and Y follow the spindle's centre line, so they survive a bit change.
- **Touch plate**
  A plate of known thickness and a clip on the bit. Touching closes the circuit and trips GRBL's probe input; test it by touching plate to clip and watching for `Pn:P`.
- **G38.2 and G10 L20**
  `G38.2` moves until the probe trips (alarm 4 if already tripped, alarm 5 if it never touches). `G10 L20 P1 Z` *plate thickness* then makes the stock's top Z 0.
- **The two settings**
  Plate thickness, measured with calipers, is the zero; probe distance, kept short, is the safety margin.
- **Tool changes**
  GRBL doesn't support `M6`. Split the job into one file per bit (FreeCAD: Order Output By Tool, Split Output), keep X and Y, and probe Z again between files.
:::

::flashcards

## What's Next

With Z found again for every bit, the machine's accuracy rests on its settings. **[Calibration](/cnc/calibration/)** sets the steps per millimetre that turn every coordinate into a true distance, and the speed and travel limits that keep the machine safe.

## Further Reading

**Official Documentation**

- [GRBL v1.1 Commands](https://github.com/gnea/grbl/wiki/Grbl-v1.1-Commands) — the G-codes GRBL supports, including `G38.2`, `G10 L20` and `G43.1`
- [GRBL v1.1 Interface](https://github.com/gnea/grbl/wiki/Grbl-v1.1-Interface) — the alarm codes for a failed probe, error 20, and the `Pn:` pin report
- [LinuxCNC G-code reference](https://linuxcnc.org/docs/html/gcode/g-code.html) — `G38.2` to `G38.5` and `G10 L20` defined in full

**Related Articles**

- [Running a Job](/cnc/running_a_job/) — homing, work zero and GRBL's states
- [Router Bits](/cnc/router_bits/) — how a bit sits in the DWP611's collet
- [CAM Basics](/cnc/cam_basics/) — the FreeCAD Job and its Tool Controllers
- [A First Project](/cnc/first_project/) — a two-bit job run file by file, with Z probed for each
- [First Print and Calibration](/printing/first_print/) — a 3D printer measuring its plate before every print
