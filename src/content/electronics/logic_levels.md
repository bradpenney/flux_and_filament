---
date: "2026-12-23 16:00"
title: "3.3 V and 5 V: Connecting Parts That Run at Different Voltages"
description: "Input thresholds and noise margins, what 5 V does to a 3.3 V pin through its clamp diodes, and choosing a divider, a buffer or a MOSFET shifter to join them."
heading: "3.3 V and 5 V"
level: Intermediate
section: electronics
deck:
  file: /downloads/electronics/logic_levels.apkg
  cards: 12
  blurb: "Thresholds and noise margins, absolute maximums and clamp diodes, and which level translator suits which signal."
  detail: "12 concept cards. They join your *Flux & Filament* deck under *Electronics*, in *Communication*, beside the cards from any other article you've added."
---

:::about
The fourth article in **Communication**, after [SPI](/electronics/spi/). It uses the input thresholds from [Digital Pins](/electronics/digital_io/), the divider from [The Voltage Divider](/electronics/voltage_divider/), the MOSFET from [Transistors](/electronics/transistors/#field-effect-transistors-controlled-by-voltage), and the open-drain lines from [I²C](/electronics/i2c/). The figures come from the datasheets for Microchip's ATmega328P, Espressif's ESP32, Raspberry Pi's RP2040 and RP2350, and the TI and onsemi parts named below.
:::

An Arduino Uno runs at 5 V. The ESP32, the Raspberry Pi Pico and a great many sensor boards run at 3.3 V. Wire one straight to the other and each direction has its own problem: the 5 V side may not be guaranteed to read the 3.3 V side's HIGH, and the 3.3 V side may be fed more voltage than its pins are rated for. [Serial Communication](/electronics/serial_communication/#voltage-levels) met both on one pair of wires; this article is the general method.

Three ideas cover it:

1. **A HIGH has to clear the receiver's threshold.** Compare the lowest HIGH the driver guarantees with the lowest voltage the receiver guarantees to read as HIGH. The difference is the noise margin, and it has to be positive.
2. **Every pin has a ceiling.** On most chips it's the supply plus a few tenths of a volt. Above it, the pin's protection diodes conduct, and current flows into a supply rail that was never meant to take it.
3. **Translate with the part that fits the signal.** A divider for slow one-way lines, a buffer chip for fast ones, and a MOSFET shifter for two-way open-drain buses such as I²C.

## Why There Are Two Voltages

Lower supply voltages arrived for power. Most chips are built from CMOS logic, and Wikipedia's [CMOS](https://en.wikipedia.org/wiki/CMOS) article gives the power it spends switching as P = αCV²f: the activity factor α, times the capacitance being charged, times the supply voltage squared, times the frequency. At the same capacitance and frequency, a chip at 3.3 V spends (3.3 ÷ 5)² ≈ 0.44 of the switching power it would at 5 V, a saving of more than half. The 5 V parts didn't go away, so mixed systems are normal.

## Idea One: A HIGH Has to Clear the Threshold

Every digital datasheet gives four voltages, and joining two chips means comparing the driver's two with the receiver's two:

- **V<sub>OH</sub>** — the lowest voltage the driver guarantees when it outputs HIGH.
- **V<sub>OL</sub>** — the highest voltage it guarantees when it outputs LOW.
- **V<sub>IH</sub>** — the lowest voltage the receiver guarantees to read as HIGH.
- **V<sub>IL</sub>** — the highest voltage it guarantees to read as LOW.

Between V<sub>IL</sub> and V<sub>IH</sub> is the band [Digital Pins](/electronics/digital_io/#on-off-and-nothing-in-between) calls not guaranteed. A connection is guaranteed to work when the driver's HIGH is above the receiver's V<sub>IH</sub> and its LOW is below the receiver's V<sub>IL</sub>. How far above and below is the **noise margin**: V<sub>OH</sub> − V<sub>IH</sub> for a HIGH, V<sub>IL</sub> − V<sub>OL</sub> for a LOW. Noise on the wire has to exceed the margin before a bit can be misread.

| | ATmega328P at 5 V (Uno) | ESP32 at 3.3 V | RP2040 at 3.3 V (Pico) |
|---|---|---|---|
| Reads HIGH at or above (V<sub>IH</sub>) | 3.0 V | 2.475 V | 2.0 V |
| Reads LOW at or below (V<sub>IL</sub>) | 1.5 V | 0.825 V | 0.8 V |
| Outputs HIGH at least (V<sub>OH</sub>) | 4.2 V at 20 mA | 2.64 V | 2.62 V |
| Outputs LOW at most (V<sub>OL</sub>) | 0.9 V at 20 mA | 0.33 V | 0.5 V |
| Highest voltage allowed on a pin | 5.5 V | 3.6 V | 3.8 V |

The ATmega328P and ESP32 thresholds are fractions of the supply (0.6 and 0.3 of 5 V; 0.75 and 0.25 of 3.3 V), so they move with it. The last row is the supply plus 0.5 V for the ATmega328P and RP2040, from their absolute maximum ratings, and the supply plus 0.3 V for the ESP32, the top of its V<sub>IH</sub> range.

<figure>
  <img src="/images/electronics/logic_levels/levels.svg" alt="Three voltage columns from 0 to 5.5 volts. An ESP32 output on a 3.3 volt supply guarantees a LOW of 0.33 volts or less and a HIGH of 2.64 volts or more. An Arduino Uno input, the ATmega328P at 5 volts, reads LOW below 1.5 volts and HIGH above 3.0 volts, with the band between not guaranteed. A 74AHCT125 buffer input at 5 volts reads LOW below 0.8 volts and HIGH above 2.0 volts. The ESP32's guaranteed 2.64 volt HIGH falls in the Uno's unguaranteed band, and clears the 74AHCT125's threshold by 0.64 volts." width="900" loading="lazy">
  <figcaption>The same 3.3 V HIGH, measured against two different 5 V inputs.</figcaption>
</figure>

### 3.3 V Into 5 V: Works on the Bench, Not Guaranteed

An ESP32 driving an Uno input has a HIGH margin of 2.64 − 3.0 = **−0.36 V** on paper: the guaranteed HIGH is inside the Uno's unguaranteed band. In practice it usually works. The ESP32 guarantees 2.64 V while the pin sources its rated current, about 40 mA at full drive strength, and an input draws almost nothing (the ATmega328P's input leakage is at most 1 µA), so a lightly loaded 3.3 V output sits much closer to 3.3 V. That leaves about 0.3 V of margin, and nothing on either datasheet promises it. This is the "little margin to spare" in [Serial Communication](/electronics/serial_communication/#voltage-levels).

A receiver with lower thresholds fixes it. The 74AHCT125, a buffer chip run at 5 V, reads HIGH from 2.0 V and LOW below 0.8 V, the thresholds of the older TTL logic family; TI's datasheet calls its inputs "TTL-voltage compatible," which is what the **T** in its name marks. Against it, the ESP32's margins are 2.64 − 2.0 = 0.64 V for a HIGH and 0.8 − 0.33 = 0.47 V for a LOW, both guaranteed.

## Idea Two: Every Pin Has a Ceiling

The last row of the table is a ceiling. For the ATmega328P and the RP2040 it's an **absolute maximum**, the supply plus 0.5 V: a stress the chip survives, not a voltage it works at. Microchip's datasheet puts it plainly: stresses beyond the absolute maximum ratings "may cause permanent damage to the device." For the ESP32 it's the top of the specified input range, the supply plus 0.3 V. A 5 V signal into a 3.3 V RP2040 pin is 1.2 V over.

### Clamp Diodes

What sets that ceiling is inside the pin. A CMOS input has a **clamp diode** to each supply rail, there to bleed off static discharge and spikes; Wikipedia's [CMOS](https://en.wikipedia.org/wiki/CMOS#Input_protection) article notes that manufacturers' datasheets "specify the maximum permitted current that may flow through the diodes." Once the pin rises one [diode drop](/electronics/diodes_and_leds/) (about 0.7 V for silicon) above the supply, the upper diode conducts.

<figure>
  <img src="/images/electronics/logic_levels/clamp.svg" alt="A 5 volt output drives the input pin of a 3.3 volt chip. Inside the chip, the pin has two protection diodes: one up to the 3.3 volt rail and one down from ground. When the pin is pushed above 3.3 volts plus one diode drop, the upper diode conducts, and current flows from the 5 volt output through the pin into the 3.3 volt rail, where it can lift the rail's voltage." width="900" loading="lazy">
  <figcaption>The diode protects the pin by passing the excess to the supply rail.</figcaption>
</figure>

Microchip's [3V Tips 'n Tricks](https://ww1.microchip.com/downloads/en/DeviceDoc/41285A.pdf) booklet spells out what that current does:

- **It needs a limit.** A 5 V output has a source resistance of around 10 Ω, so without a series resistor almost nothing limits the current. The booklet says to keep the current in the microamp range, because too much risks **latch-up**: Wikipedia's CMOS article describes parasitic transistors inside the chip, switched on by an out-of-range input, that "may damage or destroy the CMOS device."
- **It goes somewhere.** The current flows into the 3.3 V rail, and "this injected current can float the 3.3V supply voltage above 3.3V" when that rail is lightly loaded.
- **It can power a board that's switched off.** Raspberry Pi marks some RP2040 pins **fault tolerant**, meaning "very little current flows into the pin whilst it is below 3.63 V and IOVDD is 0 V," IOVDD being the chip's input/output supply. The datasheet makes no such promise for the others.

### "5 V Tolerant" Means What the Datasheet Says

Some 3.3 V parts accept 5 V on their inputs, and the datasheet says so with conditions attached:

- **The 74LVC125A**, run at 3.3 V, has inputs that "accept voltages to 5.5V," at any valid supply voltage.
- **The RP2350**, the chip on the Raspberry Pi Pico 2, has fault-tolerant pins that "tolerate voltages up to 5.5 V, provided IOVDD is powered to 3.3 V." The four analog-capable pins, GPIO26 to 29, aren't among them, and an unpowered chip is limited to 3.63 V on every pin.
- **The ESP32 and RP2040** make no such claim. Their limits are in the table.

Read the absolute maximum table and the pin types for every chip in a mixed system. A forum post that a chip is "5 V tolerant" is not a datasheet.

## Idea Three: Translate With the Part That Fits

A **level translator** passes a logic signal from one voltage to another. Which one fits depends on three questions: which direction the signal goes, how fast it switches, and whether its outputs are push-pull (driven both HIGH and LOW) or open-drain (pulled LOW and released, like [I²C](/electronics/i2c/#idea-one-pull-down-never-push-up)).

### 5 V Down to 3.3 V: a Divider or a Buffer

For one direction, 5 V down to 3.3 V, the simplest translator is the [divider](/electronics/voltage_divider/) that [Serial Communication](/electronics/serial_communication/#voltage-levels) uses: 1 kΩ over 2 kΩ turns 5 V into 3.33 V. Its cost is speed. The pin and wiring add capacitance, and the divider has to charge it through the two resistors in parallel, an [RC time constant](/electronics/capacitors/) like any other. Microchip's booklet works an example with 35 pF in total (30 pF stray, 5 pF for the input): for the input to rise from 0.3 V to 3 V within 1 µs, the resistors must be no larger than about 8.2 kΩ and 15.9 kΩ.

For fast lines such as an SPI clock, or for several lines at once, use a buffer chip. The **74LVC125A**, powered at 3.3 V, has four buffers whose inputs accept up to 5.5 V and read HIGH from 2.0 V, and whose outputs swing from 0 to its 3.3 V supply.

### 3.3 V Up to 5 V: a Buffer With TTL Inputs

In the other direction, the **74AHCT125**, powered at 5 V, reads HIGH from 2.0 V and outputs at least 4.4 V at a light load. It turns an ESP32's 2.64 V into a HIGH that clears the Uno's 3.0 V by more than a volt. Each of the four buffers in either 125 chip has an output-enable pin, held LOW to pass the signal.

### Both Directions on an Open-Drain Bus: One MOSFET

An I²C line is driven LOW by whichever device is talking, from either side, so a one-way buffer won't do. Philips' application note [AN97055](https://cdn.sparkfun.com/tutorialimages/BD-LogicLevelConverter/an97055.pdf) gives a circuit with one N-channel MOSFET per line: its gate to the low supply, its source to the low side, its drain to the high side, and a pull-up resistor on each side to its own supply.

<figure>
  <img src="/images/electronics/logic_levels/shifter.svg" alt="A bidirectional level shifter. A 3.3 volt side and a 5 volt side each have a pull-up resistor to their own supply. Between them is an N-channel MOSFET, a BSS138: source to the 3.3 volt side, drain to the 5 volt side, gate to 3.3 volts, with its body diode from source to drain. When nobody pulls the line low, the gate and source are both at 3.3 volts, the MOSFET is off, and each side sits at its own supply. When the 3.3 volt side pulls low, the MOSFET turns on and pulls the 5 volt side low too. When the 5 volt side pulls low, the body diode pulls the source down until the MOSFET turns on, and both sides go low." width="900" loading="lazy">
  <figcaption>Each side keeps its own HIGH; a LOW from either side reaches the other.</figcaption>
</figure>

The note walks through three states:

1. **Nobody pulls the line LOW.** The 3.3 V side's pull-up holds the source at 3.3 V, the same as the gate, so the gate-to-source voltage is zero and the MOSFET is off. Each side sits at its own supply.
2. **A 3.3 V device pulls LOW.** The source drops to 0 V while the gate stays at 3.3 V. The gate-to-source voltage passes the MOSFET's threshold, it turns on, and it pulls the 5 V side LOW too.
3. **A 5 V device pulls LOW.** The MOSFET's built-in **body diode**, between drain and source, pulls the 3.3 V side down until the gate-to-source voltage passes the threshold. Then the MOSFET turns on and finishes the job.

The MOSFET has to turn on well below the low supply. onsemi's **BSS138** has a gate threshold of 0.8 to 1.5 V, and the application note asks for a threshold about 1 V below the lowest low-side supply, which 3.3 V clears. The pull-ups are sized as [I²C](/electronics/i2c/#choosing-the-pull-ups) explains, one pair on each side.

### Auto-Direction Chips

Chips that sense direction on their own come in two kinds, and the difference matters. TI's **TXB0108** has outputs too weak to fight a pull-up: its datasheet says pull-ups on its lines must be larger than 50 kΩ, and that it "should not be used in applications such as I2C or 1-Wire" where an open-drain driver shares the line. For those, TI points to its **TXS** series, such as the **TXS0108E**, designed for both open-drain and push-pull signals.

| Signal | Direction | Translator |
|---|---|---|
| A slow line, such as serial at 9600 baud | 5 V → 3.3 V | a divider, such as 1 kΩ over 2 kΩ |
| A fast line, such as an SPI clock | 5 V → 3.3 V | 74LVC125A at 3.3 V |
| Any push-pull line | 3.3 V → 5 V | 74AHCT125 at 5 V |
| I²C or another open-drain bus | both | BSS138 shifter, or a TXS0108E |
| Push-pull lines that change direction | both | TXB0108 |

## Where You Might Have Seen This

Addressable LED strips built on the WS2812B are a 5 V input that a 3.3 V board can't drive directly. The WS2812B's datasheet sets its data input's V<sub>IH</sub> at 0.7 of its supply: 3.5 V at 5 V, above even a perfect 3.3 V HIGH. Adafruit's NeoPixel guide says the same: "The manufacturer recommends a minimum signal voltage of 70% of the NeoPixel voltage." A 74AHCT125 between the board and the first LED fixes it, for the reasons in Idea One. The small "logic level converter" boards sold for hobby use are built on Idea Three's MOSFET circuit: SparkFun's four-channel board repeats it on each channel, and its hookup guide links AN97055 for the full analysis.

## Safety: Ground First, Power Both Sides

Logic voltages can't harm a person (the 3.3 V and 5 V here are far below what [What Is Electricity?](/electronics/what_is_electricity/) treats as dangerous), but they damage parts quietly. A pin pushed past its absolute maximum may keep working for a while, so a working circuit isn't proof the connection is safe.

- **Join the grounds.** A voltage is only defined against a reference; two boards without a common ground have no agreed 0 V, and every threshold in the table is measured from it.
- **Power the 3.3 V side before driving its inputs.** With its supply off, the chip's rail sits near 0 V, so its upper clamp diodes conduct from about one diode drop and the signal powers the chip through them. On an RP2350, 5 V on a fault-tolerant pin is allowed only while IOVDD is powered.
- **Give a translator both supplies.** Each side of a level translator needs its own supply connected; SparkFun's guide for its converter says a steady, regulated voltage on both is required.
- **Check the chip, not the board's label.** A breakout board may add its own regulator or level shifting, so its label and its chip can disagree; the board's schematic says which.

## Practice

Four questions on margins, ceilings and choosing a translator.

::::question[1. Pico Into a Buffer]{collapsed}
A Raspberry Pi Pico (RP2040 at 3.3 V) drives a 74AHCT125 powered at 5 V. What are the guaranteed HIGH and LOW noise margins?

:::tip[Solution]{collapsed}
HIGH: V<sub>OH</sub> − V<sub>IH</sub> = 2.62 − 2.0 = **0.62 V**. LOW: V<sub>IL</sub> − V<sub>OL</sub> = 0.8 − 0.5 = **0.3 V**. Both positive, so the connection is guaranteed.
:::
::::

::::question[2. Five Volts Into a Pico]{collapsed}
An Uno's TX, swinging to 5 V, is wired straight to a Pico's RX pin. By how much does it exceed the Pico's limit, and what carries the excess?

:::tip[Solution]{collapsed}
The RP2040's limit is IOVDD + 0.5 = 3.8 V, so 5 V is **1.2 V over**. The pin's **upper clamp diode** conducts, and current flows from the Uno's TX into the Pico's 3.3 V rail, limited by almost nothing. Use a divider or a 74LVC125A.
:::
::::

::::question[3. A Divider on an SPI Clock]{collapsed}
A 10 kΩ over 20 kΩ divider brings an Uno's 8 MHz SPI clock down to an ESP32, with 35 pF on the line. The divider charges it through 10 kΩ and 20 kΩ in parallel. How long does the line take to reach the ESP32's 2.475 V threshold, and is that fast enough?

:::tip[Solution]{collapsed}
10 kΩ ∥ 20 kΩ = 6.67 kΩ, and τ = 6.67 kΩ × 35 pF ≈ 233 ns. Rising toward 3.33 V, the line reaches 2.475 V after τ × ln(3.33 ÷ (3.33 − 2.475)) ≈ 1.36τ ≈ **317 ns**. At 8 MHz each half of the clock lasts **62.5 ns**, so **no**. A 1 kΩ over 2 kΩ divider is ten times faster, about 32 ns, still half the time available; a 74LVC125A is the safer choice.
:::
::::

::::question[4. Which Translator?]{collapsed}
An Uno at 5 V and a 3.3 V sensor share an I²C bus. Which translators from this article suit it, and which doesn't?

:::tip[Solution]{collapsed}
The **BSS138 shifter** (one per line, with pull-ups on each side) or a **TXS0108E**. Not a **TXB0108**: TI says it shouldn't be used where an open-drain driver shares the line, and its pull-ups would have to be over 50 kΩ. The one-way 125 buffers can't pass a LOW back from the sensor.
:::
::::

## Quick Recap

:::recap
- **Four voltages**
  V<sub>OH</sub> and V<sub>OL</sub> are what a driver guarantees; V<sub>IH</sub> and V<sub>IL</sub> are what a receiver guarantees to read.
- **Noise margin**
  V<sub>OH</sub> − V<sub>IH</sub> for HIGH, V<sub>IL</sub> − V<sub>OL</sub> for LOW. Both must be positive for a guaranteed connection.
- **3.3 V into an Uno**
  The ESP32 guarantees 2.64 V; the Uno needs 3.0 V. It usually works lightly loaded, but it isn't guaranteed.
- **Absolute maximum**
  About the supply plus 0.3 to 0.5 V. Above it, the clamp diode conducts into the supply rail.
- **5 V tolerant**
  Only where the datasheet says so, and under its conditions: the RP2350's fault-tolerant pins need IOVDD powered.
- **Translators**
  Divider for slow lines down; 74LVC125A down and 74AHCT125 up for fast lines; a BSS138 shifter or a TXS chip for open-drain buses; a TXB chip only for push-pull.
:::

::flashcards

## What's Next

That completes Communication. A 3.3 V part on a 5 V board also needs 3.3 V to run on: **[Voltage Regulators](/electronics/voltage_regulators/)** shows how a 5 V supply makes it, and **[Power Budgets](/electronics/power_budgets/)** checks whether the Uno's own 3V3 pin can supply enough current.

## Further Reading

**Official Documentation**

- [Microchip ATmega328P datasheet (PDF)](https://ww1.microchip.com/downloads/aemDocuments/documents/MCU08/ProductDocuments/DataSheets/ATmega48A-PA-88A-PA-168A-PA-328-P-DS-DS40002061B.pdf) — input thresholds, output voltages and absolute maximum ratings
- [Espressif ESP32 datasheet (PDF)](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf) — the DC characteristics at 3.3 V
- [Raspberry Pi RP2040 datasheet (PDF)](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf) — pin types, fault-tolerant pins and input/output characteristics
- [Raspberry Pi RP2350 datasheet (PDF)](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf) — the 5.5 V fault-tolerant pins and their conditions
- [TI SN74LVC125A](https://www.ti.com/lit/ds/symlink/sn74lvc125a.pdf) and [SN74AHCT125](https://www.ti.com/lit/ds/symlink/sn74ahct125.pdf) — the down and up buffers
- [TI TXB0108](https://www.ti.com/lit/ds/symlink/txb0108.pdf) and [TXS0108E](https://www.ti.com/lit/ds/symlink/txs0108e.pdf) — auto-direction translators, push-pull and open-drain
- [onsemi BSS138 (PDF)](https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf) — a small N-channel MOSFET with a 0.8 to 1.5 V gate threshold
- [WS2812B datasheet (PDF)](https://cdn-shop.adafruit.com/datasheets/WS2812B.pdf) — the 0.7 × V<sub>DD</sub> data input threshold

**Application Notes**

- [Philips AN97055: Bi-directional level shifter for I²C-bus and other systems (PDF)](https://cdn.sparkfun.com/tutorialimages/BD-LogicLevelConverter/an97055.pdf) — the one-MOSFET circuit and its three states
- [Microchip 3V Tips 'n Tricks (PDF)](https://ww1.microchip.com/downloads/en/DeviceDoc/41285A.pdf) — direct connection, clamp diodes, dividers and translators, worked through

**Guides**

- [SparkFun: Bi-Directional Logic Level Converter Hookup Guide](https://learn.sparkfun.com/tutorials/bi-directional-logic-level-converter-hookup-guide) — a four-channel board built on AN97055
- [Adafruit NeoPixel Überguide: Powering NeoPixels](https://learn.adafruit.com/adafruit-neopixel-uberguide/powering-neopixels) — driving 5 V LED strips from a 3.3 V board

**Related Articles**

- [Serial Communication](/electronics/serial_communication/#voltage-levels) — the divider on a UART line
- [I²C](/electronics/i2c/) — open-drain lines and choosing pull-ups
- [Digital Pins](/electronics/digital_io/) — HIGH, LOW and the band between
