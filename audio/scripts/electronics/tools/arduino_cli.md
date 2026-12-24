---
title: "arduino-cli: Program an Arduino From the Command Line"
source: src/content/electronics/tools/arduino_cli.md
---

Flux and Filament. Electronics, Practical Tools. Arduino C L I: Program an Arduino From the Command Line.

[pause 1]

The Arduino I D E, the integrated development environment, is how most people meet a microcontroller: install it, pick the board from a menu, click the arrow, watch the L E D blink. Behind that one button, two things happen. The code is compiled from C plus plus into a binary, and the binary is uploaded to the chip. The I D E is designed so you never think about either.

That's comfortable until the I D E won't see the board, or an upload dies with a cryptic error. Then a button that hides the machinery leaves nowhere to look.

Arduino C L I is the same machinery in the open. One command compiles a sketch and flashes it to the board, and it shows each step as it happens. This article goes from nothing to a board running your code, and explains every part of that command. It's a command-line article, so the commands are described in words here; the page has them ready to copy.

## Why start at the command line?

The usual advice is to start in the I D E, and graduate to the command line later. This site starts at the command line, for three reasons.

You see what's actually happening. The command names the operation out loud: compile this C plus plus sketch, and send the result to that chip, on that port.

You can debug a failure. When an upload fails, the command line says which step broke, compile or upload, and on which port.

And it's a line of text. It can be saved, aliased, put in a script, or run on a computer across the room, and it does the same thing a year later.

The I D E still helps in one place. Its Library Manager and Boards Manager are handy for browsing what's available, and they share the same cores and libraries the command-line tool uses. Browse there if you like, then build here, where you can see the work being done.

## Installing arduino C L I.

On mac O S, or Linux with the Homebrew package manager, the cleanest path is Homebrew itself: brew install arduino C L I. It handles updates, and your path: the list of folders your shell searches for commands.

On other Linux systems, use the official install script, but download it and read it before you run it. One-liners online pipe the script's address straight into the shell. It works, but it runs whatever the server sends, sight unseen; downloading first costs ten seconds, and lets you check. Windows users can download the installer from the official installation page.

The script puts the binary in a bin folder; move it onto your path, so you can run it from anywhere. Then confirm it's working, with arduino C L I version.

## One-time setup: install a core.

Arduino C L I ships with no board support out of the box. A core is the package that teaches it how to compile for, and upload to, a specific family of chips. An Arduino Uno uses the A V R core.

Three commands, once per machine. Config init creates the config file. Core update-index fetches the list of available cores. And core install arduino colon A V R installs support for the Uno, Nano, Mega, and the rest.

You only do this once per machine, and again when you want to update. After the A V R core is installed, every A V R board you ever plug in is ready to go.

## A sketch is a folder.

Arduino has one firm rule about file layout: a sketch lives in a folder, and the main dot I N O file must have the same name as that folder.

Blink Test dot I N O, in a folder called Blink Test, is valid. The same file in a folder called blink is not, and the compile fails to find the sketch. It trips up nearly everyone once.

## Find your board.

Plug the board in over U S B, and ask what it sees, with board list.

On Linux, the output shows one board: port slash dev slash T T Y eh C M zero, protocol serial, board name Arduino Uno, and an F Q B N of arduino colon A V R colon uno.

Two columns matter here: the port, and the F Q B N. They're the two things the upload command needs: where the board is, and what it is. The port's name depends on the operating system: T T Y eh C M zero on Linux, something like C U dot U S B modem on mac O S, and COM three, or another number, on Windows. If the board doesn't appear at all, the common mistakes below cover why.

## The one command.

From inside the sketch folder, one line builds the sketch and flashes it to the board: arduino C L I compile, dash dash upload, dash p and the port, dash dash F Q B N and the board, and a single dot at the end.

Every piece has a job. Compile builds the sketch, turning your code into a binary the chip can run. Dash dash upload says: after a successful build, send the binary to the board. Dash p names the port the board is on, from board list. Dash dash F Q B N names the board you're targeting, also from board list. And the dot is the sketch to build: dot means the current directory.

Compile and upload are deliberately separate. Run compile alone to catch errors without touching the board; add upload once it builds clean. The dot at the end is easy to forget: it tells the tool which sketch to build, almost always the folder I'm in.

## Reading the F Q B N.

F Q B N is the Fully Qualified Board Name, and it's structured as vendor, colon, architecture, colon, board.

Arduino is the vendor: who maintains the core. A V R is the chip architecture; the Uno's ATmega328P is an A V R chip. And uno is the specific board.

Swap the last segment for a different A V R board, such as nano or mega, or the whole thing for another family entirely, such as E S P thirty-two. The F Q B N is how one tool targets thousands of different boards without guessing.

## The edit, compile, upload loop.

The whole workflow is two steps on repeat: edit the sketch in any text editor, then run the one command. To shorten even that, give it an alias: a one-word name, such as flash, that stands for the whole upload command.

Now the loop is: save the file, type flash, watch the board. Add the alias to your shell's startup file to keep it.

## Watching serial output.

When your sketch prints with Serial dot print line, you need something on the other end to read it. That's the I D E's Serial Monitor, and the command-line tool has one too: monitor, dash p, and the port.

The default speed is nine thousand six hundred baud. If your sketch's Serial dot begin uses another, add a baud rate setting to match. This is the most useful debugging tool on a microcontroller: the board has no screen, so a serial line is how it tells you what it's doing. A screen of strange symbols almost always means the two speeds don't match; Serial Communication shows why.

## What language is this, really?

It's tempting to call Arduino code "C": a simple sketch is nearly indistinguishable from it. But the toolchain compiles it as C plus plus.

Behind the scenes, the tool takes your sketch file, adds an include of the Arduino header, generates function prototypes, and hands the result to a C plus plus compiler, A V R G plus plus for A V R boards, that translates it into the binary the chip runs. That's why features that aren't part of C, like the String object, Serial dot print line, and libraries built around classes, work without complaint. Knowing it's C plus plus matters the moment you reach for a library, or read an error message that mentions C plus plus types.

## Common mistakes.

These are the errors a first upload most often hits, with the fix for each.

Permission denied on the serial port. On Linux, the serial device is owned by a system group, usually dial-out. If your user isn't a member of that group, the upload fails with a permission error. Add yourself once, with user mod, then log out and back in for the group change to take effect. On Arch-based systems, the group is U U C P instead.

The board doesn't appear in board list. Usually one of three things: a charge-only U S B cable with no data lines, so swap it for a known-good data cable; the board not fully seated; or, on some Uno clones, a missing C H three forty U S B-serial driver, mostly a Windows and older mac O S issue, since Linux includes it. Genuine Unos show up as T T Y eh C M; many clones show up as T T Y U S B instead, which changes the port.

The wrong port after replugging. The port number isn't permanent. Unplug and replug, or connect a second board, and T T Y eh C M zero can become T T Y eh C M one. If an upload suddenly fails, re-run board list, and check the port hasn't moved.

The sketch name doesn't match the folder. The main sketch file must share its folder's name. Rename one to match the other.

Forgetting the core. An error saying platform arduino colon A V R not found means you skipped the core install. No core, no compiler for that chip.

And leaving off the dot. Without a path, the command doesn't know which sketch to build. The trailing dot, the current directory, is the sketch. Run the command from inside the sketch folder, and don't drop it.

## Practice.

Three quick questions. Try each one before the answer.

Question one. A tutorial tells you to upload with an F Q B N of E S P thirty-two, colon, E S P thirty-two, colon, E S P thirty-two. Without looking anything up, what are the three parts telling you, and what would you need to install before this command could work?

[pause 6]

It's vendor, architecture, board. The vendor is E S P thirty-two, meaning Espressif; the architecture is E S P thirty-two; and the board is a generic E S P thirty-two. Before it works, you'd need that core installed. Espressif's core isn't in the default index, so first add its board-manager address from Espressif's installation guide, then refresh the index, and install the core.

Question two. You've made a risky change, and want to check it builds before it touches the board. What's the smallest change to the upload command, and why is the separation useful?

[pause 5]

Drop dash dash upload. Compile builds and reports errors without writing anything to the board. Keeping compile and upload separate lets you catch mistakes at your desk, instead of pushing broken firmware to hardware.

Question three. Same board, same sketch, same command, but today the upload errors out before it starts. Nothing in the code changed. What's the first thing to check?

[pause 5]

The port. Replugging the board, or plugging in another, can shift T T Y eh C M zero to T T Y eh C M one. Run board list, confirm where the board actually is, and update the port. A permission issue, the dial-out group, is the second thing to rule out, if you're on a new machine.

## Quick recap.

Install once: put the binary on your path, then update the core index, and install the A V R core. The tool ships with no board support until you add a core.

The command: compile, dash dash upload, the port, the F Q B N, and a dot, builds and flashes in one line. Run it from inside the sketch folder; the dot is the sketch.

Two facts the command needs: the port, where the board is, and the F Q B N, what the board is. Both come straight from board list.

And it's C plus plus. Sketches compile as C plus plus, not C. The core calls setup once, and loop forever; everything else is an ordinary library function.

[pause 1]

Next on the tools shelf comes Using a Multimeter: Dial, Jacks, Fuses, and Safety.

That's the end of arduino C L I.
