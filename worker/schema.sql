-- The logbook's one table: which pages each signed-in reader has marked read.
-- Apply once, in the Cloudflare dashboard (D1 → flux-logbook → Console), or with
--   npx wrangler d1 execute flux-logbook --remote --file worker/schema.sql
CREATE TABLE IF NOT EXISTS progress (
  email   TEXT NOT NULL,   -- from the Cloudflare Access token, lower-cased
  path    TEXT NOT NULL,   -- the page's pathname, /section/slug/
  read_at TEXT NOT NULL,   -- ISO 8601, UTC, when it was first marked read
  PRIMARY KEY (email, path)
);
