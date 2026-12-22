# Flux & Filament: work log

The running record of what Brad asked for, what is done, and what is next. Update it
as each piece lands (Brad, 2026-12-22: "make sure you're documenting this so we don't
lose things when you compact your context"). Nothing here is committed until Brad says
so; every commit or push needs his yes.

## Decisions so far (2026-12-22)

- One site for the maker topics: Electronics, Radio, CNC, and 3D printing (to be
  written). More sections may follow, so a section is one entry in
  `src/data/sections.json` (see README, "Adding a section").
- Home chart: the real mouth of the LaHave, up past Riverport, topographic, nothing
  named but the sections. Cape LaHave Island = Electronics, Bush = CNC, Mosher =
  Radio. The magenta beacon stands on Mosher Island, never in open water.
- Section charts: close-ups of real islands, one island per topic, never one island
  for two things (`tools/islands.py --check`).
- Palette: Dusk only (warm grey `#e4e0d9`). Day/Night were tried and dropped.
- Figures are relit at copy time by `tools/relight.py`, never edited in `public/`.
- Type: Literata for reading; IBM Plex Sans for the small UI type (Brad said yes;
  still behind `?type=plex` until task 14 lands).
- Canadian spelling, but "aluminum" stays (standard Canadian usage).
- Math: `$$` only (inline `$$x$$`); single `$` is off because prose quotes prices.
- Descriptions: 160 characters at most, enforced by the schema.

## Brad's request of 2026-12-22 (afternoon), in his words

"yes, keep going, add all the 'missed' and 'improvements', and I checked on my phone,
the text is fine but all the diagrams flow off the edge. Also, I just realized we MUST
add a 3d-printer section in order for this to make sense ... we must have some basics
before we launch!"

Plus, from the turn before: yes to rewriting the cross-site wording ("Exploring
Electronics", "Exploring Radio", "sister site") as internal references.

### Status

| # | Task | Status |
|---|------|--------|
| 1 | Phone: charts and route maps fit the screen (tall variants, shown by media query) | DONE: `chart-tall.svg`, `maps/<section>-tall.svg` (numbers only; the numbered topic cards are the legend), `maps/<section>/<topic>-tall.svg` (one column); CSS swaps at ≤ 560 px; pan script removed |
| 2 | Phone: Breadboards photo overflows (641 px); Tracks page 3 px over | DONE: `.prose img` capped; Tracks heading smaller on phones. 0 of 92 pages overflow at 390 and 360 px |
| 3 | Cross-site wording → internal references, at convert time (old sites keep theirs) | DONE: `one_site()` in convert.py: specific sentences, then patterns; "this site" → "this section". Anki deck names (*italic* or in code) stay "Exploring Radio/Electronics" because they are the real decks' names. Renaming the decks = a toolkit change, ask Brad |
| 4 | `tools/audit.py` in the build | DONE: runs last in `npm run build` (~1 s): links, anchors, missing files, old-site links, raw TeX, Material leftovers, title/h1/description. `npm run audit:phone` adds 390 + 360 px layout (~1 min, starts and stops its own server). Proven by planting each fault. First real catch: the home page had no h1 (fixed, hidden h1; home intro now lists sections from sections.json) |
| 5 | Contrast: depth blue text is 4.2:1; darken to ≥ 4.5:1 | DONE: `#31687f`, 4.7:1 (bay.py + global.css) |
| 6 | Page weight / speed (Brad: "the site is really slow") | DONE: each chart's still layer is a cached file in `public/charts/` (drawn by chart.py/maps.py, painted as `<image>`); paths simplified (Douglas–Peucker, 0.5 px, `bay.simplify`); Dusk colours baked into `bay.py`, CSS repaint rules removed. Home page 203 → 6 KB gz, section pages ~205 → 5–9 KB gz, backgrounds 7–34 KB gz each, cached. `astro preview` sends no compression; Cloudflare will |
| 7 | Progress on the chart: islands fill as articles are read (localStorage) | todo |
| 8 | Print view for the bench | DONE 2026-12-22 |
| 9 | Bench calculators: LED resistor, voltage divider, resistor colour code, wavelength → antenna length | DONE 2026-12-22 |
| 10 | "Used by" links across sections (Radio topics that build on an Electronics page) | DONE 2026-12-22 |
| 11 | 404 page, link-preview (Open Graph) images, chart-style favicon | DONE 2026-12-22 |
| 12 | 3D printing section (in progress: plumbing, island, overview and article 1 done; articles 2-4 to write): native content (no old repo); needs native-section support in `tools/structure.py`, an island + topic islands, colour (buoy green `#2c7a4b` pairs with Electronics' red), and basics articles written to `exploring_standards/core.md` | todo |
| 13 | Soldering: an article already exists (Electronics, Practical Tools, `tools/soldering`); decide with Brad whether it needs to be more visible for "flux" | ask Brad |
| 14 | Plex Sans as the default for small type (Brad said yes); remove the `?type=` mockup switch | DONE |

## 3D printing section (task 12): decisions

- Brad's printers (2026-12-22): Bambu Lab A1 mini now; a P2S arrives end of
  January 2027; a Voron 2.4 build planned by end of 2027. Examples use the A1 mini
  and Bambu Studio, written so they still hold on the P2S.
- Launch scope (Brad chose "Four articles"): how FDM printing works; filament
  materials (PLA, PETG, TPU); slicing; first print and calibration. One at a time,
  to the full standard in `exploring_standards/` (editorial, structure, figures).
- Native section: content written in `src/content/printing/` directly (no old repo),
  so convert.py must leave it alone and structure.py must read its nav from
  sections.json.

- Sources: `sources/printing.md` holds every number used, with URLs (Bambu
  datasheets for PLA Basic, PETG HF, TPU 95A HF; A1 mini specs).
- Native-section plumbing DONE: `printing` entry in sections.json (`native: true`,
  colour `#2c7a4b`, home island = free 0.608 km² island at [-64.3729, 44.2368]);
  structure.py `native_structure()`; convert.py skips native sections.
- Article 1 DRAFTED for Brad's review: `src/content/printing/how_fdm_printing_works.md`
  (~2,800 words, 0 em dashes, 5 figures from `illustrations/printing/how_fdm_printing_works.py`,
  5 practice problems, recap). Overview `printing_basics.md`. No flashcard deck yet: the
  toolkit builds decks from mkdocs repos; native decks need a toolkit change (ask Brad).
  Facts to confirm with Brad on his machine: none asserted beyond the sources; the article
  deliberately avoids saying which axis the A1 mini's bed moves on.
  Fact check caught 3 unsupported claims in the first draft (who patented FDM; UL news page
  saying PLA/PETG emit less; "comparable to typical indoor levels"). All rewritten to what
  the sources say; see sources/printing.md. Lesson: verify each claim against the page
  before drafting, not after.
- 2026-12-22: Bambu Studio's GitHub (profiles, PrintConfig.cpp tooltips, the A1 mini start G-code) is
  the primary source for slicer defaults and the pre-print calibration; all in sources/printing.md,
  pinned to commit 9d78c04. Article 1 must be corrected: plate temps per the profile (65 °C textured).
- Son's printer: UNKNOWN as of 2026-12-22. Brad: resin Prusa -> box says MK3S -> "nope. box is wrong. its a
  "bean" - may not even be a prusa". Seller said "the resin lasts a long time". Waiting on Brad for the label
  or a photo. MK3S sources stay in sources/printing.md (Prusa KB first layer article, MK3S+ handbook, PrusaSlicer
  profile @c2fb1ad) but are NOT to be used for the son's printer until it's identified. illustrations/printing/
  first_print.py's startup figure has an MK3S column: drop it if the printer isn't an MK3S.
- Article 2 DRAFTED: filament_materials.md (4 figures). Corrected before review: Bambu's impact numbers do
  NOT show PETG tougher than PLA (unnotched 31.5 vs 26.6, notched 6.2 vs 7.9).
- Article 3 DRAFTED: slicing.md (4 figures: layers, cutaway to scale, volume budget, threshold angle).
  Every quoted tooltip grep-verified in PrintConfig.cpp @9d78c04; the first-layer one is paraphrased (Bambu's
  typo "adhension"). Cube plastic (2.65 cm3, 3.3 g, walls 45 %) is an ESTIMATE computed in slicing.py, and
  the article says so. Added stage "## 2. From Model to Part" in printing_basics.md (stages come from the
  overview's numbered headings, NOT from extra nav entries).
- Build 97 pages, audit 0 faults, phone audit 0 faults (2026-12-22).
- Article 4 DRAFTED: first_print.md, A1 mini only (Brad: "yes finish it for the A1 mini"), 3 figures (startup,
  squish computed from the line model, mesh). Dialog tooltips verbatim from SelectMachine.cpp @9d78c04. PEI cleaning
  and "detach as the sheet cools" are attributed to Prusa's handbook, for its own plates. Printing Basics now 4 articles.
- Section charts graduated in true minutes (Brad: "can we do that for the subdomain maps?", 2026-12-22): neat_line moved
  to tools/bay.py, steps picked from the scale (0.1/0.2/0.5/1/2/5/10 minutes; labels first, bars divide them; phone
  charts use "grad big", 17px, sparser). SECTION_INSET 10 -> 34 with the canvas grown to keep 1180 x 540 inside the
  frame. Fixed: home chart longitude labels read "64°15′v.w". Electronics topic 2 moved ~25 m inland
  ([-64.341,44.2176] -> [-64.3413,44.2178]): it sat on the shore and failed islands --check once the grid shifted.
- Build 98 pages, audit 0 faults, phone audit 0 faults.
- (history) Article 4 (first print and calibration) still to write: filament materials, slicing, first print and calibration.
  Article 1's What's Next says "will compare" until article 2 lands; then make it a link.
- Was: Article 1 next: "How FDM Printing Works". Spine: a print is a stack of extruded
  lines, and strength, finish and failure trace back to the line, the layer and the
  bond between layers. Hook: a part is weaker standing up (PETG HF Z 23 vs X-Y 34 MPa).

## Done earlier today (see `.wolf/memory.md` in ~/notes for the detail)

All 85 pages converted; sections in one file; Dusk palette; figures relit; G-code
grammar; Radio descriptions trimmed (in `exploring_radio`); CNC spellings fixed (in
`exploring_cnc`); math fixed; footer credit shrunk; beacon moved onto Mosher Island.

## 2026-12-22 (late): resin topic, voyages
- Resin Printing topic (Brad: "we know for sure its a Kudo3d Bean - write an article about resin printing with that
  as the example printer"): resin_printing.md (overview) + how_resin_printing_works.md, 4 figures
  (illustrations/printing/how_resin_printing_works.py). New island [-64.3707, 44.2460]. Variant unknown: the article
  gives original Bean (manual v1.4: 47 µm, 2K LCD) and Bean HR (page: 31 µm, 4K mono LCD) side by side.
  Disposal: no source found, so it points to municipal household hazardous waste rules.
- Tracks -> Voyages (Brad: "Instead of tracks, we should use "voyages"", "keep up that kind of nautical word theme"):
  /voyages/, "Port of call N of M", "ports of call in X", legs kept. Code identifiers renamed too (VOYAGES, onVoyages,
  .voyage CSS). Site not live, so no redirect needed for /tracks/.
- OPEN: Brad asked where else to add nautical themes, a subtitle, and a logo. Suggestions given; waiting on his pick.
- Build 100 pages, audit 0 faults, phone audit 0 faults.
- Brad's picks (2026-12-22): subtitle "Soundings" ("Soundings from an Atlantic-based maker's bench"); logo = compass rose
  (needs a simpler 16 px icon version); build all three extras: "Uncharted waters" 404, "Notices to Mariners" what's-new
  page, "Position fix" reading progress on the section charts.
- Built 2026-12-22: tools/logo.py (compass rose with a nozzle at north; logo.svg, favicon.svg, src/assets/mark.svg;
  --check), header mark + subtitle stacked under the name (Brad: "Can we put the subtitle below "Flux & Filament"?"),
  cartouche subtitle "Soundings from…", 404 "Uncharted waters", /notices/ (Notices to Mariners, NOTMAR quote cited),
  Position fix (localStorage ff-read/ff-last; island tint, "N of M read", magenta ring on last topic; Clear button).
  Build 101 pages, 0 faults; phone audit 0 faults.
- OPEN: Brad asked what project write-ups will be called. Proposed "Log entries" / "Passages"; waiting on his pick.
- DECIDED (Brad, 2026-12-22): project write-ups are "Log entries" in "The Log". Build it with the first real project
  (no empty section). Selling things is a "remote possibility"; name DECIDED: "The Chandlery" (Brad: "The Chandlery it is"). Not built until there is something to sell.
- Second voyage "Model to Part" (tools/structure.py MODEL_TO_PART, hand-written, slugs checked): CNC axes, Reading
  G-code, then How FDM, Slicing, First Print. Reasons checked against the articles. Build 102 pages, 0 faults.
- Link previews (Brad: "yes, do the link-preview images"): tools/og.py (`npm run og`) draws public/og/{home,<section>}.png,
  1200x630, in headless Chromium with the site's own woff2 fonts (none installed system-wide). One image per section;
  Base.astro picks it by the URL's first segment. Full og:* set + twitter:card; og:url per page; og:title without the
  " | Flux & Filament" suffix. No --check (PNG bytes differ by renderer): rerun after a chart or logo change.
- Print view (Brad: "yes, do the print view"): @media print in global.css + a beforeprint/afterprint script in
  Base.astro that opens every folded solution and folds them back. White page; menus, side nav, contents, pager,
  voyage line, calculators, copy buttons hidden; outside links print their address; "Printed from <url>" footer;
  chart credit only on pages with a chart. Checked by printing first_print (10 pages) and /radio/ to PDF.
- Bench calculators (Brad: "keep going"): ::ledcalc (diodes_and_leds), ::dividercalc (voltage_divider), ::colourcalc
  (resistor_color_codes, draws the bands), ::antennacalc (dipoles_and_verticals). HTML in remark-flux.mjs, wiring in
  Calculators.astro, placed via convert.py INSERTS (before a heading) so a re-conversion keeps them. Each computes
  the article's own way (E12 round-up, 143/71.3 rules) and opens on the article's worked example; outputs checked
  in headless Chromium against the article's numbers. Build 102 pages, 0 faults; phone 0 faults.
- "Used in other sections" (Brad: "yes, do the "Used by" links"): src/data/usedby.ts reads every page's Markdown at
  build time for links into OTHER sections; the article template shows them after the prose, grouped by section.
  25 pages carry one (Magnetism most: 4 Radio + 1 CNC). Lead line says "link here", not "build on", since some
  linkers (Start Here) only point. Hidden in print. Build 102 pages, 0 faults; phone 0 faults.
- Editorial pass (started 2026-12-22): standards scan of the 7 native printing pages clean (0 em dashes in prose,
  leads, no stacked admonitions, links resolve); unspelled acronyms fixed (PETG, ABS, ASA, PLA, PEI, TPU, LCD, LED,
  FAQ, CNC). STILL TO DO: full read of filament_materials, slicing, first_print, resin; re-verify external links.
- Brad asked whether the design is bold/modern enough ("this isn't one of my strengths"). Honest answer: concept
  strong, home below the chart and the article head generic. Mockup (scratch only, mock.css + mock.js over a copy of
  dist, /tmp/claude-1000/s/448631984751/scratchpad/mock/): full-width chart hero, large intro, "Sections" as a
  legend row of four with chart thumbnails, two-column voyages, real type scale, phone header on one line with
  sideways-scrolling sections, article head with voyage folded into the trail and a lighter intro note, voyage line
  drawing itself on (reduced-motion respected). Sent as images; waiting on Brad's picks.
- Flashcard rename (Brad: "rename - no one would be using them anyways"): decks are built in the old repos'
  anki/site.toml; do it as part of go-live by moving the card sources here. Soldering stays a reference (Brad).
- REDESIGN BUILT (Brad: "yes, build the redesign into the site"): home = full-width chart, large intro, "Sections"
  legend (.legend/.legend-entry, chart thumbnails from /charts/<key>.svg, 4 across, 2 at tablet, thumbnail-left
  rows on phone), "Voyages" in two columns; .rule-title headings (also "The topics, in order" on section pages);
  voyage line draws on (reduced-motion respected); article title clamp(1.9rem..3.6rem) with hyphens; intro note as a
  section-colour rule; first paragraph a size up; voyage moved into the trail (.voyage-note) and its before/next into
  a .voyage-pager above the pager (the mockup had dropped that navigation); phone header one line, sections scroll
  sideways. Bugs 312 (flex nav min-width) and 313 (h1 long word; KaTeX MathML was a red herring). Build 102 pages,
  0 faults; phone 0 faults.
- Editorial pass FINISHED (2026-12-22): full read of all 7 native printing pages. Fixed: unsourced "enclosed printer"
  (filament_materials practice 1); unsourced tree-support benefits (slicing); first_print cited Slicing for the line
  model that lives in How FDM (3 places) and "a hundred times smaller" -> "about ten"; resin practice 2 now says
  "standard 0.4 mm nozzle"; FAQ link description. Every number recomputed; every quoted Bambu/Kudo3D/UL/PubChem
  claim re-checked against the source; all 22 outside links fetched and content-checked (GitHub folders and PubChem
  via their APIs). Build 102 pages, 0 faults; phone 0 faults.

## Go-live, steps 1-3 + local prep (2026-12-22, Brad: "ok keep going" on the plan)
- **Cut from the old repos.** The three old navs were frozen into sections.json (every section now has `nav`;
  `{slug,title}` where the nav label is shorter; `shelf: true`; `start`), and the `native` flag is gone.
  structure.py reads only this repo (Radio's Start Here from src/content). Proof: structure.json came out
  identical apart from the dropped `moved` field and one lede ("in this section", the converted text).
  The `moved`/"away" machinery (links to old sites, the prototype notice) is removed everywhere.
  convert.py is RETIRED: kept as the record, writes only with --overwrite; --check still passes.
- **Flashcards moved and renamed.** decks/{radio,electronics}/anki (site.toml + card sources) and
  decks/radio_exam (ISED deck builder + bank). Deck names "Flux & Filament::Radio" / "::Electronics";
  model_id, guid_namespace and tag_prefix frozen. tools/decks.py runs the exploring_toolkit builder in its
  Poetry env, writes each page's `deck:` front matter, and --check compares each .apkg's notes, deck and
  note type (files carry timestamps, so not bytes). All 268 article-card GUIDs and the exam deck's 984
  notes are identical to the old decks. Both flashcards guide pages rewritten for the new deck tree.
- **Checks.** `npm run check` = every generator's --check + decks. Build, audit, phone audit: 0 faults.
- **Redirect map.** tools/redirects.py --refresh read the three live sitemaps (88 URLs) into
  src/data/redirects.json (+ downloads and a per-host fallback); --check runs in every build and fails
  if a target isn't built. All old deck downloads exist here.
- **Deploy prep.** wrangler.jsonc (Workers static assets, 404 page, trailing slash); .node-version
  26.12.1 (Cloudflare's image has Python 3.14, so the audit can run there). README rewritten.
- Secrets/PII scan of all 646 files to be committed: clean.
- NEXT needs Brad's yes: first commit; GitHub repo (public/private?); then Cloudflare, DNS, redirects.
- 2026-12-22: first commit 9768daa pushed to the new PUBLIC repo github.com/bradpenney/flux_and_filament (Brad: public, direct to main, no PRs). Signature verified by GitHub. Next: Brad connects the repo in Cloudflare Workers Builds (no GHA needed).
- 2026-12-22 live: 102/102 pages match dist; search, og tags, 404, decks OK. Added tools/sitemap.py (in build) + public/robots.txt. DNS (via DDNS token, Brad asked): proxied AAAA 100:: for fluxandfilament.com, www.fluxandfilament.com, www.fluxandfilament.io. Certs cover apex + *.zone. Brad still to add: 2 redirect rules + Always Use HTTPS (token can't edit rules/settings).
- 2026-12-22: Brad added both redirect rules + Always Use HTTPS. Verified: every http/https apex/www on .com and .io 301s in ONE hop to https://fluxandfilament.io, same path, query kept; canonical answers 200.
- 2026-12-22: redirector/ Worker written (src/redirect.js pure + index.js; wrangler.jsonc with the 3 old hosts as custom domains; 9 node tests, all 88 pages). tools/redirects.py --live checks the real hosts (today 0/88: old sites still serve). Deploy waits on Brad.
- 2026-12-22: OLD SUBDOMAINS REDIRECTED (Brad's idea: Cloudflare redirect rules, no Worker; Worker draft deleted). Brad added 3 wildcard rules in bradpenney.io (https://<sec>.bradpenney.io/* -> https://fluxandfilament.io/<sec>/${1}, 301, keep query). I swapped the 3 CNAMEs (were bradpenney.github.io, dns-only) for proxied AAAA 100::. redirects.py --live: 88/88. Old deck download URLs now 404 (decks moved under /downloads/<sec>/), accepted. Rollback: delete the AAAA records, recreate CNAME -> bradpenney.github.io dns-only.
- 2026-12-22: THE CHART TABLE (Brad asked for a calculator catalogue). /chart-table/ shows all five calculators, grouped by section, each linked to its article (found from the content: the build fails if a calculator is in no article). Calculator HTML moved from remark-flux.mjs to src/plugins/calcs.mjs (CALCS + CALC_INFO names/descriptions). Linked from home (after Voyages), the footer and each section's ways-in (only sections with calculators). Build 103 pages, audit 0, phone audit 0, check passes.
