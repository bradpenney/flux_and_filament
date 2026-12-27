# Flux & Filament

Electronics, Canadian amateur radio, CNC and 3D printing, written up at an
Atlantic maker's bench. Built with Astro, for fluxandfilament.io.

The Electronics, Radio and CNC sections were merged on 2026-12-22 from
exploring_electronics, exploring_radio and exploring_cnc. Their pages were
converted once, and `src/content/` is now the source: edit the pages here.
The old `<section>.bradpenney.io` addresses 301 to their pages here through
Cloudflare redirect rules in the bradpenney.io zone.

## Commands

```bash
npm install
npm run build          # site + Pagefind search -> dist/, then the audit and the redirect check
npm run check          # every generator's --check, and the decks (needs ../exploring_toolkit)
npm run audit:phone    # the audit plus every page laid out at 390 and 360 px (~1 min)
npm run preview        # serve dist/ on 0.0.0.0:4471 (reachable from the LAN)
npm run decks          # rebuild the flashcard decks and each page's deck front matter
npm run og             # the link-preview images -> public/og/
```

The generators, each with `--check` to fail if its output is stale:

```bash
python3 tools/structure.py    # sections.json navs + overview stages + Radio's Start Here -> src/data/structure.json
python3 tools/relief.py       # the carved charts, home and sections -> public/images/relief/ (needs numpy and Pillow)
python3 tools/maps.py         # topic route maps -> src/assets/maps/
python3 tools/islands.py      # free islands for a new section; --check: one island per thing
python3 tools/logo.py         # the compass-rose mark, logo and favicon
python3 tools/decks.py        # flashcard decks -> public/downloads/<section>/ (runs in exploring_toolkit's environment)
python3 tools/redirects.py    # --check: every old address maps to a built page
```

Run the first three in that order: each reads what the one before wrote. Run once,
with the network: `tools/coast.py` (OpenStreetMap's coastline -> `tools/data/coast.json`)
and `tools/terrain.py` (NRCan CDEM heights -> `tools/data/terrain.json`).

`npm run build` passes `--force`, because Astro's content cache does not know a
topic page's route map changed.

`tools/convert.py` is retired: it is the record of how the old MkDocs pages were
converted, and it writes only with `--overwrite`, which would discard every edit
made since.

## How the pages are written

Standard Markdown with remark directives, rendered by `src/plugins/remark-flux.mjs`:
`:::tip[Title]{collapsed}` and the other admonitions, `:::about` (the opening note),
`:::cards`, `:::recap`, `::::question`, `::topicmap`, `::flashcards` (from the
page's `deck` front matter), and the calculators (`::dbcalc`, `::ledcalc`,
`::dividercalc`, `::colourcalc`, `::antennacalc`), wired by
`src/components/Calculators.astro` in plain script.

## Structure

The reading order is the product, and it is shown a level at a time:

1. **Home**: the chart and one entry per section, then the voyages. No topics.
2. **Section**: a chart of its topics as numbered islands on a route, then one
   card per topic (what it covers, its stage names, how many articles). No
   articles.
3. **Topic**: the overview page. Its intro, a route map of its articles grouped
   by stage, then each stage's articles as cards.
4. **Article**: the sidebar, breadcrumb, voyage position and pager take over.

`src/data/sections.json` gives each section's topics in order: each with its
overview page and its pages (a `{slug, title}` entry where the nav label is
shorter than the page's heading), an optional `shelf` beside the topics, and an
optional Start Here page. `tools/structure.py` adds each overview's numbered
stages and the voyages, and fails if an overview's stages and the nav disagree
about a topic's pages. **Voyages** are routes across sections: Electricity to
Radio (from Radio's Start Here page) and Model to Part (`MODEL_TO_PART` in
structure.py).

## Flashcards

Per-article Anki decks for Electronics and Radio, from card sources in
`decks/<section>/anki/articles/`, built by the shared builder in
`source_code/exploring_toolkit`, plus the ISED exam-prep deck from
`decks/radio_exam/`. The decks are named *Flux & Filament::Radio* and
*Flux & Filament::Electronics*. The model IDs, GUID namespaces and tag prefixes
are frozen from the old sites, so re-importing updates cards in place.

## Redirects

`src/data/redirects.json` maps every page in the old sites' sitemaps to its new
address, with each old host's downloads and a fallback to its section. Whatever
serves the old hosts reads it.

## Design

The home chart is a topographic chart of the mouth of the LaHave River,
Nova Scotia, up past Riverport: OpenStreetMap's coastline and NRCan's heights
(both credited under the home chart and in the footer), with nothing named but the
sections. Electronics is Cape LaHave Island, CNC is Bush Island, Radio is
Mosher Island at the entrance, and 3D Printing has its own island; a future
section takes another.

Each section chart is a close-up of real islands near its own: one island per
topic (`topic_islands` in `src/data/sections.json`, never one island for two topics),
numbered in reading order, joined by a route through the water. A new topic
needs a new island there, or the build stops and says so. `tools/bay.py` holds
what they share: the projection, the coast and
the flood-filled sea. `tools/relief.py` draws them as layered wood, each section's
islands in its own material (`MADE_OF`): a new section needs one there.

The page is warm-grey chart paper, with chart ink, depth-blue contours, and
chart magenta (charts mark radio beacons in magenta) for links and Radio.
Literata for prose, IBM Plex Sans for small labels, IBM Plex Mono for code. The
palette is baked into `tools/bay.py`, because the charts' still layers are
cached images that page CSS can't repaint. The vocabulary is nautical where it
helps: voyages, ports of call, Notices to Mariners (every article, newest
first), Uncharted waters (the 404).

## Adding a section

A section is defined in one place, `src/data/sections.json`: its name, colour,
blurb, its island on the home chart, the soundings around it, one island per
topic for its section chart, and its nav.

1. `python3 tools/islands.py` lists the islands nothing uses yet, biggest first,
   with a point inside each. About 0.1 km² and up reads on the home chart; the
   small ones suit topics on a close-up.
2. Add the entry, with a colour unlike the others that reads on the warm grey.
3. `python3 tools/islands.py --check` fails if any island stands for two things,
   judged at the scale each chart is drawn.
4. Run the generators and the build. Anything missing stops the build with a
   message naming what to add; nothing is skipped silently.

The home chart's frame has room to widen west or east if the mouth runs out of
free islands.

## Licence

[MIT](LICENSE), the articles and figures included, except what belongs to others:

- the coastline (`tools/data/coast.json`): © OpenStreetMap contributors, [ODbL](https://opendatacommons.org/licenses/odbl/)
- the heights (`tools/data/terrain.json`): Natural Resources Canada, [Open Government Licence – Canada](https://open.canada.ca/en/open-government-licence-canada)
- photographs credited to someone else in the article that shows them, under the licence named there
