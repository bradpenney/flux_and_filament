---
title: "Running a Job: From Loaded File to Finished Cut in UGS"
source: src/content/cnc/running_a_job.md
---

Flux and Filament. C N C, Machine Control. Article two: Running a Job. From Loaded File to Finished Cut in U G S.

[pause 1]

Switch on a G R B L machine with homing enabled, and it refuses to move. The sender shows Alarm, and every jog is ignored. Nothing is broken: G R B L's documentation says it powers up in the alarm state "because it does not know its position", and it won't move until it does.

That small refusal is the key to the whole run. G R B L, the open-source firmware that runs the controller, is always in exactly one state, and every control in the sender moves it from one to another. Some of those moves keep the machine's knowledge of where it is; a few throw it away. This article walks a job from start to finish through those states, homing, zeroing, checking, running, pausing, and stopping, and at each one, answers the same question: does the machine still know where it is? The sender here is Universal G-code Sender, U G S, talking to a G R B L controller.

## Idea one: the controller is always in one state.

U G S Platform is the current version of Universal G-code Sender, a free program that runs on Linux, Windows, and mac O S. To connect, choose G R B L as the firmware, pick the serial port the controller appears on when plugged in by U S B, and set the speed to a hundred and fifteen thousand two hundred baud, the rate G R B L has used since version zero point nine. Once connected, the sender's digital read-out shows the controller's state alongside the coordinates.

Here are the states. With homing enabled, it powers up in Alarm. Homing takes it to Idle; unlocking also takes it to Idle, but without homing, so the position isn't trusted. From Idle, starting a file goes to Run, and the file ending returns to Idle. Jogging goes to Jog and back. Check mode is entered and left with the same command. From Run, a feed hold goes to Hold, where motion stops but the spindle keeps turning, and resume carries on. And a hard limit, or a reset while moving, drops the machine into Alarm, and it has to be homed again.

The commands are G R B L's own. The sender's buttons send them, but they can also be typed in its console, and seeing them makes the buttons less mysterious.

Dollar H homes the machine. Dollar X unlocks an alarm without homing.

An exclamation mark is feed hold, and a tilde resumes. These two are real-time commands: G R B L acts on them the instant they arrive, even in the middle of a running file.

Dollar C toggles check mode: a dry run, with no motion.

And control X is a soft reset, which halts everything immediately.

## Idea two: home, then zero.

The first move out of Alarm decides whether coordinates mean anything, so it comes before anything else. Home drives each axis to its limit switch, and sets machine zero. The controller moves to Idle, and now it knows where it is.

Unlock also leaves Alarm, without homing. G R B L's documentation is blunt about it: it "should only be used in emergency situations. The position has likely been lost." Unlocking is for jogging an axis off a limit switch it's sitting on; a job run after an unlock is measured from a guess.

With the machine homed, jog the bit to the stock, and set work zero. U G S's Reset zero action zeroes the current work coordinates at the bit's position, or each axis can be zeroed on its own from the read-out. The order never changes: machine zero first, work zero second.

## Idea three: check the file without cutting.

With both zeros set, load the file. Before the spindle turns, three checks catch most problems, each a little closer to a real cut.

Look at it. The visualizer draws the toolpath, and shows the machine's position as a yellow cone. Look for the job where it belongs on the stock, and no rapid moves through material.

Let G R B L read every line. Type dollar C in the console to enter check mode, then send the file. G R B L parses every line exactly as it would for a real run, but it doesn't move any axis, ignores pauses, and keeps the spindle off. A line G R B L can't accept, such as a code the post-processor shouldn't have written, comes back as an error now, instead of halting a real cut halfway. Send dollar C again to leave check mode. G R B L soft-resets as it leaves, which is harmless while the machine is standing still.

And trace the outline. U G S's Outline action moves the machine around the edge of the loaded job, in X and Y only, at whatever Z height the bit is at. It shows whether the job fits on the stock, and clears the clamps. Raise Z above the clamps before you use it: Outline doesn't lift the bit for you.

Then, for a new file, the air run: the whole job traced above the stock, with the spindle off.

## Idea four: run, hold, and reset.

The checks done, starting the file puts G R B L in Run. Two controls matter while it runs, and they do very different things to the machine's position.

Feed hold decelerates the axes to a stop, and suspends the job in the Hold state. Because the axes slow down, rather than stop dead, no steps are lost, and resume carries on from exactly where it paused. One thing surprises people: G R B L's documentation states that "a feed hold does not disable the spindle or coolant. Only motion." The bit keeps spinning in the cut. G R B L can also stop the spindle while held, through its spindle stop override, and when the job resumes, it restarts the spindle and waits, four seconds by default, for it to reach speed before moving.

Soft reset, often a Stop button in the sender, halts everything at once. If the machine was standing still, its position is kept. If it was moving, the axes stop instantly, instead of slowing down, the motors can skip steps, and G R B L raises an alarm, because the position "may be lost from the motion halt". The same happens if an axis hits a limit switch mid-job: a hard limit. Either way, the controller is back in Alarm, and the only trustworthy way out is to home again.

The rule that follows: hold to pause, reset to abort. A feed hold keeps the job and the position; a reset during motion throws both away. The emergency stop is for when neither is fast enough.

While a job runs, U G S's overrides scale the feed rate live. A cut that's making dust can be sped up, and one that's chattering slowed down, without regenerating the file. That's feeds and speeds, tuned by ear.

## Idea five: finishing, and starting again partway.

A file that runs to its end reaches M five and M thirty, and returns to Idle with the spindle stopped. U G S's Return to zero action then brings the bit back over work zero, lifting Z to a safe height first if it's low, which is a useful last check that work zero hasn't moved.

Sometimes a job has to restart in the middle, after a broken bit or a reset, from a line partway through the file. U G S's editor can do that, with Run From, on a selected line. It's also where modal state bites. The lines before the one you start from set the units, the work offset, the spindle speed and M three, and the feed rate, and none of them will have run. Before starting from a line, check that those are in effect, and that the spindle is turning before any cutting move. And after a reset during motion, home again first. G R B L keeps the work offset in permanent memory, so once machine zero is found again, the old work zero still points at the same spot on the stock.

## Where you might have seen this.

A car at a red light is in a feed hold: stopped, engine running, ready to pull away from exactly where it is. A soft reset during motion is closer to a skid: the car stops, but not where the driver chose, and the first job afterwards is working out where it ended up.

## Safety: held is not safe.

The Hold state looks safe, and isn't, and that's the habit this article most needs to build.

A held machine still has a spinning bit. Feed hold stops the axes, not the spindle. Before reaching toward the bit to clear chips or check a cut, stop the spindle, and wait for it to stop turning, or end the job. A stopped gantry with a bit still turning at sixteen thousand R P M is the most dangerous moment of a run, because it looks finished.

## Practice.

Four quick questions. Try each one before the answer.

Question one. You power on, connect U G S, and the jog buttons do nothing. The read-out says Alarm. What's going on, and what do you do?

[pause 4]

With homing enabled, G R B L powers up in Alarm, because it doesn't know its position, and it refuses motion until it does. Home the machine. Don't reach for unlock: it leaves Alarm without establishing machine zero, so everything afterwards is measured from wherever the machine happened to power on.

Question two. Halfway through a pocket, chips are packing around the bit, and you want to clear them. Feed hold, or soft reset? And is the machine safe to reach into once it stops?

[pause 5]

Feed hold. It decelerates the axes to a stop without losing steps, so the job can resume exactly where it paused. A soft reset while moving would lose the position, and put the machine in Alarm. It isn't safe to reach in yet: a feed hold stops motion, not the spindle. Stop the spindle, and wait for the bit to stop turning before clearing chips. On resume, G R B L restarts the spindle, and waits for it before moving.

Question three. A soft reset stopped the machine mid-cut. The read-out shows Alarm. Do you need to set work zero again, as well as home?

[pause 5]

Home, yes: the axes stopped instantly while moving, so steps may have been lost, and only homing re-establishes machine zero. Work zero, usually not: G R B L stores the work offset in permanent memory, measured from machine zero, so once homing finds machine zero again, it points back at the same spot on the stock. Check it with Return to zero before restarting, in case the stock itself moved.

Question four. A bit broke at line two thousand of a six thousand line file. You fit a new bit, home, re-zero Z, and use Run From on line two thousand. The machine moves to the cut, but the bit isn't turning. Why, and how do you prevent it?

[pause 5]

The spindle start, M three with its S speed, was near the top of the file, long before line two thousand, so it never ran. The same goes for every other modal setting set before that line: the units, absolute mode, the work offset, and the feed rate. Before starting partway, make sure they're in effect: start the spindle and set the modes, by hand in the console, or with a short header in front of the resumed section, and watch the first moves with a hand on feed hold.

## Quick recap.

States: G R B L is always in one: Alarm, Idle, Jog, Check, Run, or Hold. Each sender control moves it between them.

Home, then zero. Alarm on power-up means "position unknown". Homing fixes that; unlocking only hides it. Then set work zero.

Check without cutting: look in the visualizer, let check mode parse every line with no motion, trace the Outline with Z raised, then air-run.

Hold to pause, reset to abort. Feed hold stops motion and keeps the position, with the spindle still turning, and resume carries on. A reset or hard limit while moving loses the position: home again.

And starting partway: the lines you skip set the modes, and started the spindle. Re-establish them before cutting.

[pause 1]

A job that uses more than one bit needs Z found again after every change. Next comes Probing and Tool Changes: Finding Z Again for Every Bit.

That's the end of Running a Job.
