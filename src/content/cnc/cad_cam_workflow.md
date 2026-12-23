---
date: "2026-12-22 19:00"
title: "CAD/CAM Workflow: From a Drawing to G-code"
description: "The CAD/CAM Workflow articles in reading order: FreeCAD's Job, offsets and depths for profiles and pockets, then V-carving letters by depth."
heading: "CAD/CAM Workflow"
kind: topic
section: cnc
---

A drawing has no bit in it; this topic is about turning one into a toolpath. CAM (computer-aided manufacturing) software decides where the bit's centre travels and how deep it goes, and writes the G-code. Both articles use FreeCAD's CAM workbench, which is free and open source: first the plan every operation shares, then a kind of cut whose depth changes as it goes.

Each article stands on its own, but they're written to be read in this order, and the first ends by pointing to the second. [Router Bits](/cnc/router_bits/) and [Feeds and Speeds](/cnc/feeds_and_speeds/) come first, since every operation starts from a bit and its feed.

::topicmap

## 1. Planning the Cut

From the Job and its offsets to a groove that follows the drawing's width.

:::cards
- [CAM Basics](/cnc/cam_basics/)

  the Job and Tool Controller, which side of the line the bit runs, depth in passes, climb and conventional, and tabs

- [V-Carving](/cnc/v_carving/)

  a V-bit down each shape's centre line, its depth set by the shape's width, and the widest a bit can cut

:::
