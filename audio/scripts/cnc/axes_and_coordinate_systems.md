---
title: "Axes and Coordinate Systems: Where a CNC Router Thinks It Is"
source: src/content/cnc/axes_and_coordinate_systems.md
---

Flux and Filament. C N C, Machine Foundations. Article one: Axes and Coordinate Systems. Where a C N C Router Thinks It Is.

[pause 1]

The first time you jog a C N C router, moving it by hand with the arrow keys in a sender program, such as Universal G-code Sender, you watch three numbers change on the screen: X, Y, and Z. Every position the machine ever reaches is one set of those three numbers. A job adds speeds and spindle commands on top, but where the bit goes is always X, Y, and Z, changing in a planned sequence. That sequence is written in G-code, the plain-text language C N C controllers read, covered in the next article.

The numbers themselves are simple. What trips people up is that the machine keeps track of two different starting points for them, and mixing the two up is a common reason a first cut goes wrong.

By the end of this article, you'll know what the three axes physically mean, why the machine needs two separate zeros, and how to trace "it cut in the wrong spot" back to one of them.

## The three axes.

A C N C router moves in three independent, straight-line directions. X is side to side. Y is front to back. And Z is up and down: the direction the spindle or router plunges into the material.

A definition. An axis is a single line of independent travel the machine can move along, measured in millimetres, or inches, from a reference point. A three-axis router, the kind most hobbyists start with, has exactly three: X, Y, and Z. Every position the machine can reach is a combination of a value on each.

Combine all three, and you get a coordinate: a single point in space, written as, for example, X ten, Y twenty-five, Z minus three. Every position a C N C router is sent to is written this way.

The directions follow the right-hand rule. Point your right thumb along positive X, and your index finger along positive Y, and your middle finger points to positive Z: straight up, away from the table. So up is positive, and a depth into the material is a negative Z. Z minus three, in that coordinate, means three millimetres below work zero, which is usually the top of the stock.

## Machine zero: found by homing.

Most hobby routers are driven by stepper motors: motors that turn in small fixed steps, one for each pulse the controller sends. Inside are electromagnet coils switched in sequence, and the motor reports nothing back. The controller knows where an axis is only by counting the steps it has sent. Power the machine off, and that count is gone. So every time you power up, the machine has to re-establish a reference point before it can trust any coordinate.

That's what homing does. The machine drives each axis toward a limit switch: a small switch mounted at the end of the axis's travel, that closes when the carriage reaches it, read by the controller like any other switch input. When the switch triggers, the controller treats that exact point as machine zero. Sometimes called the machine coordinate system, this zero is fixed to the physical frame, and never moves.

Always home before you do anything else. Without homing, the controller has no reference: it can only trust whatever position the machine happened to power on at. A job, or a long jog from that guess, can drive an axis past its physical limit, which can strip a belt, make the motors skip steps, or run the spindle into the frame. Home at the start of every session.

## Work zero: where your part actually begins.

Machine zero is fixed to the frame, so it's rarely what you work from. Your stock isn't bolted to a fixed spot on the frame; it moves every time you clamp down a new piece of wood or aluminum.

That's the problem work zero solves. You jog the machine to a specific point on your actual workpiece, usually a corner at the top surface, and tell the controller: this is X zero, Y zero, Z zero. In G R B L, the open-source firmware that runs most hobby routers, and in most other hobby controllers, that's stored as a work coordinate system offset, most commonly G fifty-four.

A definition. A work coordinate system is an offset from machine zero that you define yourself, tied to your workpiece rather than the machine frame. G fifty-four is the first, and most commonly used, of several available slots, G fifty-four through G fifty-nine. That lets you store multiple work zeros, handy if you have several fixtures set up at once.

Every coordinate in a G-code file is measured from work zero, not machine zero. That's the whole point: the same G-code file cuts correctly no matter where on the table your stock happens to be clamped, because the file only knows about G fifty-four, and you're the one who tells the machine where G fifty-four is today.

So the order goes like this. Home the machine, once per session. Jog to the stock and set G fifty-four, usually at a top corner, with every new clamp. And run the G-code, with every coordinate measured from G fifty-four, every job. If the stock shifts, redo the second step, not the first. Homing happens once; work zero moves with the stock.

X and Y are easy to set by eye: jog until the bit sits over the corner. Z needs more care, because the bit has to stop exactly at the surface. Two methods are common.

The paper method. Slide a sheet of paper under the bit, and lower Z in small steps, until the bit just grips the paper. The paper adds about a tenth of a millimetre, close enough for most woodworking.

And a touch plate. A metal plate of known thickness sits on the stock, with a clip on the bit. The controller lowers Z slowly until the bit touches the plate and closes the circuit, then sets Z zero by subtracting the plate's thickness. It's repeatable, and doesn't depend on feel.

You also choose which surface is Z zero. The top of the stock is the usual choice, because depths are then measured from the surface you're carving. The other choice is the spoilboard: the sacrificial board screwed to the machine's bed, that the bit is allowed to cut into slightly. Zeroing on the spoilboard makes a cut all the way through the stock reliable, even when the stock's thickness varies. Whichever you choose has to match the choice made when the G-code file was generated.

## Why getting this wrong ruins a cut.

A common beginner mistake isn't a math error: it's forgetting that work zero belongs to the stock, not to the machine. G R B L saves the G fifty-four offset in its permanent memory, so it survives a power-off. Re-clamp the stock in a slightly different spot, bump it, or start tomorrow's job on a new piece without setting G fifty-four again, and the machine runs the G-code exactly as written, measured from yesterday's starting point.

A bad zero can break a bit at full speed. With work zero wrong, the first moves of a job can drive the bit into a clamp, plunge it into the spoilboard at full rapid speed, or cut in the wrong place on the stock. A carbide bit that hits a steel clamp can break, and the pieces leave the spindle fast. Before running any job, jog to X zero, Y zero, and check by eye that the bit is sitting where you expect it on the stock.

Whoever writes a G-code file, by hand, or in CAM software, computer-aided manufacturing, decides where work zero is: commonly a corner of the stock, at its top surface. If you're following along on your own machine, the zero you set has to match that choice before you press start.

## Practice.

Four quick questions. Try each one before the answer.

Question one. What's the difference between machine zero and work zero, and why can't a G-code file just always be written relative to machine zero?

[pause 5]

Machine zero is fixed to the machine's frame, and found by homing; it never moves. Work zero is wherever you set it on your actual workpiece, usually with G fifty-four. A G-code file can't safely use machine zero, because your stock isn't in a fixed position relative to the frame: it moves every time you clamp a new piece of material. Writing the file relative to work zero means the same file cuts correctly, regardless of exactly where on the table the stock is clamped, as long as you set G fifty-four correctly each time.

Question two. You home the machine, set work zero on your stock, and start cutting. Halfway through, you pause, because the workpiece has shifted slightly, and needs to be re-clamped. What do you need to redo before resuming, and why?

[pause 5]

You need to set work zero again, on the workpiece in its new position. The stock moved relative to the machine frame, so the old work zero no longer points at the same physical spot on the material. Resuming with the old value would cut everything offset by however far the stock shifted. Homing does not need to be redone, because machine zero hasn't changed; only the work offset has.

Question three. The machine was used yesterday in exactly the same way. Why does it still need to be re-homed today, instead of just remembering where it was?

[pause 5]

Stepper motors report nothing back, so the controller knows its position only by counting the steps it has sent from a known reference point. The moment the machine powers off, that count is lost. G R B L keeps the offsets, such as G fifty-four, in permanent memory, but an offset is only useful once the controller knows where machine zero is. Homing re-establishes that, by driving each axis to its limit switch: the only way the controller can be certain where it is.

Question four. A friend mentions that G R B L also supports G fifty-three, which moves in machine coordinates instead of work coordinates. When would you actually want to use that, instead of G fifty-four?

[pause 5]

G fifty-three is useful for moves that refer to the machine frame itself, rather than your workpiece: for example, sending the spindle to a fixed tool-change or parking position, that's always in the same physical spot on the machine, wherever the current work zero is set. In G R B L, it's limited: it applies only to the line it's on, and only together with a rapid or straight move, so it isn't a general way to work in machine coordinates. Nearly every move in everyday cutting is relative to your stock, through G fifty-four.

## Quick recap.

The axes: X, Y, and Z, three independent lines of travel, following the right-hand rule, with up as positive Z. Every position the machine can reach is a combination of a value on each.

Machine zero: fixed to the machine frame, and found by homing, which has to happen every time the machine powers on.

Work zero, G fifty-four: set by you, on your actual workpiece, with the paper method or a touch plate for Z. This is what every coordinate in a G-code file is measured from.

And the failure mode: G R B L remembers the old G fifty-four, so stock that moves or changes without a new work zero runs the same file against the wrong starting point.

[pause 1]

That completes Machine Foundations. Next comes Reading G-code, starting with Reading G-code: What Those Lines Actually Mean.

That's the end of Axes and Coordinate Systems.
