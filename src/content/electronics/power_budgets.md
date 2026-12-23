---
date: "2026-12-24 05:00"
title: "Power Budgets: Adding Up What a Project Draws"
description: "Listing every load's current, checking it against each limit on the way (USB, an Uno's regulator, the chip), and turning milliamp-hours into run time."
heading: "Power Budgets"
level: Intermediate
section: electronics
deck:
  file: /downloads/electronics/power_budgets.apkg
  cards: 12
  blurb: "Adding up every load's current, checking it against each limit on its path, and estimating run time."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *Electronics*, in *Power*, beside the cards from any other article you've added."
---

:::about
The third article in **Power**, after [Voltage Regulators](/electronics/voltage_regulators/). It uses capacity from [Cells and Batteries](/electronics/batteries/), regulator heat from [Voltage Regulators](/electronics/voltage_regulators/#every-volt-removed-becomes-heat), and the Arduino Uno R3 from [Microcontrollers](/electronics/microcontrollers/). The limits come from Arduino's Uno documentation and datasheet, Microchip's ATmega328P datasheet, MaxLinear's SPX1117 regulator datasheet, and the USB 2.0 power rules.
:::

A project that works on the bench for ten minutes can still be underpowered. The board resets when a relay clicks, the regulator is too hot to touch, or a battery meant for a month is flat in a week. Each of these is a sum that nobody did: add up what every part draws, then check the total against each thing the current passes through on its way.

That sum is a **power budget**, and it has three steps:

1. **List every load and its current.** From the datasheet, or from a meter, for each supply rail.
2. **Check every limit on the path.** A USB port, a fuse, a regulator's heat and the chip itself each have a ceiling, and the lowest one wins.
3. **Turn the average into run time.** A battery's capacity divided by the average current, where the time spent asleep often matters more than the time awake.

## Idea One: List Every Load

Start with a list of everything that draws current, and where its current comes from. A **rail** is one supply voltage shared by several parts, such as the Uno's 5 V pin; each rail gets its own column of numbers.

For each part, find two currents:

- **Typical** — what it draws doing its job. An LED's current is set by its resistor, as [Diodes and LEDs](/electronics/diodes_and_leds/#sizing-an-led-resistor) works out: 14 mA for a red LED through 220 Ω on a 5 V pin.
- **Peak** — the most it can draw. For most parts it's near the typical figure. For motors it isn't: [DC Motors](/electronics/dc_motors/#idea-one-voltage-sets-speed-load-sets-current) shows a motor drawing its **stall current** at start-up and whenever it jams, many times its running current.

Datasheets give a part's own current. A whole board, with its power LED, its USB chip and its regulator, rarely has a published figure, so measure it: a meter in series with the supply, as [Current](/electronics/current/#measuring-current) shows. Then add.

<figure>
  <img src="/images/electronics/power_budgets/budget.svg" alt="Two bar charts for one project. Through the ATmega328P chip: four LEDs at 14 milliamps each, 56 milliamps against the chip's 200 milliamp maximum, 28 percent. From the 5 volt rail: the board itself at an example reading of 50 milliamps, the LEDs at 56 and a relay coil at 71.4, 177.4 milliamps against the 500 milliamps of a USB port and the Uno's polyfuse, 35 percent. The relay coil is fed through a transistor, so it counts against the rail but not the chip." width="900" loading="lazy">
  <figcaption>The same project, budgeted twice: once for what passes through the chip, once for what the rail supplies.</figcaption>
</figure>

The example above is an Uno on USB lighting four red LEDs and switching one relay module. Its loads:

| Load | Current | Where it comes from | Source |
|---|---|---|---|
| The board itself | 50 mA | the 5 V rail | an example meter reading; measure yours |
| Four red LEDs | 4 × 14 = 56 mA | four pins, so through the chip | [Diodes and LEDs](/electronics/diodes_and_leds/#sizing-an-led-resistor) |
| Relay coil | 71.4 mA | the 5 V rail, through a transistor | Songle SRD-05VDC-SL-C, via [Relays](/electronics/relays/) |
| **Total on the rail** | **177.4 mA** | | |

The relay coil shows why the budget is split. Its current flows from the 5 V rail through a transistor, so it counts against the rail but never passes through the chip; the pin only supplies the transistor's small base current. The LEDs are fed by pins, so they count against both.

A motor gets its own rail. A 12 V motor with a 4 Ω winding stalls at 3 A, a practice question in [DC Motors](/electronics/dc_motors/), six times everything a USB port may supply. Its supply is sized for that peak, and only its driver's logic side joins the 5 V budget.

## Idea Two: Check Every Limit on the Path

Current reaches a part through a chain, and each link has its own ceiling. On an Uno R3, the published ones are:

| Limit | Rating | Source |
|---|---|---|
| A USB 2.0 port | 100 mA until the device is configured, then up to 500 mA | USB 2.0 specification |
| The Uno's USB polyfuse | breaks the connection above 500 mA | Arduino's Uno Rev3 page |
| One ATmega328P pin | 20 mA recommended, 40 mA absolute maximum | Arduino; ATmega328P datasheet |
| All of the ATmega328P | 200 mA through its VCC and GND pins, absolute maximum | ATmega328P datasheet |
| The Uno's 3V3 pin | 50 mA | Arduino's Uno Rev3 page |
| The Uno's 5 V regulator | 800 mA, if it stays cool enough | SPX1117 datasheet |

A **polyfuse** is a resettable fuse: it heats up and turns high-resistance when too much current flows, then recovers once the overload is gone. [Open Circuits, Short Circuits, and Fuses](/electronics/open_short_fuses/) covers fuses in general. Arduino fitted this one to protect the computer's USB port, and it's why an overloaded Uno on USB goes dark and then comes back.

### The Regulator's Limit Is Heat

Powered from the barrel jack or Vin, the Uno's 5 V comes from an SPX1117 linear regulator. Its datasheet rates it for 800 mA, but as [Voltage Regulators](/electronics/voltage_regulators/#every-volt-removed-becomes-heat) explains, a linear regulator turns every volt it removes into heat: P = (V<sub>in</sub> − 5 V) × I. Its junction must stay at or below 125 °C, so in a 25 °C room it can shed 100 °C ÷ θ<sub>JA</sub>, where θ<sub>JA</sub> is the junction-to-air thermal resistance in degrees per watt.

That figure depends on the copper around the part. The datasheet measured 46 °C/W on a board with 2,500 mm² of copper on each side, and 72 °C/W with 900 mm². An Uno's regulator sits somewhere in that range, so the honest answer is a band:

<figure>
  <img src="/images/electronics/power_budgets/regulator.svg" alt="A chart of the current the Uno's SPX1117 regulator can supply before its junction passes 125 degrees, against input voltage from 7 to 12 volts, in a 25 degree room. Two falling curves bound a shaded band: with the datasheet's best copper area, 46 degrees per watt, it can give its full 800 milliamps up to about 7.7 volts, 543 milliamps at 9 volts and 310 at 12. With little copper, 72 degrees per watt, 348 milliamps at 9 volts and 199 at 12." width="900" loading="lazy">
  <figcaption>The higher the input voltage, the less current the regulator can give before it overheats.</figcaption>
</figure>

At 9 V in, the regulator drops 4 V, and 2.17 W ÷ 4 V ≈ 543 mA at best, 1.39 W ÷ 4 V ≈ 348 mA at worst. At 12 V it drops 7 V: 199 to 310 mA. That's why Arduino recommends 7 to 12 V and warns that above 12 V the regulator may overheat, and why a 12 V adapter can't run much from the 5 V pin. For more current at 5 V, feed the loads from a separate 5 V supply, or use a switching regulator, which wastes far less.

The Uno budget passes every check: 56 mA through the chip against 200, and 177.4 mA on the rail against the 500 mA from USB. The same project on a 12 V adapter would be close to the regulator's lower edge, and in a closed box above it.

## Idea Three: Average Current Sets Battery Life

A battery's run time is its capacity divided by the **average** current, the idea [Current](/electronics/current/#capacity-is-current-time) introduces. A project that wakes, measures and sleeps doesn't draw one steady current, so the average comes from weighting each current by the time spent at it:

```text title="Average current over one cycle"
average = (I_awake × t_awake + I_asleep × t_asleep) ÷ (t_awake + t_asleep)
```

Take a logger that wakes for 1 second each minute at 20 mA, and compare two sleep currents:

<figure>
  <img src="/images/electronics/power_budgets/duty.svg" alt="Two current-against-time plots over two minutes. In both, the circuit wakes for 1 second each minute at 20 milliamps. In the first it sleeps at 0.1 milliamps, the average is 0.43 milliamps, and a 2,000 milliamp-hour battery lasts about 193 days. In the second it sleeps at 10 milliamps, the average is 10.2 milliamps, and the same battery lasts about 8 days." width="900" loading="lazy">
  <figcaption>Illustrative numbers. Awake for 1 second in 60, the sleep current is most of the budget.</figcaption>
</figure>

- **Asleep at 0.1 mA:** (20 × 1 + 0.1 × 59) ÷ 60 ≈ 0.43 mA. A 2,000 mAh battery lasts about 4,630 hours, roughly **193 days**.
- **Asleep at 10 mA:** (20 × 1 + 10 × 59) ÷ 60 ≈ 10.2 mA. The same battery lasts about 197 hours, roughly **8 days**.

The awake second is the same in both. The difference is what the circuit draws the other 59 seconds, and on an Uno that floor isn't set by the ATmega328P: its datasheet gives a typical 0.1 µA in its deepest sleep at 3 V, but the board's power LED, USB chip and regulator are still powered while it sleeps. Measure the whole board asleep before trusting a battery estimate.

Treat the result as an upper bound. [Cells and Batteries](/electronics/batteries/#capacity-how-much-charge-and-how-fast) shows a cell's usable capacity falling as the current rises, and a regulator stops working when the battery sags below its dropout, well before the capacity is used up.

## Where You Might Have Seen This

The USB socket on a phone's wall adapter is usually a **dedicated charging port**, a USB port with no data, defined by the USB Battery Charging specification. That specification lets a charging port supply up to 1.5 A, three times the 500 mA of a configured USB 2.0 port on a computer. A bench supply's current limit, from [Bench Power Supplies](/electronics/tools/bench_power_supply/), is a budget enforced by the supply itself.

## Safety: Size for the Peak, Fuse the Battery

A budget built on typical currents can still be overloaded by a peak. Size wires, connectors and supplies for the worst case: a motor's stall current, every LED lit at once. A part run over its limit gets hot before it fails, and a linear regulator near its limit can be hot enough to burn a finger.

A battery has no current limit of its own beyond its internal resistance, so a short across a large one can melt wire. [Open Circuits, Short Circuits, and Fuses](/electronics/open_short_fuses/#the-fuse-a-planned-weak-link) puts the fuse as close to the source as possible, in the positive lead, rated so the normal current is no more than about 75% of its rating; the budget gives that current. Treat lithium cells with the care [Cells and Batteries](/electronics/batteries/#safety-lithium-ion-needs-respect) describes.

## Practice

Four questions on budgets, limits and run time.

::::question[1. Adding the Rail]{collapsed}
An Uno on USB measures 45 mA on its own. It drives two relay modules (71.4 mA coils, through transistors) and six red LEDs at 14 mA each from pins. What does the 5 V rail supply, and what passes through the chip?

:::tip[Solution]{collapsed}
Rail: 45 + 2 × 71.4 + 6 × 14 = 45 + 142.8 + 84 = **271.8 mA**, inside USB's 500 mA. Chip: only the LEDs, **84 mA**, inside its 200 mA maximum, and 14 mA per pin is inside the 20 mA recommendation.
:::
::::

::::question[2. The 3.3 V Sensor Board]{collapsed}
A sensor module needs 3.3 V and draws 80 mA while it transmits. Can it run from the Uno's 3V3 pin?

:::tip[Solution]{collapsed}
**No.** Arduino rates the 3V3 pin for **50 mA**, and 80 mA is over it. Give the module its own 3.3 V regulator fed from the 5 V rail, and add its current to the 5 V budget.
:::
::::

::::question[3. The 12 V Adapter]{collapsed}
A project needs 350 mA at 5 V. Can the Uno's regulator supply it from a 12 V adapter? From 9 V?

:::tip[Solution]{collapsed}
At 12 V: (12 − 5) × 0.35 = **2.45 W**, over even the best case of 2.17 W, so **no**. At 9 V: 4 × 0.35 = **1.4 W**, a hair over the 1.39 W of the little-copper case and well under the 2.17 W of the best one; it's marginal, and in a warm enclosure it fails. Use a separate 5 V supply for the loads.
:::
::::

::::question[4. Run Time]{collapsed}
A logger draws 30 mA for 2 seconds every 5 minutes and 0.5 mA the rest of the time. How long does a 2,000 mAh battery last, at best?

:::tip[Solution]{collapsed}
One cycle is 300 s: (30 × 2 + 0.5 × 298) ÷ 300 = (60 + 149) ÷ 300 ≈ **0.70 mA** average. 2,000 ÷ 0.70 ≈ 2,870 hours, about **120 days**, as an upper bound. Most of the average is the sleep current: 149 of the 209 mA·s each cycle.
:::
::::

## Quick Recap

:::recap
- **Power budget**
  Every load's current, per rail, checked against every limit on its path. The lowest limit wins.
- **Typical and peak**
  Budget the typical for heat and run time; size wires, supplies and fuses for the peak, such as a motor's stall.
- **Chip vs rail**
  Pin-fed loads count against the chip (40 mA a pin, 200 mA total); transistor-fed loads count only against the rail.
- **USB**
  100 mA until configured, then 500 mA on USB 2.0. The Uno's polyfuse breaks above 500 mA.
- **Uno 3V3**
  50 mA.
- **Linear regulator**
  P = (V<sub>in</sub> − V<sub>out</sub>) × I. The Uno's SPX1117: about 200–310 mA at 12 V in, 350–540 mA at 9 V, in a 25 °C room.
- **Run time**
  Capacity ÷ average current, an upper bound. In a mostly-sleeping project, the sleep current dominates.
:::

::flashcards

## What's Next

Measuring a whole board's current, asleep and awake, is a job for a meter in series: **[Using a Multimeter](/electronics/tools/multimeter/)** covers the current jacks and the fuse behind them. On the bench, **[Bench Power Supplies](/electronics/tools/bench_power_supply/)** sets a current limit a little above the budget, so a mistake stops at the limit instead of a hot part.

## Further Reading

**Official Documentation**

- [Arduino Uno Rev3 (archived board page)](https://web.archive.org/web/20170102191554/https://www.arduino.cc/en/Main/arduinoBoardUno) — the polyfuse, the 7–12 V recommendation and the 50 mA 3V3 limit
- [Arduino Uno R3 datasheet (PDF)](https://docs.arduino.cc/resources/datasheets/A000066-datasheet.pdf) — the board's ratings and the SPX1117 regulator
- [Microchip ATmega328P datasheet (PDF)](https://ww1.microchip.com/downloads/aemDocuments/documents/MCU08/ProductDocuments/DataSheets/ATmega48A-PA-88A-PA-168A-PA-328-P-DS-DS40002061B.pdf) — absolute maximum currents and sleep-mode supply current
- [MaxLinear SPX1117 (PDF)](https://www.maxlinear.com/ds/spx1117.pdf) — 800 mA, dropout, and thermal resistance by copper area

**Background**

- [USB hardware: Power](https://en.wikipedia.org/wiki/USB_hardware#Power) — unit loads, the 500 mA and 900 mA limits, and Battery Charging

**Related Articles**

- [Cells and Batteries](/electronics/batteries/) — capacity, and why it falls at higher currents
- [Voltage Regulators](/electronics/voltage_regulators/) — why a linear regulator heats, and what a switching one costs
- [DC Motors](/electronics/dc_motors/) — stall current and sizing a motor's supply
