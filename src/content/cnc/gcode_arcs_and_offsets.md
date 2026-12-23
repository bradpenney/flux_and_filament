---
date: "2026-12-24 04:00"
title: "G-code Arcs, Modes and Offsets: What the Machine Remembers"
description: "How a G2 or G3 arc is defined and why GRBL rejects a bad one, the modes a controller carries between lines, and the offsets that set where zero is."
heading: "Arcs, Modes and Offsets"
level: Intermediate
section: cnc
deck:
  file: /downloads/cnc/gcode_arcs_and_offsets.apkg
  cards: 12
  blurb: "How a G2 or G3 arc is defined and checked, the modes a controller keeps, and the offsets that set zero."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *CNC*, in *Reading G-code*, beside the cards from any other article you've added."
---

:::about
The second article in **Reading G-code**, after [Reading G-code](/cnc/reading_gcode_basics/), which introduces `G2`, `G3`, `G90` and `G54` in a line each. It uses work zero from [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) and `G10 L20` from [Probing and Tool Changes](/cnc/probing_and_tool_changes/). The facts come from GRBL v1.1's wiki and source code and from the LinuxCNC G-code reference, which GRBL follows.
:::

Most of a G-code file is coordinates, and a coordinate on its own means nothing. `X10` could be 10 mm from work zero, 10 mm further along from where the bit is now, or 10 inches. What it means depends on things the controller remembers from earlier lines: the modes it's in, and the offsets that say where zero is. Arcs add one more thing to remember, a centre that has to agree with both ends.

Three ideas cover it:

1. **An arc is two ends and a centre.** `G2` and `G3` give the end point and the centre's offset from the start; the controller checks that both ends lie on the same circle.
2. **Modes persist.** Units, absolute or incremental distances, the plane: each stays set until something changes it, and `$G` shows them all.
3. **Offsets stack.** The work position is the machine position minus the work offset, minus any `G92` offset, minus any tool length offset. `$#` shows them all.

## Idea One: An Arc Is Two Ends and a Centre

`G2` cuts a clockwise arc and `G3` a counterclockwise one, at the current feed rate, and the direction is as seen from the positive end of the axis the arc turns around. In the usual XY plane (`G17`), that's looking down from above.

The common way to write one is **centre format**: the end point, plus `I` and `J`, the X and Y distances from the **start** to the centre. (GRBL's arc mode `G91.1`, its only one, makes `I` and `J` relative to the start; LinuxCNC calls this the default.) Here's a semicircle:

```gcode title="A semicircle, centre format"
G0 X0 Y0
G2 X20 Y0 I10 J0 F600   ; (1)
```

1. End at X20 Y0. The centre is the start plus I10 J0, so it's at X10 Y0, 10 mm from each end. Clockwise from the left end runs over the top, through X10 Y10.

<figure>
  <img src="/images/cnc/gcode_arcs_and_offsets/arc.svg" alt="Two plots on X and Y axes. On the left, an arc from a start at 0, 0 to an end at 20, 0 with I10 J0: an amber arrow from the start to the centre at 10, 0, and a clockwise semicircle over the top through 10, 10; both radii are 10 millimetres. On the right, the same line typed with I9: the centre moves to 9, 0, the start is 9 millimetres from it and the end 11, shown as two dashed circles that don't meet; GRBL refuses this arc with error 33." width="900" loading="lazy">
  <figcaption>The centre has to be the same distance from both ends. Get I wrong by a millimetre and the arc doesn't exist.</figcaption>
</figure>

Centre format says the same circle twice: the centre fixes a radius to the start, and another to the end. They have to agree. GRBL's source rejects the line with error 33, "Motion command target is invalid", if the two radii differ by more than **0.5 mm**, or by more than **both** 0.005 mm and 0.1% of the radius. That tolerance exists for rounding, which is why LinuxCNC's reference asks for at least three decimal places in millimetres and four in inches.

The other way to write an arc is **radius format**: the end point and `R`, the radius. A positive `R` means an arc of less than 180°, a negative one more. LinuxCNC's reference warns against it for arcs near 180° or 360°, because a small change in the end point moves the centre a long way: a 1% error in the end of a semicircle moved its midpoint by 7%. A full circle can't be written in radius format at all, since its end is its start. In centre format it's the end point equal to the start; LinuxCNC also accepts a full circle with the end point left out, but GRBL wants at least one end-point word in the plane (its error 32).

Add a `Z` word to an arc and Z moves while the arc turns, cutting a **helix**. That's how the helical [ramp entry](/cnc/cam_basics/#idea-five-keep-the-part-where-it-is) from CAM Basics gets into wood.

## Idea Two: Modes Persist

A **mode** is a setting that stays in force for every following line until another word of the same kind replaces it. GRBL groups them into **modal groups**, and only one member of a group can be active at once. Its `$G` command prints the active set. The example from GRBL's wiki:

```text title="$G, from GRBL's wiki"
[GC:G0 G54 G17 G21 G90 G94 M0 M5 M9 T0 S0.0 F500.0]
```

The power-up defaults, from the same page, are `G0` motion, the `G54` work coordinates, the XY plane (`G17`), millimetres (`G21`), absolute distances (`G90`), feed per minute (`G94`), the spindle off (`M5`) and coolant off (`M9`). Three of these groups change the meaning of every coordinate:

- **`G20` / `G21`** — inches or millimetres. A file written in inches that doesn't say `G20` runs as millimetres, every move 25.4 times too short.
- **`G90` / `G91`** — absolute or incremental. Under `G90`, `X10` is a position; under `G91`, it's a distance from wherever the bit is.
- **`G17` / `G18` / `G19`** — which plane arcs lie in, and so whether `I` and `J` or another pair locate the centre.

<figure>
  <img src="/images/cnc/gcode_arcs_and_offsets/modes.svg" alt="Two number lines from X0 to X50 with the bit at X30. Under G90, absolute mode, G1 X10 moves the bit to X10, 20 millimetres to the left. Under G91, incremental mode, the same line moves it 10 millimetres to the right, to X40." width="900" loading="lazy">
  <figcaption>The line is the same. The mode left over from earlier decides where it goes.</figcaption>
</figure>

Modes outlive the file that set them. The probing routine in [Probing and Tool Changes](/cnc/probing_and_tool_changes/#idea-three-g382-and-setting-z-from-the-plate) uses `G91 G38.2 Z-20` so that its move is "at most 20 mm down from here", and if nothing sets `G90` afterwards, the controller stays incremental. A file that sets its own modes at the top, as CAM output does, puts things right; a line typed by hand into the console doesn't. LinuxCNC's reference recommends the same habit for every file: state the units and the plane in its first lines, and don't rely on what came before.

## Idea Three: Offsets Stack

The controller knows the bit's position in **machine coordinates**, measured from the home position. Every coordinate in a file is a **work position**, and GRBL's source states how one becomes the other:

> work position = machine position − work offset − G92 offset − tool length offset

The **work offset** is the active one of `G54` to `G59`, set as [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) describes. The **tool length offset** is `G43.1`, from [Probing and Tool Changes](/cnc/probing_and_tool_changes/#idea-four-one-file-per-bit). The **G92 offset** is the odd one out.

### Two Ways to Set a Work Offset

`G10` writes a work offset from G-code, and its `L` word says how:

- **`G10 L2 P1 X100`** — set `G54`'s X origin to machine X 100, directly. The value is a machine coordinate, and the bit doesn't have to be anywhere in particular.
- **`G10 L20 P1 X0`** — set `G54`'s X origin so that wherever the bit is now **becomes** work X 0. This is the "zero here" a touch plate or a button wants.

`P1` to `P6` choose `G54` to `G59`. Neither switches to that system; `G55` and the rest still have to be selected. GRBL stores the six work offsets in its permanent memory, so they survive a reset and a power-off.

### G92: An Offset on Top of the Offsets

`G92 X0` also makes the current position read X 0, but it doesn't touch `G54`. It adds a separate offset that shifts **every** coordinate system at once, `G54` to `G59` alike:

<figure>
  <img src="/images/cnc/gcode_arcs_and_offsets/offsets.svg" alt="Two bars measuring the bit's X position from machine zero to machine X 150. Before: a G54 offset of 100, then work X of 50, so work X reads 50. After G92 X0 at the same spot: the G54 offset of 100 plus a G92 offset of 50 fill the whole distance, so work X reads 0 although the G54 offset never changed. The formula from GRBL's source: work position equals machine position minus the G54 offset, minus G92, minus the tool length offset." width="900" loading="lazy">
  <figcaption>G92 zeroes the reading without changing G54. Illustrative numbers.</figcaption>
</figure>

That makes it easy to lose track of. GRBL's wiki lists `G92` among the parameters it does **not** keep: a reset or power cycle clears it, along with the `G43.1` tool length offset and the last probe result. LinuxCNC does the opposite and keeps a `G92` offset for the next program. Either way, a `G92` you forgot about moves every cut. `G92.1` clears it. For setting work zero, `G10 L20` does the same job in a way that stays put and shows up where you expect it.

### Seeing Them All

GRBL's `$#` command prints every stored offset, in machine coordinates. The example from its wiki:

```text title="$# from GRBL's wiki"
[G54:4.000,0.000,0.000]
[G55:4.000,6.000,7.000]
[G56:0.000,0.000,0.000]
[G57:0.000,0.000,0.000]
[G58:0.000,0.000,0.000]
[G59:0.000,0.000,0.000]
[G28:1.000,2.000,0.000]
[G30:4.000,6.000,0.000]
[G92:0.000,0.000,0.000]
[TLO:0.000]
[PRB:0.000,0.000,0.000:0]
```

A non-zero `G92` line or `TLO` explains a work position that doesn't add up. `PRB` is the last probe's position, and its `:0` says the probe didn't succeed. Know before running it that `$RST=#` erases every stored work offset and the `G28` and `G30` positions at once.

## Where You Might Have Seen This

Type `$G` or `$#` into a sender's console, such as Universal Gcode Sender's, and the bracketed lines above are the reply. The same three ideas run a 3D printer: a printer's G-code uses `G90` and `G91` the same way, and a slicer's file sets the modes it needs in its first lines, as [Slicing](/printing/slicing/) shows.

## Safety: Know the State Before You Move

Every surprise in this article is a coordinate that means something different from what you expected, and on a router that can end with a bit driven into a clamp or the spoilboard. Before running a file or typing a move, check the state: `$G` for the modes, `$#` for the offsets, and the work position against the bit's real position. A file that begins with `G21 G90 G17` and selects its work coordinates protects itself; a move typed by hand gets no such protection, so read the line twice before pressing Enter.

## Practice

Four questions on arcs, modes and offsets.

::::question[1. Finding the Centre]{collapsed}
The bit is at X5 Y5. What does `G2 X15 Y15 I10 J0` cut, and what would `G3` with the same words cut instead?

:::tip[Solution]{collapsed}
The centre is the start plus (I, J): **X15 Y5**. The start is 10 mm straight left of it and the end 10 mm straight above, so the radii agree and the arc is valid. Clockwise from the left of the centre goes up and over to the top: a **quarter circle**. `G3` runs counterclockwise from the same start, down and round through the bottom and right side to the same end: **three quarters** of the circle.
:::
::::

::::question[2. A Rounding Slip]{collapsed}
An arc of radius 10 mm ends at X20.3 when it should end at X20, with the centre unchanged. Does GRBL accept it?

:::tip[Solution]{collapsed}
The end's radius is 10.3 mm against 10 mm at the start, a difference of **0.3 mm**. That's under 0.5 mm, but over 0.005 mm **and** over 0.1% of the radius (0.01 mm), so GRBL **rejects it** with error 33.
:::
::::

::::question[3. After the Probe]{collapsed}
After probing Z with `G91 G38.2 Z-20 F100` and `G10 L20 P1 Z15`, you type `G0 Z5` to lift the bit 5 mm above the stock. What happens?

:::tip[Solution]{collapsed}
The probe left the controller in **`G91`**, incremental, so `G0 Z5` moves the bit **up 5 mm from where it is**, to work Z 20, not to Z 5. Here that's harmless, but `G0 Z-5` would plunge. Send `G90` first, or check `$G`.
:::
::::

::::question[4. The Zero That Moved]{collapsed}
Yesterday you zeroed X with `G92 X0`, then reset the controller before today's job. Today the job starts 50 mm from where you set zero. What happened, and what should you use instead?

:::tip[Solution]{collapsed}
GRBL **doesn't keep `G92`** through a reset, so yesterday's zero vanished and the job ran from the `G54` offset alone, which was 50 mm away. Set work zero with **`G10 L20 P1 X0`** (or your sender's zero button, if it writes the work offset), which GRBL stores permanently.
:::
::::

## Quick Recap

:::recap
- **G2 / G3**
  Clockwise / counterclockwise, seen from the positive end of the arc's axis. In `G17`, from above.
- **Centre format**
  End point plus I and J, the offset from the start to the centre. Preferred.
- **Error 33**
  Start and end radii differ by over 0.5 mm, or over both 0.005 mm and 0.1% of the radius.
- **Radius format**
  `R` positive under 180°, negative over. Poor near 180° and 360°; never a full circle.
- **Modes**
  Persist until replaced. Power-up: G0, G54, G17, G21, G90, G94, spindle and coolant off. `$G` shows them.
- **Offsets**
  Work = machine − G54…G59 − G92 − tool length. `$#` shows them.
- **G10 L2 vs L20**
  L2 sets the offset to a machine coordinate; L20 makes the current position a given work value.
- **G92**
  Shifts every system at once; GRBL clears it at reset. `G92.1` clears it too. Prefer `G10 L20`.
:::

::flashcards

## What's Next

The `F` and `S` words in a file decide how the bit meets the wood. **[Router Bits](/cnc/router_bits/)** comes first: which bit to choose for a cut, before working out how fast to run it.

## Further Reading

**Official Documentation**

- [GRBL v1.1 Commands](https://github.com/gnea/grbl/wiki/Grbl-v1.1-Commands) — `$G`, `$#`, the modal groups and their defaults, and what survives a reset
- [GRBL: Supported G-codes](https://github.com/gnea/grbl#readme) — the list of G-codes GRBL v1.1 understands
- [LinuxCNC G-code Reference](https://linuxcnc.org/docs/html/gcode/g-code.html) — `G2`/`G3` in both formats, `G10 L2` and `L20`, and `G92`

**Source**

- [GRBL gcode.c](https://github.com/gnea/grbl/blob/master/grbl/gcode.c) — the arc radius check and the work position formula, in the parser itself

**Related Articles**

- [Reading G-code](/cnc/reading_gcode_basics/) — words, lines and the small vocabulary
- [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) — machine zero, work zero and `G54`
- [Probing and Tool Changes](/cnc/probing_and_tool_changes/) — `G38.2`, `G10 L20` and `G43.1`
