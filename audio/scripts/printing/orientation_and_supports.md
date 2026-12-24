---
title: "Orientation and Supports: Choosing Which Way Up a Part Prints"
source: src/content/printing/orientation_and_supports.md
---

Flux and Filament. Three D Printing, Printing Basics. Article four: Orientation and Supports. Choosing Which Way Up a Part Prints.

[pause 1]

Bambu Studio has a button that turns a part to the "best" way up on its own. Press it on a shelf bracket, and it will usually choose well for printing: few overhangs, and a broad base on the plate. It can't choose for the shelf. Its documentation lists what it weighs, and the load the part will carry isn't on the list.

That gap is the idea this article follows. Orientation is the one setting decided before any slicing, and it decides four things at once: where the part is strong, what needs support, how well it holds the plate, and which faces come out clean. A slicer can judge three of them; only the person printing knows the fourth. The article weighs all four, then looks at the supports that orientation can't avoid.

## Idea one: four things orientation decides.

Turning a part on the plate changes four outcomes together, and they often disagree.

Strength. A part is weakest between layers, and the rule that follows is to lay a part so its load runs along the layers.

Supports. Any surface sloping less than Bambu Studio's support threshold needs support under it, which costs plastic and time, and marks the face it touches.

Plate contact. A broad, stable base holds the plate through the whole print. A tall part on a narrow base can be knocked loose as the nozzle moves.

And appearance. The faces that touch supports, and to a lesser degree the face on the plate, come out different from the rest. A face shown to the world should face up, or out.

The shelf bracket, an L with two forty millimetre legs, shows the trade, printed three ways. Standing as it hangs, the shelf leg sticks out at the top: it needs support under it, and the load pulls the corner apart across the layers. Lying on its side, the L's outline is flat in every layer: no support, and the load runs along the layers. That's the strong way. And upside down, with the shelf leg on the plate: no support, and the most contact with the plate, but the load still bends the corner across the layers. Judged on printability alone, the last two are close. Judged on the shelf, only the one lying on its side will do.

## Idea two: what auto-orient weighs.

With the four outcomes in mind, Bambu Studio's two orientation tools make sense, along with what they leave out. Lay on Face offers candidate faces on the model; click one, and it goes down on the plate. Auto orientation is, in Bambu's words, "the automatic version" of it, choosing the face itself. Its documentation lists what it compares.

Overhang area, kept small, "because overhangs need support, and supports can damage the interface surface".

Bottom area, kept large, so the part sticks to the plate.

The convex hull of the bottom points, kept large, for stability: a trapezoid, as Bambu puts it, belongs on its wide base.

And appearance area, so supports stay off surfaces that will be seen.

Every item is about printing the part well. Strength isn't there, because a mesh doesn't say where its load will be. The documentation also warns that it can misjudge bridges, which need no support despite their steep angle. So auto orientation is a good first suggestion for a part that only has to look right, and a part that has to carry a load should be turned by hand, with Lay on Face if that helps.

## Idea three: the supports that remain.

Some parts need support whichever way up they go. Bambu's documentation describes what a support is made of, and the trade every support setting makes.

A support has a sparse base and, on top, a few dense interface layers facing the part. Between the interface and the part is a gap, the top Z distance, and it decides how the face above the support comes out. With supports printed in the same filament as the part, Bambu advises about zero point two millimetres, warning that a gap of zero makes the support "really hard to remove". A bigger gap comes off more easily, with a rougher face, and a smaller one gives a better face that is harder to remove. Only a dedicated support filament allows a gap of zero with easy removal, and that needs a printer set up to switch filaments mid-print.

Two more choices, from the same documentation.

Tree or normal. Normal supports project the overhang straight down to the plate, as a block. Tree supports grow branches up from the plate that spread out to hold the overhang, steered away from the part on the way. The standard profile uses tree supports.

And bridges. A span held at both ends doesn't need support, "because the two ends of the extrusion lines are well supported". Tree supports have a Max bridge length; a bridge longer than that gets support only at points along it. How long a span a filament can bridge varies; for P L A Basic, Bambu's datasheet gives thirty millimetres.

## Idea four: painting supports on and off.

When the automatic supports are almost right, Bambu Studio lets you correct them by hand, instead of changing the threshold for the whole part. Its support painting tool marks areas on the model as enforcers, where support is added, or blockers, where it isn't. The documentation adds that, since version one point ten, painting enforcers on the vertical faces of tall, thin parts can help keep them from collapsing during the print. A support blocker can also be added as a shape, such as a cube, placed over the area to keep clear.

So the order of work is: choose the orientation for the part's purpose, let the slicer find the overhangs that remain, then paint in or out what it got wrong.

## Where you might have seen this.

Woodworkers make the same choice when they lay a part out on a board: which way the grain runs. Wood splits along its grain far more easily than it breaks across it, so a part that has to take a load is laid out with the grain running the way the load pulls. A print's layers are its grain, and choosing the orientation is choosing how to lay it out.

## Safety: removing supports.

Supports are snapped and pried off, which is where most printing cuts happen.

Pull supports away from your hands. Use pliers or a flat tool, and push or pull supports away from your body, and your other hand: P L A breaks into sharp edges. Wear eye protection when snapping large supports, since pieces can fly. Bambu also notes that supports are easiest to remove within a couple of hours of printing, before damp air softens and bonds some materials, especially nylons, and water-soluble supports.

## Practice.

Four questions on choosing which way up a part prints. Try each one before the answer.

Question one. A phone stand only has to sit on a desk and look good. A hook will hold a two kilogram bag. For which is Bambu Studio's auto orientation a sound choice, and why not the other?

[pause 4]

The phone stand. Auto orientation weighs overhang area, bottom area, stability, and appearance, all printability concerns, which is all the stand needs. The hook carries a load, and auto orientation doesn't consider strength: turn it by hand, so the load runs along the layers.

Question two. A P L A part's supported face comes out rough, with sagging lines. The supports are in the same P L A, with the top Z distance at zero point three millimetres. What two settings could you try, and what does each cost?

[pause 5]

Reduce the top Z distance toward Bambu's suggested zero point two millimetres: a better face, but the support is harder to remove. Or add top interface layers: a denser platform under the face, which Bambu says improves the supported area's quality, at the cost of a little more plastic. Better still, if the part allows, turn it so that face doesn't need support at all.

Question three. A part has a fifty millimetre horizontal span between two walls, printed in P L A Basic, with tree supports and a max bridge length of ten millimetres. What does the slicer do with the span?

[pause 4]

It's longer than the max bridge length, so Bambu Studio divides it into equal segments, and supports only the contact points along it, not the whole underside. P L A Basic's datasheet gives thirty millimetres of bridging, so the span would be too long to bridge unaided anyway.

Question four. A rectangular box with an open top, and walls two millimetres thick, will hold pens on a desk. It can print open side up, or open side down. Which, and why?

[pause 4]

Open side up. The floor goes on the plate, so the walls rise straight up, with no overhangs, and need no support; the inside floor is a top surface, and comes out clean. Open side down, the floor would be a two millimetre ceiling printed over the box's whole interior, which needs support inside it, or a bridge the full width of the box, and the inside surface would be rough.

## Quick recap.

Four outcomes: orientation sets strength, supports, plate contact, and which faces come out clean, all at once.

Strength is yours to judge: lay the part so its load runs along the layers. The slicer doesn't know where the load is.

Auto orientation weighs overhang area, bottom area, stability, and appearance; not strength, and it can misjudge bridges. Lay on Face sets a chosen face down.

Support anatomy: a sparse base, dense interface layers, and a top Z distance gap: about zero point two millimetres in the same filament, and zero only with support filament.

And bridges and painting: spans held at both ends need no support, up to the max bridge length. Paint enforcers and blockers to correct the automatic supports.

[pause 1]

With the part turned and the supports set, the file is ready to print. Next comes First Print and Calibration: The Layer That Decides Everything.

That's the end of Orientation and Supports.
