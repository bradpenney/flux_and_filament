---
date: "2026-10-02 23:00"
title: "Microcontrollers: Making an Arduino Sense and React"
description: "The Microcontrollers articles in reading order: the Arduino and its code, digital pins, an LED, buttons, analog sensors, staged output, and timing."
heading: "Microcontrollers"
kind: topic
section: electronics
---

<!-- Converted from exploring_electronics/docs/microcontrollers.md by tools/convert.py. -->

A microcontroller is a tiny computer that runs one program and connects straight to circuits through its pins. This topic uses an Arduino Uno to go from an empty board to a project that measures temperature and shows the result on a row of LEDs.

The articles assume the basics of voltage, current, and resistance from [Circuit Foundations](/electronics/circuit_foundations/), and no coding background: the code is introduced a line at a time.

::topicmap

## 1. Meet the Board

The first two articles introduce the board and its pins, before anything is built.

:::cards
- [What Is an Arduino?](/electronics/what_is_an_arduino/)

  what's on the board, what a microcontroller is, and how to read your first sketch

- [Digital Pins](/electronics/digital_io/)

  how a pin drives an LED and reads a button, and why each pin needs a resistor

:::

## 2. Outputs and Inputs

These two articles make the board do something, and read a button reliably.

:::cards
- [Blink an LED](/electronics/blink_an_led/)

  your first complete build, from wiring to code running on the chip

- [Pull-up and Pull-down Resistors](/electronics/pull_resistors/)

  giving an input a steady resting state so a button reads reliably

:::

## 3. Measuring the World

These two articles read a real sensor and turn the reading into something visible.

:::cards
- [Reading an Analog Sensor](/electronics/analog_input/)

  measuring a voltage between the extremes, with a temperature sensor and `analogRead()`

- [Building a Threshold Ladder](/electronics/threshold_output/)

  turning one reading into staged, at-a-glance LED output

:::

## 4. Doing Several Things at Once

The last article replaces `delay()`, so a sketch can keep time and still notice its inputs.

:::cards
- [millis() and Interrupts](/electronics/millis_and_interrupts/)

  timing without stopping, the 49-day wrap, and running a function the moment a pin changes

:::

## What You'll Need

An Arduino Uno (or a compatible board) and its USB cable, a [breadboard](/electronics/tools/breadboards/), a few LEDs, resistors, and pushbuttons from any starter kit, and [arduino-cli](/electronics/tools/arduino_cli/) to load the code.

## Where to Start

Start with **[What Is an Arduino?](/electronics/what_is_an_arduino/)**. If you want something running in the next ten minutes, jump to **[Blink an LED](/electronics/blink_an_led/)** and come back for the why.
