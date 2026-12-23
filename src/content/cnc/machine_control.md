---
date: "2026-12-22 19:30"
title: "Machine Control: Running the Router From the Sender"
description: "The Machine Control articles in reading order: holding the stock on a flat spoilboard, running a job in UGS, then probing Z and changing bits mid-job."
heading: "Machine Control"
kind: topic
section: cnc
---

The G-code file is finished; this topic is about the machine that runs it. It follows a job at the machine: holding the stock still on a flat spoilboard, then, in Universal Gcode Sender (UGS) Platform talking to a GRBL controller, the states the controller moves through from power-on to the last line, and the touch plate that finds Z for every bit a job uses.

Each article stands on its own, but they're written to be read in this order, and each ends by pointing to the next. [Axes and Coordinate Systems](/cnc/axes_and_coordinate_systems/) and [Reading G-code](/cnc/reading_gcode_basics/) come first if the machine itself is new.

::topicmap

## 1. At the Machine

Holding the stock, starting, watching and stopping a job, then keeping its depths true across bit changes.

:::cards
- [Workholding and Surfacing](/cnc/workholding_and_surfacing/)

  stops and clamps, keeping clamps out of the toolpath, tabs and the spoilboard, and surfacing it flat to the machine

- [Running a Job](/cnc/running_a_job/)

  homing and zeroing, check mode and Outline, feed hold and soft reset, and which controls lose the machine's position

- [Probing and Tool Changes](/cnc/probing_and_tool_changes/)

  a touch plate and `G38.2` for Z zero, why only Z changes with the bit, and one G-code file per bit

:::
