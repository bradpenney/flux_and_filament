---
date: "2026-12-23 10:00"
title: "Digital Modes & SDR: Data on the Air and Receivers Made of Software"
description: "Digital Modes & SDR in reading order: sound-card modes and packet radio on the exam, then software-defined receivers and APRS, beyond it."
heading: "Digital Modes & SDR"
kind: topic
section: radio
---

Most radio on the other topics is voice or Morse, sent and received by circuits. This topic is about the two places a computer joins in: generating and decoding the signal itself, as the digital modes do, and replacing most of the receiver, as a software-defined radio (SDR) does. The first article covers topic B-003-015 of the Basic exam; the other two go beyond the exam.

The summaries assume a few terms. **SSB** (single sideband) is the voice mode the sound-card modes ride on; **I/Q** samples are the paired readings an SDR takes of a slice of spectrum; a **waterfall** is the scrolling display of a band's activity.

::topicmap

## 1. Data and Software

From sending data on the air to seeing it and putting it to use.

:::cards
- [Digital Modes: FT8, RTTY, PSK31 and Packet Radio](/radio/digital_modes/)

  digital as agreed values, sound-card modes through SSB, why FT8 is so narrow, splatter, and packet radio's digipeaters and ARQ

- [Software-Defined Radio](/radio/software_defined_radio/)

  tuning and sampling a slice of spectrum, I/Q, sample rate and bits, reading a waterfall, and an RTL-SDR as a first receiver

- [APRS](/radio/aprs/)

  packet radio as a broadcast: reading a position packet, messages and acks, WIDEn-N paths, and IGates to the internet

:::
