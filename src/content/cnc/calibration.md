---
date: "2026-12-22 20:00"
title: "Calibration: Making a Millimetre Mean a Millimetre"
description: "GRBL never measures; it counts steps. Set steps per millimetre from the drive, check it with a ruler, then set the speed and travel limits."
heading: "Calibration"
level: Beginner
section: cnc
deck:
  file: /downloads/cnc/calibration.apkg
  cards: 12
  blurb: "GRBL's settings, steps per millimetre from the motor, driver and drive, checking it against a ruler, maximum rate and acceleration, and soft and hard limits."
  detail: "10 concept cards and 2 practice problems. They join your *Flux & Filament* deck under *CNC*, in *Calibration*, beside the cards from any other article you've added."
---

:::about
Builds on [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) (stepper motors and homing) and [Running a Job](/cnc/running_a_job/) (the sender's console and GRBL's alarms).
:::

A job meant to move the bit 100 mm along X moves it 99.2 mm. The G-code is right, the CAM offsets are right, and the bit is the right size, but every part comes out 0.8% small. The cause is a single number stored in the controller: how many motor steps GRBL believes make one millimetre.

GRBL has no way to notice. As [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) explains, a stepper motor reports nothing back: the controller only counts the steps it sends. So every distance the machine moves is a count of steps multiplied by a setting, and that's the spine of this article. Calibration is making the settings true, first the steps per millimetre that turn coordinates into motion, then the speed and travel limits that keep that motion inside what the machine can do.

## Idea One: The Settings Live in the Controller

Before changing any setting, it helps to know where they're kept. GRBL stores its configuration in the controller's own permanent memory (EEPROM, electrically erasable programmable read-only memory, which keeps its contents with the power off), as a numbered list of `$` settings. In the sender's console:

- **`$$`** prints every setting with its current value, such as `$100=40.000`.
- **`$100=40.32`** changes one. GRBL answers `ok` and keeps the value until it's changed again.

Two habits come with that. First, **copy the `$$` output somewhere safe before changing anything**: it's the machine's whole configuration in one block of text, and the only record of what worked. Second, GRBL's documentation warns that some settings, the steps per millimetre among them, need a **soft reset** before they're fully loaded, and that a move sent before then could go to the wrong coordinates. Change, reset, then move.

The settings this article uses:

| Setting | What it holds |
|---|---|
| `$100`, `$101`, `$102` | Steps per millimetre for X, Y and Z |
| `$110`, `$111`, `$112` | Maximum rate for each axis, mm a minute (also the `G0` rapid speed) |
| `$120`, `$121`, `$122` | Acceleration for each axis, mm a second squared |
| `$130`, `$131`, `$132` | Maximum travel for each axis, mm |
| `$20`, `$21`, `$22` | Soft limits, hard limits, homing: on (1) or off (0) |

## Idea Two: Steps per Millimetre Comes From the Drive

With the settings located, the first one to get right is the one every distance depends on. GRBL's documentation gives the calculation:

steps per mm = (steps per revolution × microsteps) ÷ mm per revolution

Each term is a fact about the machine's hardware:

- **Steps per revolution** is the motor's: the common hybrid stepper turns 1.8° a step, 200 steps a revolution.
- **Microsteps** is the driver's. A stepper driver can split each full step into smaller ones (typically 1, 2, 4, 8 or 16) by sharing current between the motor's coils, so the motor moves more smoothly ([Stepper Motors](/electronics/stepper_motors/#microstepping) explains how). GRBL's documentation notes that high microstep values can reduce the motor's torque, and advises the lowest that gives the resolution you need.
- **Millimetres per revolution** is the drive's: how far the axis moves when the motor turns once. For a toothed belt, that's the number of teeth on the pulley times the distance between the belt's teeth. For a lead screw, it's the screw's **lead**, the distance the nut travels in one turn.

<figure>
  <img src="/images/cnc/calibration/drives.svg" alt="One stepper motor, 1,600 microsteps a turn, on two drives. A 20-tooth pulley with teeth 2 mm apart moves its belt 40 mm a turn: 40 steps per millimetre, 0.025 mm a microstep. A lead screw with an 8 mm lead moves its nut 8 mm a turn: 200 steps per millimetre, 0.005 mm a microstep." width="860" loading="lazy">
  <figcaption>Worked examples, not any one machine's figures. The same motor gives five times finer steps on the lead screw.</figcaption>
</figure>

The figure works two example drives through the formula. The same motor and driver give 40 steps per millimetre on a belt and 200 on a lead screw: at the same motor speed, the screw moves its axis a fifth as fast, in steps a fifth the size. Your machine's own values come from its maker, or from counting its pulley teeth and reading its screw's lead.

## Idea Three: Measure, Then Correct

A computed value is only as good as the assumptions behind it, so the next step is checking it against a ruler. The test is a long, measured move:

1. Home the machine, and with the spindle **off**, jog the bit to just above a steel rule laid along the axis, lined up with a mark.
2. In the console, send a relative move: `G91 G1 X200 F1000`. (`G91` makes the coordinates relative to where the bit is; send `G90` afterwards to return to absolute.)
3. Read where the bit stopped. The longer the move, the smaller a reading error of half a millimetre is compared with it.

If the machine moved a different distance than it was told, scale the setting by the ratio:

new steps per mm = current steps per mm × commanded distance ÷ measured distance

For the opening example, with X at 40 steps per millimetre, a 100 mm command that measured 99.2 mm gives 40 × 100 ÷ 99.2 = 40.32. Send `$100=40.32`, soft-reset, and measure again.

The size of the error says what kind of problem it is. A fraction of a percent is a fine correction. An error of exactly half or double means the microstep setting on the driver doesn't match the number used in the formula. A move that comes up short by different amounts each time isn't a calibration problem at all: something is slipping, such as a loose pulley on its motor shaft, or the motor is skipping steps, and no setting will fix it.

## Idea Four: How Fast, and How Hard

Distances true, the next two settings decide how quickly the machine may move. **Maximum rate** (`$110` to `$112`) caps each axis's speed, and it's also the speed of every `G0` rapid. **Acceleration** (`$120` to `$122`) sets how quickly an axis gets up to speed. Set either too high and the motor stalls partway through a move: it loses steps silently, and the position GRBL believes in is wrong from then on.

GRBL's documentation gives the method for both. Test one axis at a time with a long move, such as `G0 X50`, raising the setting a little each time until the motor stalls (it makes a noise, but the documentation says this won't hurt the motors). Then set the value **10 to 20% below** the stall point, to allow for wear, friction and the weight of what the machine carries. The documentation also recommends dry-running some real G-code afterwards, because the axes load each other differently when they move together.

## Idea Five: Where the Machine Is Allowed to Go

The last group of settings keeps motion inside the machine. GRBL offers two kinds of limit, and they behave very differently when something asks for too much.

<figure>
  <img src="/images/cnc/calibration/limits.svg" alt="Soft and hard limits compared. A soft limit is checked before a move: a target past the maximum travel is refused with an alarm, and the axis keeps its position. A hard limit is a switch at the end of travel that closes during a move: GRBL stops at once, raises an alarm, and steps have likely been lost. Soft limits need homing enabled and the maximum travel settings set to the real travel." width="860" loading="lazy">
  <figcaption>A soft limit refuses the move in advance; a hard limit stops it after it has gone too far.</figcaption>
</figure>

- **Soft limits** (`$20=1`) check each new move against the maximum travel settings, `$130` to `$132`, before it runs. A move that would leave the machine's space is caught: GRBL holds, stops the spindle and raises an alarm, and because nothing stopped abruptly, the position is kept. Soft limits only work with homing on (`$22=1`), since GRBL has to know where it is, and with the travel settings matching the real machine.
- **Hard limits** (`$21=1`) use the limit switches. When one closes, GRBL halts all motion immediately and goes into alarm. The stop is so sudden that steps have likely been lost, so it's a last-resort safety net, and the way out is homing again, as [Running a Job](/cnc/running_a_job/) covers.

With both on, soft limits catch a bad file before it moves, and hard limits catch anything that gets past them, such as a stalled axis whose real position has drifted from GRBL's count.

## Where You Might Have Seen This

A kitchen scale often has a calibration mode: put on a known weight, tell the scale what it is, and it corrects its own conversion factor. Steps per millimetre is the same idea. GRBL's conversion from steps to distance is only a stored number, and a known distance, measured with a steel rule, is the reference weight.

## Safety: Test Moves Are Still Moves

Calibration means moving the machine on purpose, often at its limits, with your attention on a ruler instead of the gantry.

:::warning[Calibrate With the Spindle Off and the Bed Clear]
Do every test move with the spindle off, no bit in the stock, and hands clear of the gantry's path. Raise Z before testing X and Y. After changing `$100` to `$102`, soft-reset before sending any move, as GRBL's documentation advises, so the machine doesn't move on a half-loaded setting.
:::

## Practice

::::question[1. A Belt Drive]{collapsed}
A belt axis has a 200-step motor, a driver set to 16 microsteps, and a 20-tooth pulley on a belt with teeth 2 mm apart. What should its steps per millimetre be?

:::tip[Solution]{collapsed}
Millimetres per revolution: 20 × 2 = 40 mm. Steps per revolution: 200 × 16 = 3,200. So steps per mm = 3,200 ÷ 40 = **80**. Twice the 8-microstep value, because each full step is split twice as finely.
:::
::::

::::question[2. Correcting From a Measurement]{collapsed}
Y is set to `$101=80`. You command a 200 mm move and measure 201.0 mm. What's the new value?

:::tip[Solution]{collapsed}
new = 80 × 200 ÷ 201 = **79.60** (79.602…). The axis went too far, so it needs fewer steps per millimetre. Send `$101=79.6`, soft-reset, and repeat the 200 mm test to confirm.
:::
::::

::::question[3. Exactly Half]{collapsed}
After replacing a stepper driver, every X move goes exactly half the commanded distance. What's the likely cause, and is a calibration correction the right fix?

:::tip[Solution]{collapsed}
The new driver is set to **twice the microsteps** of the old one (16 instead of 8, say), so each step sent moves the axis half as far. You could double `$100`, but the cleaner fix is to set the driver's microstepping back to what the value was computed for. An error of exactly a factor of two is a configuration mismatch, not a calibration error.
:::
::::

::::question[4. Soft or Hard]{collapsed}
A G-code file has a move to X900 on a machine whose X travel is 750 mm. What happens with soft limits on, and what happens with only hard limits on?

:::tip[Solution]{collapsed}
**Soft limits on:** GRBL compares X900 with `$130` before the move runs, refuses it, raises an alarm and keeps its position. Nothing hits the end of the axis.

**Hard limits only:** the move starts, the carriage runs to the end of travel and trips the limit switch, and GRBL halts at once and alarms. Steps have likely been lost, so the machine has to be homed again before anything else.
:::
::::

## Quick Recap

:::recap
- **Where settings live**
  In the controller's permanent memory. `$$` lists them, `$100=40` sets one. Back up the `$$` output first; soft-reset after changing steps per millimetre.
- **Steps per millimetre**
  (steps per revolution × microsteps) ÷ mm per revolution: pulley teeth × tooth spacing for a belt, the lead for a screw.
- **Measure and correct**
  Command a long move, measure it, and scale: new = current × commanded ÷ measured. A factor of two is a microstep mismatch; an error that varies is slipping or stalling.
- **Rate and acceleration**
  Raise until the motor stalls, then set 10 to 20% below; dry-run real G-code after.
- **Limits**
  Soft limits refuse a move past `$130` to `$132` and keep position (they need homing). Hard limits stop dead on a switch, and position is likely lost.
:::

::flashcards

## What's Next

With the machine calibrated, everything in the section can go into one job. **[A First Project](/cnc/first_project/)** cuts a V-carved name sign from drawing to finished part, with two bits, two files and the numbers worked out.

## Further Reading

**Official Documentation**

- [GRBL v1.1 Configuration](https://github.com/gnea/grbl/wiki/Grbl-v1.1-Configuration) — every `$` setting, the steps-per-millimetre formula, and the method for maximum rate and acceleration
- [GRBL v1.1 Commands](https://github.com/gnea/grbl/wiki/Grbl-v1.1-Commands) — `$$`, `$RST`, and the alarms soft and hard limits raise

**Deep Dives**

- [Stepper motor (Wikipedia)](https://en.wikipedia.org/wiki/Stepper_motor) — why 200 steps a revolution is common, and how microstepping works

**Related Articles**

- [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) — stepper motors, limit switches and homing
- [Running a Job](/cnc/running_a_job/) — the console, alarms, and homing again after a hard limit
- [Stepper Motors](/electronics/stepper_motors/) — the coils, the driver, and why steps get lost, in Electronics
- [Magnetism and Electromagnetism](/electronics/magnetism/) — the electromagnets inside a stepper motor, in Electronics
