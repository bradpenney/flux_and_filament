---
title: Conductors, Insulators, and Semiconductors
source: src/content/electronics/conductors_and_insulators.md
---

Flux and Filament. Electronics, Circuit Foundations. Article one: Conductors, Insulators, and Semiconductors.

[pause 1]

Almost every wire in a house, a car, or a phone charger is copper. The contacts on a computer's memory slots, and on good audio connectors, are plated with gold. Silver conducts electricity better than either of them, and almost nothing is made of it.

Those three facts look like trivia, but each one follows from the same two questions about a material.

First: how many of its electrons are free to move?

Second: how far does each free electron get, before it bumps into something?

A material with plenty of free electrons, that travel a long way between collisions, is a good conductor. A material with almost no free electrons is an insulator. This article builds both questions from the atom up, then uses them to explain why the wire is copper, the contacts are gold, and the silver stays in the jewellery box.

## Inside the atom.

Both questions are about electrons, so the place to start is where electrons live.

Every atom has a small, heavy centre called the nucleus, made of positively charged protons and uncharged neutrons. Around the nucleus are negatively charged electrons, one for every proton, so the atom as a whole is electrically neutral. Opposite charges attract, and that attraction is what holds the electrons to their atom.

Atoms rarely stay alone. They bond together into molecules, groups of atoms that share or swap electrons: a water molecule is two hydrogen atoms bonded to one oxygen. An atom or molecule that has gained or lost an electron no longer balances its protons, so it carries an overall charge. That's an ion, and ions turn up again at the end of this article, as the reason salt water conducts.

The electrons sit in layers called shells. The inner shells sit close to the nucleus, and are held tightly. The outermost shell, the valence shell, sits farthest away, partly screened from the nucleus's pull by all the electrons underneath it. The electrons out there are the only ones that ever take part in electricity.

Valence electrons, then, are the electrons in an atom's outermost shell. They are the most loosely held, and they decide how the material behaves electrically: whether it conducts, insulates, or does something in between.

A copper atom has twenty-nine electrons, arranged in shells of two, eight, eighteen, and one. Silver has forty-seven, ending eighteen, eighteen, one. And gold has seventy-nine, ending thirty-two, eighteen, one. All three end the same way: with a single electron alone in the outer shell, far from the nucleus, and loosely held. In copper, the twenty-eight electrons underneath screen it from most of the nucleus's pull. That shared ending is the first clue.

## Question one: how many electrons are free?

Knowing where the loose electrons are, the next step is to see what happens when billions of atoms sit side by side in a solid.

In a metal, the atoms pack together so closely that each one's loose outer electron is no longer really attached to it. The electron drifts off, and is shared by the whole piece of metal. What's left is a fixed grid of positive atom cores, sitting in a "sea" of free electrons that wander through the entire block.

Copper gives up one electron per atom to that sea. A cubic metre of copper holds about eight point four seven times ten to the twenty-eighth free electrons: eighty-four point seven billion billion billion. Put a voltage across a copper wire, and the whole sea shifts along together. That shift is current.

An insulator works the opposite way. In glass, porcelain, rubber, or plastic, every outer electron is locked into a chemical bond holding two atoms together. None are left over to wander, so a voltage has almost nothing to push. Same voltage, two materials: in copper the free electrons drift together; in glass, every outer electron is already spoken for.

Valence electrons predict which way most materials fall. An atom with one loosely held valence electron makes a conductor: copper, silver, gold, aluminum. An atom with four bonded valence electrons, one occasionally shaken loose by heat, makes a semiconductor: silicon, germanium. And an atom whose valence electrons are all locked into bonds makes an insulator: glass, porcelain, rubber, plastic.

The rule of thumb is useful, and it's also where most explanations stop. It can't be the whole story, though. Copper, silver, and gold all have exactly one free electron per atom, yet silver conducts fifty percent better than gold. Something besides the count is at work.

## Question two: how far do they get?

Counting free electrons answers the first question. The second is about what happens to those electrons once they start moving.

A free electron doesn't glide through the metal unimpeded. The atom cores it passes are never perfectly still: they vibrate in place, and the hotter the metal, the harder they shake. Every so often an electron collides with a vibrating atom, or with an impurity, a stray atom of something else, and loses the progress the voltage gave it. Resistance is the sum of all those collisions.

A crowd crossing a room is a good picture of this. How many people reach the far wall each second depends on two things: how many people are crossing, and how often each one gets bumped, and has to start over. A big crowd in a room full of obstacles can move fewer people per second than a smaller crowd in a clear room.

Both factors can be measured for real metals. Here they are, each beside copper.

Silver has about seven-tenths of copper's free electrons, but each one travels about one and a half times as long between collisions. Its conductivity is a hundred and six percent of copper's.

Gold has almost exactly silver's count of free electrons, but its electrons collide as often as copper's. It finishes at sixty-nine percent: well behind both.

And aluminum breaks the simple rule outright. With three valence electrons, it has more than twice copper's free electrons, yet its electrons collide almost four times as often, so it conducts only sixty percent as well.

So silver wins overall by about six percent, trading electron count for longer trips. "One loose valence electron" is a good first answer to why copper, silver, and gold conduct, and an incomplete one. They are the best conductors because they combine a full sea of free electrons with unusually few collisions. Why their electrons collide so rarely comes from quantum mechanics, in a field called band theory, which is well beyond this article. The two-question picture is enough to predict how real conductors behave.

## Heat makes every metal worse.

The collision picture makes a prediction. Heat the metal, the atoms shake harder, collisions get more frequent, and resistance goes up. Metals do exactly that.

Copper's resistance rises by about zero point three nine percent for every degree Celsius. That sounds tiny until a wire warms up a lot. Take a ten metre run of household-size copper wire, fourteen gauge in the American Wire Gauge system, where a smaller number means a thicker wire. It measures about zero point oh eight one ohms at twenty degrees Celsius. Run enough current through it to warm it to seventy degrees, and it measures about zero point oh nine six ohms: close to twenty percent more.

That leads straight to a feedback loop. A wire carrying too much current heats up. The heat makes the atoms vibrate harder, which means more collisions, which raises the resistance. And more resistance turns even more of the current into heat. Each lap around the loop turns more of the current into heat, until, if nothing stops it, the insulation melts, or ignites. That loop is the reason wire sizes come with current ratings, covered in the safety section, below.

## Why the light comes on instantly.

The electron-sea picture raises an obvious question. If current is electrons moving through a wire, how fast are they actually going?

The answer is surprisingly slow. In a copper wire with a one square millimetre cross-section, carrying one amp, the electron sea drifts along at about seven hundredths of a millimetre per second. At that pace, a single electron would need almost four hours to travel one metre.

A light still comes on the instant the switch closes, because the wire is already full of electrons from end to end. A tube packed with marbles behaves the same way. Push one marble in at one end, and a marble drops out of the far end at the same moment, even though no single marble moved more than a fraction of a millimetre. What travels quickly is the push, not the electrons. That push races along the wire at a large fraction of the speed of light, while the electrons themselves barely creep.

This is the deeper meaning of the definition in What Is Electricity: current is the flow of charge, and in a metal, that flow is the whole electron sea shifting together, not individual electrons sprinting from the battery to the bulb.

## Insulators: every electron spoken for.

Conductors are only useful because insulators keep current where it belongs. Every wire is a conductor wrapped in an insulator.

In an insulator, the outer electrons are all locked into the chemical bonds that hold the material together. Glass and porcelain are built from silicon and oxygen atoms, bonded tightly in every direction. Plastics and rubber are long chains of carbon atoms, each bond holding its electrons firmly. With no free electrons to push, a voltage produces almost no current.

The difference between a conductor and an insulator is not small. Resistivity is the resistance of a standard one metre cube of a material. Copper's is one point six eight times ten to the minus eighth ohm metres. Ordinary glass sits somewhere from ten to the ninth, to ten to the thirteenth. And fused quartz is about seven point five times ten to the seventeenth. Quartz resists current roughly forty-five million billion billion times as strongly as copper: about twenty-five powers of ten apart, with semiconductors in the gap between. Few physical quantities span a range like that.

Air is an insulator too, which is why the two prongs of a plug can sit a few millimetres apart without current jumping between them. But every insulator has a limit. Push the voltage high enough, and the electric force tears electrons out of their bonds, the material suddenly conducts, and current arcs through it. Dry air gives way at roughly three thousand volts per millimetre. A spark from a doorknob is a small example of air breaking down. Lightning is the same thing on a massive scale.

## Semiconductors: the in-between.

Between conductors and insulators sits a third family, and it's the one every modern electronic device is built from.

Silicon has four valence electrons. In a silicon crystal, each atom shares one electron with each of its four neighbours, so every outer electron is locked into a bond, just as in an insulator. The difference is that silicon's bonds are weak enough for ordinary heat to break a few of them. At room temperature, a small number of electrons shake loose, and silicon conducts a little.

That gives semiconductors a behaviour that's the opposite of metals. In a metal, the count of free electrons is fixed, and heat only adds collisions, so resistance rises. In a semiconductor, heat frees more electrons, and the extra free electrons far outweigh the extra collisions, so resistance falls as temperature rises. Silicon's resistance drops by about seven percent per degree Celsius: nearly twenty times as fast as copper's rises. The same heat, opposite results. Copper gains a few percent; a semiconductor thermistor loses most of its resistance.

That property is exactly how many thermistors work. Their resistance falls sharply and predictably as they warm, which turns temperature into something a circuit can measure.

Semiconductors become far more useful when engineers add a pinch of a different element on purpose, a process called doping. A few atoms with five valence electrons, like phosphorus, add spare free electrons. A few atoms with three, like boron, leave gaps where an electron is missing: holes. Joining the two kinds of silicon is how diodes and transistors are made, and Diodes and L E Ds picks up the story at that junction.

## Choosing a conductor.

Back to the opening puzzle. Conductivity is only one factor when a material gets picked. Cost, weight, and how the surface behaves in air matter just as much. Each metal wins on a different question.

Copper is the default conductor, for wire, cable, and the traces on circuit boards. It has ninety-four percent of silver's conductivity, at a small fraction of the price. The catch: its surface slowly oxidizes in air, which matters at contacts that must make a clean connection for years.

Silver is the best conductor of any element at room temperature, but only about six percent better than copper. It costs far more, and it tarnishes, as sulphur in the air forms a dark film on its surface. It shows up as plating on some high-end connectors and relay contacts, almost never as solid wire.

Gold is the contact metal, because it doesn't corrode or tarnish at all. It has only sixty-nine percent of copper's conductivity, and it's too costly to use in bulk. But a plating thinner than a hair, on a copper contact, keeps the connection clean for decades, and in a contact, a clean surface matters more than a few percent of conductivity.

And aluminum is the conductor for long overhead power lines. It has sixty percent of copper's conductivity, but copper is more than three times as heavy. For the same weight of metal, aluminum carries about twice the current. On a line stretched between towers, weight is everything, so aluminum wins. Inside equipment, where space matters more than weight, copper wins.

That's the opening puzzle solved. The wire is copper because copper scores almost as high as silver on both questions, at a fraction of the cost. The contacts are gold because gold's surface stays clean. Silver wins on conductivity alone, and conductivity alone rarely decides anything.

## Safety: insulation has limits.

Everything above has a safety side, because the same physics that makes a good conductor makes a dangerous one.

Insulation is only rated for so much. An insulator stops current only up to its breakdown voltage, and only while it's intact and dry. Cracked, scorched, or wet insulation can conduct at voltages it would normally block. Never trust damaged insulation on anything connected to mains power. A wall outlet in Canada supplies a hundred and twenty volts AC, which can kill. Replace the cable, instead of taping it.

Heat is the other way insulation fails, and an overloaded wire supplies the heat itself. The heat feedback loop is why every wire size has a maximum current. A wire that's too thin for the current it carries runs hot, its resistance climbs, and it runs hotter still, until the insulation melts or catches fire. When a project draws real current, motors, heaters, L E D strips, check the wire's rating before powering up.

The human body is a conductor, too, though not in the way metal is. The body has no electron sea. It conducts because it's mostly salt water, and dissolved salt splits into charged particles called ions, that can carry current. Pure water is actually a poor conductor; the salts dissolved in tap water, sweat, and the body are what make them conduct. That's why wet skin is so much more dangerous than dry skin, worked through with real numbers in What Is Electricity.

## Practice.

Five quick questions. Try each one before the answer.

Question one. A copper disc the size of a penny, and a glass rod of the same size, are each connected across a nine volt battery. Explain, in terms of electrons, why current flows through one, and not the other.

[pause 5]

Copper's outer electron leaves its atom, and joins a sea of free electrons shared by the whole disc, so the battery's voltage has something to push: the whole sea shifts, and that's current. In glass, every outer electron is locked into a chemical bond between silicon and oxygen atoms. There are essentially no free electrons, so the voltage has almost nothing to move, and almost no current flows.

Question two. Aluminum ends up with more than twice copper's free electrons per cubic metre. Why is it still the worse conductor?

[pause 5]

Conductivity depends on two things: how many electrons are free, and how far each one gets between collisions. Aluminum wins the first question by about two times, but its electrons collide almost four times as often as copper's. Multiply the two effects, and aluminum ends up at about sixty percent of copper's conductivity. Counting valence electrons alone predicts the wrong answer.

Question three. A copper wire measures zero point five oh ohms at twenty degrees Celsius. Its resistance rises by about zero point three nine percent per degree. What does it measure at sixty degrees? And why would a silicon sample move in the opposite direction?

[pause 8]

The temperature rises by forty degrees, so the resistance rises by about forty times zero point three nine percent: fifteen point six percent. That brings it to about zero point five eight ohms. In copper, the number of free electrons is fixed, so heat only adds collisions, and resistance goes up. In silicon, heat breaks bonds and frees more electrons. The extra free electrons outweigh the extra collisions, so silicon's resistance goes down as it warms.

Question four. Electrons in a household wire drift at a fraction of a millimetre per second. Why does a lamp three metres from the switch light the moment the switch is flipped?

[pause 5]

The wire is already full of free electrons along its whole length. Closing the switch lets the voltage push on the entire electron sea at once, so electrons start moving through the lamp immediately, the same way a tube packed with marbles pushes one out the far end the moment one goes in. The push travels at a large fraction of the speed of light; the individual electrons barely move.

Question five. Gold conducts worse than copper. Why do so many connectors use gold-plated contacts anyway?

[pause 4]

At a contact, the surface matters more than the bulk metal. Copper's surface oxidizes in air, and that oxide film adds resistance right where two parts touch, which can make a connection flaky over the years. Gold doesn't corrode at all, so a very thin gold plating keeps the contact surface clean for decades. The slightly lower conductivity is irrelevant in a layer that thin.

## Quick recap.

Valence electrons are the outermost electrons of an atom, the most loosely held. They decide whether a material conducts.

In a conductor, loose outer electrons join a shared sea that a voltage can push. Copper, silver, gold, aluminum.

In an insulator, every outer electron is locked into a chemical bond. Glass, porcelain, rubber, plastic, and air, until it breaks down.

In a semiconductor, the bonds are weak enough for heat to free a few electrons. Silicon, germanium. Resistance falls as it warms.

The two questions: how many electrons are free, and how far each one gets between collisions. Good conductors win on both.

And temperature. In metals, heat means more collisions, so resistance rises. In semiconductors, heat frees electrons, so resistance falls.

[pause 1]

With the electron sea in mind, What Is Electricity puts numbers on it: voltage as the push, current as the flow, resistance as the collisions, and Ohm's Law tying all three together.

That's the end of Conductors, Insulators, and Semiconductors.
