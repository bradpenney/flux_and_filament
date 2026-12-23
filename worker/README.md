# The logbook

An optional sign-in that records which articles have been marked read, the same on every
device. Every page stays public and reads the same signed out; signing in only adds a
"Mark as read" button at the end of each article, ticks in the section contents and on a
topic's cards, and fills the section chart from the log instead of one browser's storage.

| Piece | What it does |
|---|---|
| `worker/index.js` | Runs first for `/api/*` only; everything else is `dist/` as before. Verifies the Cloudflare Access token, reads and writes the log in D1. |
| `worker/schema.sql` | The one table: `(email, path, read_at)`. |
| `worker/index.test.mjs` | `node --test worker/`: real RS256 tokens, forged and expired ones, cross-origin writes, open redirects. No dependencies. |
| `GET /api/audio/<section>/<slug>.mp3` | Narration for signed-in readers, from the private R2 bucket `flux-audio` (binding `AUDIO`), with byte ranges for seeking. `audio/render.py` makes and uploads the MP3s; `src/components/Listen.astro` plays them in reading order and marks each read when it ends. |
| `src/components/Logbook.astro` | The browser half. Asks the API only after "Sign in" has been used in that browser. |
| Cloudflare Access | Does the signing in (a one-time code by email): no passwords or sessions in this code. |

## Setting it up (once, in the Cloudflare dashboard)

1. **The database.** Workers & Pages → D1 SQL Database → Create, named `flux-logbook`.
   Open its Console, paste `worker/schema.sql`, and run it. Note the **Database ID**.
2. **Access.** Zero Trust (choose a team name the first time; the free plan covers this).
   One-time PIN is on by default under Settings → Authentication.
3. **The application.** Access → Applications → Add an application → Self-hosted.
   - Name: Flux logbook. Session duration: as long as you like (a month is comfortable).
   - Domain: `fluxandfilament.io`, path `api`.
   - Policy: Allow, Include → Emails → your own address. Only listed addresses can sign in.
   - After saving, note the application's **Audience (AUD) tag**, and the team domain,
     `<team>.cloudflareaccess.com`.
4. **Wire it in.** Add to `wrangler.jsonc` (none of these is a secret):

   ```jsonc
   "main": "worker/index.js",
   "assets": { …as now…, "binding": "ASSETS", "run_worker_first": ["/api/*"] },
   "d1_databases": [{ "binding": "DB", "database_name": "flux-logbook", "database_id": "<Database ID>" }],
   "vars": { "ACCESS_TEAM": "<team>.cloudflareaccess.com", "ACCESS_AUD": "<AUD tag>" }
   ```

   Push, and the Git build deploys the Worker with the site.

Until step 4 is in, the logbook code is inert, and the footer's Sign in link must not ship:
commit the logbook together with the `wrangler.jsonc` change.

## Signing in

Use "Sign in" at the foot of any page: Access asks for your email, sends a code, and returns
you to the page. To stop, use "Sign out" in the same place.
