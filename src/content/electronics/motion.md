---
date: "2026-12-23 12:30"
title: "Motion: PWM, Servos, DC Motors and Stepper Motors"
description: "Motion in reading order: PWM for brightness and speed, servos that hold a position, DC motors and H-bridges, and the steppers that move routers and printers."
heading: "Motion"
kind: topic
section: electronics
---

Everything in Microcontrollers switches a pin fully on or fully off. This topic is about making things move: first by switching fast enough to get something in between, then with the three motors a microcontroller drives most often. A servo measures where its shaft is and corrects itself; a DC motor turns either way, as fast as it's driven, and measures nothing; a stepper measures nothing either, but moves by counting. The stepper is what drives the axes in [CNC](/cnc/) and 3D Printing.

The summaries assume a few terms. **PWM** (pulse-width modulation) is a pin switched on and off quickly; its **duty cycle** is the share of each cycle it spends on. A **driver** is the board between a microcontroller and a stepper motor that supplies the coil current.

::topicmap

## 1. Making Things Move

:::cards
- [PWM and Servos: Fast Switching for Brightness, Speed and Position](/electronics/pwm_and_servos/)

  duty cycle and `analogWrite()`, dimming an LED, a fan's speed through a transistor, and why a servo reads pulse width

- [DC Motors and H-Bridges: Direction, Speed and Braking From an Arduino](/electronics/dc_motors/)

  back-EMF and stall current, the four switches that reverse a motor, brake and coast, and a DRV8833 driven with PWM

- [Stepper Motors: Coils, Drivers, and Why a Machine Loses Its Place](/electronics/stepper_motors/)

  coils switched in turn, the A4988's STEP and DIR, microstepping, setting the current limit, and why steps get lost

:::
