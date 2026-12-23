---
date: "2026-10-04 23:30"
title: "Communication: How Boards and Sensors Talk"
description: "The Communication articles in order: serial, the I²C bus on two wires, fast SPI with a wire per device, then joining 3.3 V and 5 V parts."
heading: "Communication"
kind: topic
section: electronics
---

<!-- Converted from exploring_electronics/docs/communication.md by tools/convert.py. -->

A microcontroller rarely works alone. It reports to a computer, reads sensors that do their own measuring, and drives displays, all by sending bits one at a time down a wire or two. This topic covers how those conversations work at the level of the voltages on the wires, and how to wire and code them on an Arduino.

The articles assume [Digital Pins](/electronics/digital_io/) and the serial monitor from [arduino-cli](/electronics/tools/arduino_cli/).

::topicmap

## 1. Point to Point

The simplest link connects exactly two devices.

:::cards
- [Serial Communication](/electronics/serial_communication/)

  one bit at a time with no clock, only an agreed baud rate; framing, wiring TX to RX, and voltage levels

:::

## 2. Shared Buses

When one board has several devices to talk to, a shared bus saves pins.

:::cards
- [I²C](/electronics/i2c/)

  many devices on two wires: open-drain lines and pull-ups, a clock, addresses, and reading an MCP9808 sensor

- [SPI](/electronics/spi/)

  fast, full-duplex transfers with a chip-select wire per device, clock modes, and reading an MCP3008 converter

:::

## 3. Between Voltages

Each bus assumes both ends share one logic voltage, and many projects mix 5 V and 3.3 V parts.

:::cards
- [3.3 V and 5 V](/electronics/logic_levels/)

  input thresholds and noise margins, what 5 V does to a 3.3 V pin, and choosing a divider, a buffer or a MOSFET shifter

:::

## Where to Start

Start with **[Serial Communication](/electronics/serial_communication/)**: it's what the serial monitor already uses, and I²C and SPI are easiest to understand as two different answers to serial's limits.
