---
date: "2026-10-04 18:30"
title: "Power: Where a Circuit's Energy Comes From"
description: "The Power articles in reading order: cells and batteries, voltage regulators and how a supply makes steady DC, then budgeting what a project draws."
heading: "Power"
kind: topic
section: electronics
---

<!-- Converted from exploring_electronics/docs/power.md by tools/convert.py. -->

Every circuit in this section needs a steady voltage from somewhere. This topic covers both ends of that: the chemistry that stores energy in a battery, and the regulators and supplies that turn a sagging battery or a wall outlet into the exact voltage a circuit wants. Last, it adds up what a project draws, to check that the supply can give it, and for how long. The wall-outlet side lives in [Voltage Regulators](/electronics/voltage_regulators/#putting-it-together-a-linear-power-supply), and the bench supply that powers projects has its own [tool page](/electronics/tools/bench_power_supply/).

The articles assume [Circuit Foundations](/electronics/circuit_foundations/), especially [Ohm's Law and Power](/electronics/ohms_law/); the regulators article also leans on [Diodes and LEDs](/electronics/diodes_and_leds/) and [Transistors](/electronics/transistors/).

::topicmap

## 1. Storing It

Energy has to be stored somewhere before a portable circuit can use it.

:::cards
- [Cells and Batteries](/electronics/batteries/)

  how a cell pumps charge, why internal resistance steals voltage, eight chemistries compared, and how to charge and store them safely

:::

## 2. Steadying It

A battery's voltage sags as it drains, and a wall outlet's alternates, so the next step is holding it steady.

:::cards
- [Voltage Regulators](/electronics/voltage_regulators/)

  linear regulators and their heat, dropout, switching regulators, and the four stages of a mains power supply

:::

## 3. Budgeting It

With a source chosen, the last step is checking it can supply everything the project draws.

:::cards
- [Power Budgets](/electronics/power_budgets/)

  adding up every load, checking it against USB, the Uno's regulator and the chip, and turning milliamp-hours into run time

:::

## Where to Start

Start with **[Cells and Batteries](/electronics/batteries/)**: every project here runs on one, and its sagging voltage is the reason regulators exist.
