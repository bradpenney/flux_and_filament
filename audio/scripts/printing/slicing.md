---
title: "Slicing: How a 3D Model Becomes Walls, Infill, and G-code"
source: src/content/printing/slicing.md
---

Flux and Filament. Three D Printing, Printing Basics. Article three: Slicing. How a Three D Model Becomes Walls, Infill, and G-code.

[pause 1]

A twenty millimetre test cube, printed with Bambu Studio's default settings, is about two-thirds air. It looks and feels solid, but by those settings' own numbers, it holds about two point seven cubic centimetres of plastic in its eight, roughly three point three grams of P L A. Stranger still, nearly half of that plastic is in two thin loops around the outside, less than a millimetre thick.

Both facts are decisions, and the program that makes them is the slicer. A three D model is only a description of a shape's surface; a printer needs a list of moves. In between, the slicer answers the same questions for every layer of every print.

First, where are the edges? It cuts the model into layers, and finds each layer's outline.

Second, what fills them? It decides how much of each layer is solid plastic, how much is a sparse lattice, and how much is air.

And third, what holds up an overhang? It finds the surfaces that would print onto air, and decides whether to build support under them.

Then it writes the answers out as G-code, the plain-text list of moves the printer runs line by line. This article walks through those three questions, then the G-code, using the settings of Bambu Studio's "zero point two oh millimetre Standard" profile for the eh one mini; the P two S's standard profile matches it in every setting used here. The cube's two-thirds of air comes out of the second question.

## Question one: where are the edges?

A model arrives as a file describing its surface: usually an S T L file, a mesh of small triangles, or a three M F file, the same kind of mesh, plus colours and print settings. The slicer's first job is to turn that surface into layers.

It does this by cutting the model with a flat plane at each layer height, every zero point two millimetres in the standard profile, and keeping the outline where the plane meets the surface. A twenty millimetre cone, sliced this way, becomes a hundred circles, each a little smaller than the one below. A hollow shape, like a mug, gives each layer an outer outline and an inner one, and the plastic goes between them.

The layer height is the first setting that matters. Bambu Studio's own description of it is the whole trade in one line: "Smaller layer height means more accurate and more printing time." For the eh one mini's standard zero point four millimetre nozzle, Bambu Studio's profiles run from zero point oh eight millimetres, "Extra Fine", to zero point two eight, "Extra Draft". The first layer has a height of its own, and Bambu Studio's note on it is that a slightly thicker first layer grips the build plate better.

## Question two: what fills them?

An outline is only a boundary. The second question, and the one that decides how strong, heavy, and slow a print is, is what goes inside it. Bambu Studio fills each layer with three kinds of plastic.

Walls run round every outline, every layer. The standard profile uses two wall loops: an outer line zero point four two millimetres wide, the one you see and touch, and an inner one, zero point four five wide, behind it: zero point eight seven millimetres of wall in all.

Solid shells close the top and bottom. The profile prints the top five layers and the bottom three solid, edge to edge. A top needs more layers than a bottom, because it's printed over sparse infill, and has to bridge the gaps between infill lines before it can come out flat.

And sparse infill fills the rest: a lattice, not a solid. The standard profile uses a grid at fifteen percent density, which Bambu Studio defines so that "a hundred percent means solid throughout". At fifteen percent, with zero point four five millimetre lines, the grid's lines are about six millimetres apart.

The grid is printed the same way every layer, so its lines stack straight up, into thin vertical walls. That's what holds the top shell up while it's being printed. The default cube, then, is a thin closed shell outside, walls round every layer and solid layers top and bottom, and inside, mostly air, crossed by a sparse grid.

That's the opening puzzle answered. Add up the walls, shells, and grid for a twenty millimetre cube with these settings, and they come to about two point seven cubic centimetres of plastic in the cube's eight, so about two-thirds of it is air. By estimate, walls take fifteen percent of the cube's volume, top and bottom seven, and infill twelve. The walls are the biggest share of the plastic, about forty-five percent, because they're the only part that's solid in all hundred layers. This is an estimate from the settings, not a slicer's output; real slicers overlap lines slightly and trim the infill path, so the slicer's own number will differ a little.

It also explains which settings make a part stronger. Most of a printed part's strength is in its shell, so for a part that has to take a load, more walls usually help more than more infill. Doubling the infill to thirty percent in this cube adds about a third more plastic, and the grid's lines move to three millimetres apart, but the shell the load mostly bears on stays the same.

### The seam.

Each wall loop has to start and end somewhere, and that point leaves a small mark: the seam. Bambu Studio's setting for it is the seam position, "the start position to print each part of outer wall", and the standard profile uses aligned: each layer's seam is placed above the last, so the marks form one neat vertical line on the part, rather than a scatter of blemishes. Rotating a part in the slicer, so that line falls on a corner or the back, hides it.

## Question three: what holds up an overhang?

The third question is the overhang problem: a layer needs plastic under it, and some surfaces have none.

Bambu Studio's support settings use a different convention from How F D M Printing Works, which matters when reading them. That article measured an overhang from vertical, as Bambu's datasheets do. The slicer's threshold angle measures the slope of the surface up from horizontal: its definition is "Support will be generated for overhangs whose slope angle is below the threshold." One surface has two numbers, and they always add up to ninety degrees.

The standard profile's threshold is thirty degrees of slope, which is sixty degrees from vertical. Anything leaning further than that gets support. That's a little more generous than P L A Basic's datasheet, which gives fifty-five degrees from vertical as the limit, so a surface between fifty-five and sixty degrees from vertical won't be supported by default, and may print a little rough.

Two more defaults matter here. Supports are off in the standard profile, so they have to be switched on for a model that needs them. And the support type is tree, auto: instead of a solid block under the overhang, the slicer grows thin branches up from the plate, that spread out to hold it. "Auto" means the slicer finds the overhangs itself; the manual types only support the areas you mark.

## From settings to G-code.

Once every layer's walls, shells, infill, and supports are planned, the slicer writes them out as G-code. It's the same language computer numerical control machines run, and a printer adds one more letter. A C N C router's G-code comes from the same kind of planning in reverse, deciding what a cutter takes away, instead of what a nozzle adds.

Printing moves are G one moves, with X and Y for where the nozzle goes, F for its speed in millimetres per minute, and E for the extruder: how far to push the filament during the move. A zero point four two by zero point two millimetre line needs about one millimetre of filament for every thirty-two millimetres of travel. So a straight thirty-two millimetre stretch of outer wall, at the profile's two hundred millimetres a second, would be: G one, X forty-two, Y twenty, E one point oh oh three, F twelve thousand. Thirty-two millimetres of outer wall: push one point oh oh three millimetres of filament, at two hundred millimetres a second.

The eh one mini's start-up G-code, the block Bambu Studio puts at the front of every print, sets the extruder to relative mode with M eighty-three, so each E is the amount to push during that move alone. Every line of a print is some version of that sentence: go here, this fast, pushing this much.

The profile sets a speed for each kind of line, and the differences show its priorities. The outer wall, the one you see, runs at two hundred millimetres a second; the inner wall behind it at three hundred; and sparse infill at two hundred and seventy, still within the plastic's limit: P L A's twenty-one cubic millimetres a second allows about two hundred and eighty for a line this size. The first layer runs at only fifty millimetres a second, so it has time to grip the plate, and travel moves, which extrude nothing, at seven hundred.

## Where you might have seen this.

A loaf of sliced bread is a slicer's first step done by hand: every slice is one layer's outline, and stacking them back up rebuilds the loaf. Corrugated cardboard is the second step: two thin flat sheets, with a sparse zig-zag between them, stiff and light, because almost all of it is air. A printed part with walls, shells, and fifteen percent infill is built on the same idea.

## Practice.

Five questions, using the standard profile's settings: zero point two millimetre layers, zero point four five millimetre infill lines, five top layers with a one millimetre minimum top thickness, a thirty degree support threshold, and thirty-two millimetres of line per millimetre of filament. Try each one before the answer.

Question one. How far apart are the grid's lines at thirty percent infill, instead of fifteen?

[pause 5]

Grid lines run in two directions, so each direction's lines are twice the line width, divided by the density, apart. At thirty percent: two times zero point four five, over zero point three: three millimetres, half the six of the default. Doubling the density halves the spacing.

Question two. Switch the cube to zero point one two millimetre layers, but keep five top layers. How thick is the top, and what does Bambu Studio do about it?

[pause 5]

Five times zero point one two is zero point six millimetres, thinner than the profile's one millimetre top shell thickness. Bambu Studio's rule is that when the layers come out "thinner than top shell thickness, the top shell layers will be increased", so it prints one millimetre over zero point one two, rounded up: nine top layers, one point oh eight millimetres. The minimum thickness keeps a fine-layer print from getting a thin, see-through top.

Question three. With supports switched on, does a surface leaning fifty degrees from vertical get support? One leaning sixty-five?

[pause 5]

Convert to slope from horizontal. Ninety minus fifty is forty degrees, which is above the thirty degree threshold, so no support; it's within P L A's fifty-five degree limit too. Ninety minus sixty-five is twenty-five degrees, below the threshold, so it gets support, which it needs: at sixty-five degrees from vertical, each line misses the one below entirely.

Question four. Write the G-code for a straight sixty-four millimetre line of outer wall at two hundred millimetres a second, ending at X seventy-four, Y twenty, with relative extrusion.

[pause 6]

E is sixty-four over thirty-one point nine, about two point oh oh seven millimetres of filament, and F is in millimetres per minute: two hundred times sixty, twelve thousand. So: G one, X seventy-four, Y twenty, E two point oh oh seven, F twelve thousand.

Question five. By the article's estimate, the default cube has about two point six five cubic centimetres of plastic, zero point nine two of it infill. How much plastic does it take at thirty percent infill, and roughly how much stronger will it be under a load on its sides?

[pause 5]

Doubling the density doubles the infill: two point six five plus zero point nine two, about three point five seven cubic centimetres, about thirty-five percent more plastic, and a longer print. It won't be anything like thirty-five percent stronger against a sideways load, because that load is carried mostly by the walls and shells, which haven't changed. A third wall loop is usually the better spend.

## Quick recap.

A slicer turns surfaces into moves: it cuts the model into layers, fills each one, and writes G-code.

Every layer is an outline: one flat cut every zero point two millimetres in the standard profile.

Shell outside, lattice inside: two wall loops, five solid top layers and three bottom, and fifteen percent grid infill.

A default cube is about two-thirds air, and the walls hold about forty-five percent of its plastic.

Support angles count from horizontal: the thirty degree threshold is sixty degrees from vertical. Supports are off until you turn them on.

And G-code adds E: G one moves carry how much filament to push, and the eh one mini runs them in relative mode.

[pause 1]

The slicer finds the overhangs, but which way up the part sits decides how many there are. Next comes Orientation and Supports: Choosing Which Way Up a Part Prints.

That's the end of Slicing.
