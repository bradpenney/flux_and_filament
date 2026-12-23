---
date: "2026-12-22 19:30"
title: "Running a Job: From Loaded File to Finished Cut in UGS"
description: "GRBL is always in one state, and every control in Universal Gcode Sender moves it to another. Home, zero, check, run, pause and stop without losing position."
heading: "Running a Job"
level: Beginner
section: cnc
deck:
  file: /downloads/cnc/running_a_job.apkg
  cards: 13
  blurb: "GRBL's states and the sender controls that move between them: homing and zeroing, check mode and Outline, feed hold and resume, soft reset and alarms, overrides, and starting partway through a file."
  detail: "12 concept cards and 1 practice problem. They join your *Flux & Filament* deck under *CNC*, in *Machine Control*, beside the cards from any other article you've added."
---

:::about
Uses [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) for homing and work zero, and [Reading G-code](/cnc/reading_gcode_basics/) for previewing a file. The sender is Universal Gcode Sender (UGS) Platform, talking to a GRBL controller.
:::

Switch on a GRBL machine with homing enabled and it refuses to move. The sender shows **Alarm**, and every jog is ignored. Nothing is broken: GRBL's documentation says it powers up in the alarm state "because it does not know its position", and it won't move until it does.

That small refusal is the key to the whole run. GRBL, the open-source firmware that runs the controller, is always in exactly one **state**, and every control in the sender moves it from one to another. Some of those moves keep the machine's knowledge of where it is; a few throw it away. This article walks a job from start to finish through those states (homing, zeroing, checking, running, pausing, stopping), and at each one answers the same question: does the machine still know where it is?

## Idea One: The Controller Is Always in One State

UGS Platform is the current version of Universal Gcode Sender, a free program that runs on Linux, Windows and macOS. To connect, choose `GRBL` as the firmware, pick the serial port the controller appears on when plugged in by USB (Universal Serial Bus), and set the speed to 115,200 baud, the rate GRBL has used since version 0.9. Once connected, the sender's digital read-out shows the controller's state alongside the coordinates.

<figure>
  <img src="/images/cnc/running_a_job/states.svg" alt="GRBL's states. With homing enabled it powers up in Alarm. $H homes it into Idle; $X unlocks into Idle without homing, position not trusted. From Idle: starting a file goes to Run and the file ending returns to Idle; jogging goes to Jog and back; $C enters Check mode and $C again leaves it. From Run, ! feed hold goes to Hold, where motion stops but the spindle keeps turning, and ~ resumes. A hard limit, or a reset while moving, drops the machine into Alarm, and it has to be homed again." width="860" loading="lazy">
  <figcaption>The six states a job passes through. Red arrows are the ones that lose the machine's position.</figcaption>
</figure>

The commands on the arrows are GRBL's own. The sender's buttons send them, but they can also be typed in its console, and seeing them makes the buttons less mysterious:

- **`$H`** homes the machine. **`$X`** unlocks an alarm without homing.
- **`!`** is feed hold and **`~`** resumes. These two are real-time commands: GRBL acts on them the instant they arrive, even in the middle of a running file.
- **`$C`** toggles check mode, a dry run with no motion.
- **Ctrl-X** is a soft reset, which halts everything immediately.

## Idea Two: Home, Then Zero

The first move out of Alarm decides whether coordinates mean anything, so it comes before anything else. **Home** (`$H`) drives each axis to its limit switch and sets machine zero, as [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) explains. The controller moves to Idle, and now it knows where it is.

**Unlock** (`$X`) also leaves Alarm, without homing. GRBL's documentation is blunt about it: it "should only be used in emergency situations. The position has likely been lost." Unlocking is for jogging an axis off a limit switch it's sitting on; a job run after an unlock is measured from a guess.

With the machine homed, jog the bit to the stock and set work zero: UGS's **Reset zero** action zeroes the current work coordinates (`G54`) at the bit's position, or each axis can be zeroed on its own from the read-out. The order never changes: machine zero first, work zero second.

## Idea Three: Check the File Without Cutting

With both zeros set, load the file. Before the spindle turns, three checks catch most problems, each a little closer to a real cut.

**Look at it.** The visualizer draws the toolpath and shows the machine's position as a yellow cone. [Reading G-code](/cnc/reading_gcode_basics/) covers what to look for: the job where it belongs on the stock, and no rapid moves through material.

**Let GRBL read every line.** Type `$C` in the console to enter check mode, then send the file. GRBL parses every line exactly as it would for a real run, but it doesn't move any axis, ignores pauses, and keeps the spindle off. A line GRBL can't accept, such as a code the post-processor shouldn't have written, comes back as an error now, instead of halting a real cut halfway. Send `$C` again to leave check mode; GRBL soft-resets as it leaves, which is harmless while the machine is standing still.

**Trace the outline.** UGS's **Outline** action moves the machine around the edge of the loaded job in X and Y only, at whatever Z height the bit is at. It shows whether the job fits on the stock and clears the clamps. Raise Z above the clamps before you use it: Outline doesn't lift the bit for you.

Then, for a new file, the air run from [Reading G-code](/cnc/reading_gcode_basics/): the whole job traced above the stock with the spindle off.

## Idea Four: Run, Hold and Reset

The checks done, starting the file puts GRBL in **Run**. Two controls matter while it runs, and they do very different things to the machine's position.

**Feed hold** (`!`) decelerates the axes to a stop and suspends the job in the **Hold** state. Because the axes slow down rather than stop dead, no steps are lost, and **resume** (`~`) carries on from exactly where it paused. One thing surprises people: GRBL's documentation states that "a feed hold does not disable the spindle or coolant. Only motion." The bit keeps spinning in the cut. GRBL can also stop the spindle while held, through its spindle stop override, and when the job resumes it restarts the spindle and waits (4 seconds by default) for it to reach speed before moving.

**Soft reset** (Ctrl-X, often a Stop button in the sender) halts everything at once. If the machine was standing still, its position is kept. If it was moving, the axes stop instantly instead of slowing down, the motors can skip steps, and GRBL raises an alarm because the position "may be lost from the motion halt". The same happens if an axis hits a limit switch mid-job, a **hard limit**. Either way the controller is back in Alarm, and the only trustworthy way out is to home again.

The rule that follows: **hold to pause, reset to abort**. A feed hold keeps the job and the position; a reset during motion throws both away. The [emergency stop](/cnc/reading_gcode_basics/#safety-read-before-you-run) is for when neither is fast enough.

While a job runs, UGS's overrides (Window → Overrides) scale the feed rate live. A cut that's making dust can be sped up, and one that's chattering slowed down, without regenerating the file. That's [Feeds and Speeds](/cnc/feeds_and_speeds/) tuned by ear.

## Idea Five: Finishing, and Starting Again Partway

A file that runs to its end reaches `M5` and `M30` and returns to Idle with the spindle stopped. UGS's **Return to zero** action then brings the bit back over work zero, lifting Z to a safe height first if it's low, which is a useful last check that work zero hasn't moved.

Sometimes a job has to restart in the middle, after a broken bit or a reset, from a line partway through the file. UGS's editor can do that with **Run From...** on a selected line. It's also where [modal state](/cnc/reading_gcode_basics/#a-line-is-just-a-set-of-words) bites. The lines before the one you start from set the units, the work offset, the spindle speed and `M3`, and the feed rate, and none of them will have run. Before starting from a line, check that those are in effect, and that the spindle is turning before any cutting move. And after a reset during motion, home again first: GRBL keeps the `G54` offset in permanent memory, so once machine zero is found again, the old work zero still points at the same spot on the stock.

## Where You Might Have Seen This

A car at a red light is in a feed hold: stopped, engine running, ready to pull away from exactly where it is. A soft reset during motion is closer to a skid: the car stops, but not where the driver chose, and the first job afterwards is working out where it ended up.

## Safety: Held Is Not Safe

The Hold state looks safe and isn't, and that's the habit this article most needs to build.

:::danger[A Held Machine Still Has a Spinning Bit]
Feed hold stops the axes, not the spindle. Before reaching toward the bit to clear chips or check a cut, stop the spindle and wait for it to stop turning, or end the job. A stopped gantry with a bit still turning at 16,000 RPM is the most dangerous moment of a run, because it looks finished.
:::

## Practice

::::question[1. The Machine Won't Jog]{collapsed}
You power on, connect UGS, and the jog buttons do nothing. The read-out says Alarm. What's going on, and what do you do?

:::tip[Solution]{collapsed}
With homing enabled, GRBL powers up in Alarm because it doesn't know its position, and it refuses motion until it does. **Home** the machine (`$H`). Don't reach for `$X` unlock: it leaves Alarm without establishing machine zero, so everything afterwards is measured from wherever the machine happened to power on.
:::
::::

::::question[2. Chips Packing the Slot]{collapsed}
Halfway through a pocket, chips are packing around the bit and you want to clear them. Feed hold or soft reset? And is the machine safe to reach into once it stops?

:::tip[Solution]{collapsed}
**Feed hold.** It decelerates the axes to a stop without losing steps, so the job can resume exactly where it paused with `~`. A soft reset while moving would lose the position and put the machine in Alarm.

It isn't safe to reach in yet: a feed hold stops motion, not the spindle. Stop the spindle (GRBL's spindle stop override works while held) and wait for the bit to stop turning before clearing chips. On resume, GRBL restarts the spindle and waits for it before moving.
:::
::::

::::question[3. After the Red Button]{collapsed}
A soft reset stopped the machine mid-cut. The read-out shows Alarm. Do you need to set work zero again, as well as home?

:::tip[Solution]{collapsed}
Home, yes: the axes stopped instantly while moving, so steps may have been lost, and only homing re-establishes machine zero. Work zero, usually not: GRBL stores the `G54` offset in permanent memory, measured from machine zero, so once homing finds machine zero again, `G54` points back at the same spot on the stock. Check it with Return to zero before restarting, in case the stock itself moved.
:::
::::

::::question[4. Starting From Line 2,000]{collapsed}
A bit broke at line 2,000 of a 6,000-line file. You fit a new bit, home, re-zero Z, and use Run From... on line 2,000. The machine moves to the cut, but the bit isn't turning. Why, and how do you prevent it?

:::tip[Solution]{collapsed}
The spindle start, `M3` with its `S` speed, was near the top of the file, long before line 2,000, so it never ran. The same goes for every other modal setting set before that line: units, `G90`, `G54`, the feed rate. Before starting partway, make sure they're in effect: start the spindle and set the modes (by hand in the console, or with a short header in front of the resumed section), and watch the first moves with a hand on feed hold.
:::
::::

## Quick Recap

:::recap
- **States**
  GRBL is always in one: Alarm, Idle, Jog, Check, Run or Hold. Each sender control moves it between them.
- **Home, then zero**
  Alarm on power-up means "position unknown". `$H` fixes that; `$X` only hides it. Then set work zero.
- **Check without cutting**
  Look in the visualizer, let `$C` parse every line with no motion, trace the Outline with Z raised, then air-run.
- **Hold to pause, reset to abort**
  `!` stops motion and keeps position, spindle still turning; `~` resumes. A reset or hard limit while moving loses position: home again.
- **Starting partway**
  The lines you skip set the modes and started the spindle. Re-establish them before cutting.
:::

::flashcards

## What's Next

A job that uses more than one bit needs Z found again after every change. **[Probing and Tool Changes](/cnc/probing_and_tool_changes/)** finds it with a touch plate and `G38.2`, and splits a multi-bit job into one file per bit.

## Further Reading

**Official Documentation**

- [GRBL v1.1 Commands](https://github.com/gnea/grbl/wiki/Grbl-v1.1-Commands) — the real-time commands, `$H`, `$X`, `$C`, and what each alarm means
- [GRBL v1.1 Interface](https://github.com/gnea/grbl/wiki/Grbl-v1.1-Interface) — how a sender streams a file to GRBL, and check mode from the sender's side
- [Universal Gcode Sender: Usage](https://github.com/winder/Universal-G-Code-Sender/wiki/Usage) — connecting, the machine and program actions, the visualizer, overrides and the editor
- [Universal Gcode Sender: Download](https://winder.github.io/ugs_website/download/) — UGS Platform for Linux, Windows and macOS

**Related Articles**

- [Reading G-code](/cnc/reading_gcode_basics/) — previewing, the air run, and modal state
- [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) — homing, machine zero and `G54`
- [Feeds and Speeds](/cnc/feeds_and_speeds/) — what a live feed override is adjusting
- [Probing and Tool Changes](/cnc/probing_and_tool_changes/) — a touch plate for Z, and one file per bit
- [Calibration](/cnc/calibration/) — steps per millimetre, speed limits, and soft and hard limits
- [Dust, Noise and Finishing](/cnc/dust_and_finishing/) — extraction, hearing protection and clean-up for every job
