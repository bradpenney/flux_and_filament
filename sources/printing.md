# Sources for the 3D printing section

Numbers the articles and figure generators use, with where each came from. Read
2026-12-22. Bambu's site and wiki refuse automated fetches (403/402); the
datasheets below are PDFs on Bambu's Shopify CDN, read with `pdftotext -layout`.

## Bambu Lab A1 mini (from search results quoting bambulab.com/en/a1-mini/tech-specs and the A1 mini FAQ)

- Build volume 180 × 180 × 180 mm
- Hotend max 300 °C; build plate max 80 °C
- Toolhead max speed 500 mm/s; max acceleration 10,000 mm/s²
- Ships with a 0.4 mm stainless steel nozzle; 0.2, 0.6 and 0.8 mm sold separately
- NOT yet confirmed from a primary page: direct-drive extruder, bed moves on Y
  (Brad can confirm on the machine)

## Bambu PLA Basic, Technical Data Sheet V3.0
https://cdn.shopify.com/s/files/1/0584/7236/6216/files/Bambu_PLA_Basic_Technical_Data_Sheet_bf3411ce-be39-4db7-9669-1b4671d2196b.pdf?v=1734060943

- 1.75 mm; nozzle 190–230 °C; bed 35–45 °C; fan on; < 300 mm/s
- Drying 50 °C 8 h (blast oven); storage < 20 % RH
- Max overhang 55°; max bridge 30 mm
- Density 1.24 g/cm³; melting 160 °C; glass transition 60 °C; Vicat 57 °C;
  HDT 54 °C (1.8 MPa), 57 °C (0.45 MPa); water absorption 0.43 %
- Tensile X-Y 35 ± 4 MPa, Z 31 ± 3 MPa; elongation X-Y 12.2 %, Z 7.5 %
- Bending strength X-Y 76 ± 5, Z 59 ± 6 MPa; modulus X-Y 2580, Z 2060 MPa
- Specimens: 220 °C nozzle, 35 °C bed, 200 mm/s, 100 % infill, annealed 55 °C 8 h

## Bambu PETG HF, Technical Data Sheet V1.0
https://cdn.shopify.com/s/files/1/0584/7236/6216/files/Bambu_PETG_HF_Technical_Data_Sheet.pdf

- Nozzle 230–260 °C; bed 65–75 °C; fan 0–60 %; < 300 mm/s
- Drying 65 °C 8 h; max overhang ~70°; bridge ~30 mm
- Density 1.28; melting 214 °C; Tg 66 °C; Vicat 70 °C; HDT 62 °C (1.8), 69 °C (0.45)
- Tensile X-Y 34 ± 4, Z 23 ± 4 MPa; elongation 8.6 / 5.1 %; bending 64 / 48 MPa
- Specimens 255 °C, 70 °C bed, 200 mm/s

## Bambu TPU 95A HF, Technical Data Sheet V1.0
https://cdn.shopify.com/s/files/1/0584/7236/6216/files/Bambu_TPU_95A_HF_Technical_Data_Sheet.pdf

- Nozzle 220–240 °C; bed 30–35 °C; fan on; < 200 mm/s; nozzles 0.4–0.8 only
- Drying 70 °C 8 h; overhang ~55°; bridge 20 mm
- Density 1.22; melting 183 °C; water absorption 1.08 %
- Tensile X-Y 27.3, Z 22.3 MPa; elongation > 650 % / > 480 %; modulus 9.8 / 7.4 MPa
- Impact 123.2 / 86.3 kJ/m²; combustion products include nitrogen oxides (pungent)

## Process history (Wikipedia, "Fused filament fabrication", read 2026-12-22)
https://en.wikipedia.org/wiki/Fused_filament_fabrication

- "Fused deposition modeling was developed by S. Scott Crump, co-founder of Stratasys, in 1988."
- "Stratasys still owns the trademark on the term 'FDM'"; the lead: "(with the trademarked acronym FDM)".
- "'Fused filament fabrication' was coined by the members of the RepRap project to give an acronym (FFF) that would be legally unconstrained in use."
- NOT supported there: who held the patent.

## Emissions (UL Chemical Insights handout, "3D Printer Safety: 10 Ways to Promote Healthy Indoor Air Quality", © 2021)
https://chemicalinsights.ul.org/wp-content/uploads/2026/04/3DP_Handout_Top_10_082724.pdf

- Printers release VOCs and ultrafine particles (UFPs); "UFPs are so small they can be inhaled like a gas".
- "ABS filaments typically have higher emissions, followed by Nylon, and then PLA. Use PLA if possible."
- Ventilation critical; "If possible, use a local exhaust fan above the printer."
- "Don't hover"; run nozzle and plate "at the lowest possible temperature"; basic dust masks don't stop VOCs or UFPs.
- The UL news page (ul.org/news/comprehensive-emissions-data-...) does NOT mention PLA or PETG; don't cite it for that.

## Bambu Studio profiles and code (GitHub bambulab/BambuStudio, commit 9d78c04efd9d0bb9354c1b7ee547a291c5d9f50e, 2026-12-21)

Resolved through each profile's `inherits` chain (scratch resolver; values are the first
definition found walking child to parent). Pin links to the commit, never `master`:
https://github.com/bambulab/BambuStudio/tree/9d78c04efd9d0bb9354c1b7ee547a291c5d9f50e/resources/profiles/BBL

### Machine: "Bambu Lab A1 mini 0.4 nozzle" (machine/)
- printable_area 180 × 180, printable_height 180; nozzle_diameter 0.4
- extruder_type "Direct Drive"; printer_structure "i3" (the bed moves on Y; the "i3" layout)
- default_print_profile "0.20mm Standard @BBL A1M"; machine_max_speed_x 500
- Start G-code: machine/"Bambu Lab A1 mini 0.4 nozzle template machine_start_gcode.json"
  (header ";===== date: 20260513"). Sections, in order, in Bambu's own comment words:
  heat heatbed and hotend; avoid end stop; reset machine status; cog noise reduction (M982.2);
  prepare print temperature and material; "mech mode fast check" (M970/M974 sweeps, the
  vibration-compensation measurement); build plate detect (G39.4); wipe nozzle; wait heatbed;
  bed leveling (G29 A1 over first_layer_print_min / first_layer_print_size, i.e. only the
  area the first layer covers; "M500 ; save cali data"); home after wipe; "M975 S1 ; turn on
  vibration supression"; nozzle load line; "M412 S1 ; turn on filament runout detection";
  "G392 S0 ;turn on clog detect"; "M620.3 W1; turn on filament tangle detection"; extrude cali
  test ("M983 ... ; cali dynamic extrusion compensation", run only when extrude_cali_flag is set);
  "for Textured PEI Plate, lower the nozzle as the nozzle was touching topmost of the texture
  when homing" (G29.1 Z-0.02).
- Bed leveling and extrusion calibration are each behind a flag (g29_before_print_flag,
  extrude_cali_flag): the print dialog's options choose whether they run.

### Process: "0.20mm Standard @BBL A1M" (also identical for "@BBL P2S" in the keys checked)
- chain: 0.20mm Standard @BBL A1M <- fdm_process_single_0.20 <- fdm_process_single_common <- fdm_process_common
- layer_height 0.2; initial_layer_print_height 0.2
- line widths: default 0.42, outer wall 0.42, inner wall 0.45, sparse infill 0.45
- wall_loops 2; sparse_infill_density 15 %; sparse_infill_pattern grid
- top_shell_layers 5, top_shell_thickness 1.0; bottom_shell_layers 3, bottom_shell_thickness 0
- enable_support 0 (off); support_type tree(auto); support_threshold_angle 30
- seam_position aligned; top_surface_pattern monotonicline; wall_generator classic
- speeds (mm/s): outer wall 200, inner wall 300, sparse infill 270, first layer 50, travel 700;
  default_acceleration 6000

### Filament profiles for the A1 mini (filament/)
| Profile | nozzle | range | textured PEI | high-temp plate | cool plate | fan min-max | max volumetric | flow ratio | density |
|---|---|---|---|---|---|---|---|---|---|
| Bambu PLA Basic @BBL A1M | 220 | 190-240 | 65 | 60 | 35 | 60-80 % | 21 mm³/s | 0.98 | 1.26 |
| Bambu PETG HF @BBL A1M | 240 (230 first layer) | 230-270 | 70 | 70 | (0 = not for it) | 30-50 % | 18 mm³/s | 0.94 | 1.28 |
| Bambu TPU 95A HF @BBL A1M | 230 | 200-250 | 30 | - | 30 | 100 % | 12 mm³/s | 1.00 | 1.22 |
- PLA overhang fan 100 %; fan off for the first 1 layer (PETG: first 3)
- NB the profiles' densities (PLA 1.26) differ from the datasheet (1.24): cite which one you use.

### Setting definitions, src/libslic3r/PrintConfig.cpp (tooltips, verbatim)
- support_threshold_angle: "Support will be generated for overhangs whose slope angle is below the threshold."
  (Slope is from horizontal, as in PrusaSlicer, where 90° = vertical: 30° slope = 60° from vertical.)
- wall_loops: "Number of walls of every layer"
- sparse_infill_density: "Density of internal sparse infill, 100% means solid throughout"
- top_shell_layers: "the number of solid layers of top shell, including the top surface layer. When the
  thickness calculated by this value is thinner than top shell thickness, the top shell layers will be increased"
- seam_position: "The start position to print each part of outer wall"
- filament_max_volumetric_speed: "how much volume of filament can be melted and extruded per second.
  Printing speed is limited by max volumetric speed"
- filament_flow_ratio: "The material may have volumetric change after switching between molten state and
  crystalline state. This setting changes all extrusion flow of this filament in gcode proportionally.
  Recommended value range is between 0.95 and 1.05."
- initial_layer_print_height: "Making initial layer height thick slightly can improve build plate adhension"
- layer_height: "Smaller layer height means more accurate and more printing time"
- ironing_type: "Ironing is using small flow to print on same height of surface again to make flat surface more smooth."

## Hot cars (ASU News, "Study: Hot cars can hit deadly temperatures in as little as one hour", Leslie Minton, May 24, 2018)
https://news.asu.edu/20180516-discoveries-asu-study-hot-cars-can-hit-deadly-temperatures-within-one-hour

- Six vehicles, "three hot summer days with temperatures in the 100s in Tempe, Arizona"; journal *Temperature*.
- In the sun, after one hour: cabin average 116 °F; "Dashboards averaged 157 degrees, steering wheels 127
  degrees, and seats 123 degrees" (°F; the page prints no °C). 157 °F = 69.4 °C, 127 °F = 52.8 °C.
- Arizona, not Atlantic Canada: quote it as an upper bound, with the place named.

## ABS/ASA profiles (Bambu Studio at commit 9d78c04, filament/)
- "Bambu ABS @BBL A1M" and "Bambu ASA @BBL A1M": 404. "Bambu ABS @BBL A1" and "@BBL P2S": exist.
  Not proof the A1 mini can't print ABS (profiles can be shared via compatible_printers). Don't claim it.

## Original Prusa i3 MK3S (Brad's son's printer, second-hand; stated 2026-12-22)

### Prusa Knowledge Base, "First Layer Calibration (i3)" (read 2026-12-22)
https://help.prusa3d.com/article/first-layer-calibration-i3_112364 ("Relevant for MK3 family ...")
- "The First Layer Calibration is used to calibrate the distance between the tip of the nozzle and the print
  surface. The aim is to adjust the nozzle height until the extruded plastic sticks nicely to the bed and you
  can see that it is being slightly squished."
- "The printers assembled in the Prusa factory are already fine-tuned and this calibration is needed only in
  case you build the kit version at home or change the nozzle." Menu: LCD - Calibration - First Layer Calibration.
- Turn the knob while it prints a zig-zag; "Turn the knob counter-clockwise to bring the nozzle closer to the bed".
  Starts at zero (set by the P.I.N.D.A./SuperPINDA position), moves negative. "You must, therefore, check
  visually when adjusting the height, not by a set value." "a common range is from -0.400 to -1.500".
- Each sheet (smooth, satin, textured) needs its own value ("Steel sheet profiles"); textured is thinner, so closer.
- Too high: gaps between the lines of the end square, line round; value too close to zero. Risk: print not sticking, "a blob".
- Too low: line "squished completely flat", ridges between lines in the square, edges curl up; extreme: see-through, clogging; can damage the sheet ("not covered by Warranty").
- Right: "an even surface ... with no gaps between lines, nor ridges".
- "A single layer is about 0.2 mm"; "measuring the printed layer with calipers is not a recommended method".
- "the first layer calibration should be performed every time there is a major change in the assembly. This
  includes changing the nozzle, extruder upgrades, or other updates to any axis. You should also run all
  calibrations if you move the printer to a different location."
- If adhesion is poor but the calibration looks right: "dirty/greasy sheet, print-settings, bed leveling/XYZ calibration, or under-extrusion".

### Prusa handbook (cdn.prusa3d.com/downloads/manual/prusa3d_manual_mk3s_en.pdf) - NB this edition is for the MK3S+
- Safety list: nozzle 210-300 °C, bed over 100 °C; "Prevent children from unsupervised access to the printer even
  when the printer is not printing."; "Do not leave the printer unattended while it's still on!" (fire hazard);
  "Set up the printer in a well-ventilated place."
- Filament 1.75 mm only. Working temperature 18 °C (PLA) to 38 °C.
- Cleaning: isopropyl alcohol on an unscented paper towel, sheet cold; or warm water and a few drops of dish soap.
  "Do not clean with IPA before PETG" (smooth sheet); never acetone on the textured sheet. Don't touch the sheet.
- Mesh bed leveling "is performed before every print"; probe measures a grid (default 3x3, up to 7x7) and the
  head follows the virtual mesh. Z StallGuard stops it if the nozzle hits the bed before the probe triggers.
- First layer cal (kit only): value "should not exceed -2.000 mm"; beyond, move the probe.
- Live adjust Z "works during every print". Preheat menu: PLA 215/60, PET 230/85, FLEX 230/50.
- PLA chapter: nozzle 215 °C, bed 50-60 °C, "Low-temperature resistance (60 °C)". PETG: 230-260 / 45-65 °C.
- Probe: the MK3S+ handbook calls it SuperPINDA; help pages say "P.I.N.D.A./SuperPINDA" and "To utilize the
  new SuperPINDA, your MK3S must ..." (so an MK3S has a P.I.N.D.A. unless upgraded).

### PrusaSlicer profiles (GitHub prusa3d/PrusaSlicer-settings-prusa-fff, commit c2fb1ad2f3af1c7eccdf10fd8906434690d2e250, PrusaResearch/2.5.20.ini)
- [printer:Original Prusa i3 MK3S & MK3S+]: bed 250 x 210, max height 210, nozzle 0.4, relative E;
  default print "0.15mm QUALITY @MK3", default filament "Prusament PLA".
- Start G-code (Prusa's comments): printer model check; nozzle diameter check; M83 "extruder relative mode";
  set and wait for bed then extruder temperature; "G28 W ; home all without mesh bed level";
  "G80 X.. Y.. W.. H.. ; mesh bed levelling" over first_layer_print_min/max (the first layer's area only);
  "G1 Y-3 ... go outside print area"; two "intro line" moves along the front edge (X60 E9, X100 E12.5);
  "M221 S95" (95 % flow) unless layer height < 0.075.
- Prusament PLA: 215 °C, bed 60, max volumetric 15 mm³/s, extrusion multiplier 1. Generic PLA: 210 (215 first layer), 60.
- 0.15mm QUALITY @MK3: layer 0.15, first layer 0.2, 2 perimeters, top 6, bottom 5, 15 % gyroid, support threshold 50.

### Bambu Studio print dialog, src/slic3r/GUI/SelectMachine.cpp @9d78c04 (verbatim)
- "Auto Bed Leveling": "This checks the flatness of heatbed. Leveling makes extruded height uniform.
  *Automatic mode: Run a leveling check(about 10 seconds). Skip if surface is fine."
- "Flow Dynamics Calibration": "This process determines the dynamic flow values to improve overall print quality.
  *Automatic mode: Skip if the filament was calibrated recently."
- (These set the start G-code's g29_before_print_flag / extrude_cali_flag; "Timelapse" is the third option.)
- NB the PETG HF profile's flow ratio 0.94 is below the tooltip's "recommended" 0.95-1.05.

## Kudo3D Bean (Brad's son's printer; confirmed by Brad 2026-12-22; variant, original or HR, unknown)

### Kudo3D, "Bean 3D Printer" page (https://www.kudo3d.com/bean-3d-printer/, read 2026-12-22) - the Bean HR
- "Smallest Desktop Resin Printer For microfabrications"; "Heavy-duty all-metal design".
- Footprint 20 x 20 x 40 cm; build volume 6.8 x 12 x 16 cm; XY pixel size 31 µm; minimum Z layer "<20 µm
  (depending on resin and sample size)"; "Speed about 10mm/ hr for 30 micron layer thickness"; 15 lb / 6.8 kg;
  light source "60W 405nm LED"; pattern generation "4K mono LCD"; exposure "3-5 seconds per layer";
  container "PSP-D CNC aluminum"; control "Web-based UI"; "Pre-calibrated zero with an optical sensor";
  system requirement "Windows"; 110-240 V.
- NB the site's home page calls its printers "DLP"; the Bean's own spec says LCD. Describe the Bean as LCD (masked).

### Bean User Manual v1.4, 2019-07-30 (Dropbox link on https://www.kudo3d.com/downloads/) - the ORIGINAL Bean
- XY resolution 47 µm; max Z resolution 10 µm; speed 10-20 mm/hr; "60W 405nm LED"; "2K LCD panel";
  VAT "PSP-D (Drum type PSP container)"; web-based software; "Pre-calibrated zero with an optical sensor";
  Windows, Mac, Linux or portable devices.
- Warnings: LCD lifetime depends on temperature; place 10 cm from the wall, ~25 °C; "at least 125ml of resin in the
  container during printing in order to avoid heating up the LCD panel"; leave a gap between platform and LCD when
  idle; LCD "extremely vulnerable under electrostatic discharge"; don't clean the acrylic cover with IPA;
  "Bean should be operated in a clean open area with air circulation"; dry lubricant only.
- Box: Teflon film x5, Ethernet cable, gloves, rubber scraper, funnel, plastic box, metal scraper, etc.
- Printing flow (steps 1-30): STL; check/repair mesh; optionally hollow, "vent holes close to the build platform to
  avoid catastrophic vacuum force"; add supports; slice into .png slices; zip; browser to http://Kudo3D.local/;
  platform to z = 10 mm, "Pour in enough resin so that the build platform barely touches the surface of the resin";
  home to z = 0; upload; Basic mode picks a material's defaults; Advanced for 3rd-party resins; Print.
  "If there is a large separation force, you will see the resin container being lifted slightly and then drops.
  This is a peeling movement to reduce the separation force."
  After: scrape resin back, drip, remove platform; two IPA containers (older/recycled, then cleaner), 2 min each;
  dry; remove the model with a blade or metal scraper ("Be careful not to cut your fingers"); "Post cure your model
  under a UV lamp or sun. Usually, 30 minutes under an UV lamp is enough. Under the sunshine, you would need to
  rotate the model every 15 minutes for an hour."; cut supports.
- Z zero calibration normally not needed (only for a new platform). Teflon film is replaceable (12 screws).
- LCD: "a consumable so you would need to replace it once dark spots appear"; "keep the panel cool and don't print
  on the same area of the panel".
- Supports: raise the model 5-10 mm; supports needed for downward tips, overhangs, internal, shrinkage.
- Software: Kudo3D Print Job Software or SLAcer (web) for slicing; control software runs on a Raspberry Pi 3.
- FAQ: shut down via software ("If you switch off the printer directly, the system software may be corrupted");
  model drops: base too thick (use 0.25-0.3 mm base with supports), zero off / first layer underexposed, weak
  supports, lifting height too small; the container lifting is vacuum force + adhesion to the Teflon film;
  a layer can warp "into a suction cup due to the shrinkage".

### Kudo3D Bean Printing Guide v1.1 (same downloads page)
- Hollowing "reduces light exposed area and greatly drops layer separation force"; vent hole at/near the bottom.
- "The exposure time for the first layer should be at least 10 times the baseline exposure time".
- Base 0.25-0.3 mm with supports; "Do not use a thick base since shrinkage may peel the model away".
- Minimum wall thickness 1.5 mm; vent holes minimum 2 mm diameter.
- "Separation force increases as lifting speed increases"; first 2-3 mm vacuum force dominates; symmetric
  geometries higher separation force; repeated patterns on the same spot shorten film and LCD life.
- Post: IPA bath 2 to 5 minutes; "If the model is soaked in the IPA for too long, the surface of the model may be damaged."

### Kudo3D FAQ (https://www.kudo3d.com/faq/) - mostly Titan, general resin answers
- "Can I pour used resin back into the bottle after printing? No, we suggest using another black bottle".
- "What is the life span of my unused resin? It's around 6 months. If they are stored in a cool and totally dark
  space, the life time could be well over 6 months."
- "The resin is sensitive from 365 nm to 420 nm." Post-cure under the sun possible; rotate periodically.
- PSP page: "Passive self-peeling (PSP) technology is a patented (US patent number 9,452,567), bottom-up, SLA
  technology"; "the lifetime of the film depends on the separation force. The easiest way to reduce the separation
  force is to reduce lifting speed."

### UL Chemical Insights, "3D Printing" (https://chemicalinsights.ul.org/3d-printing/, read 2026-12-22)
- "resin printers use liquid photopolymer resins that are cured using light".
- "The uncured resin itself is a source of VOCs that can be emitted even when the printer is simply loaded and turned off."
- "Dermal Exposure: Resins and solvents contain sensitizers that can cause allergic reactions and skin irritation."
- PPE: "nitrile or neoprene chemical-resistant gloves, when handling uncured resins or solvents"; "standard dust
  masks are not effective for filtering ultrafine particles or volatile organic compounds".
- Dental school study: resin printing room had the highest total VOC levels.

### PubChem, isopropanol (CID 3776) GHS classification (pug_view, read 2026-12-22)
- H225 "Highly Flammable liquid and vapor"; H319 "Causes serious eye irritation"; H336 "May cause drowsiness or dizziness".

## Site furniture
- Canadian Coast Guard, Notices to Mariners (https://www.notmar.gc.ca/, read 2026-12-22): "Provides you with the
  necessary information to update all of your charts and nautical publications." (used on /notices/)
