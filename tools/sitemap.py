#!/usr/bin/env python3
"""Write dist/sitemap.xml, every built page, and dist/feed.xml, the newest articles, from the build itself.

Runs after `astro build`, so a page is listed exactly when it exists. The 404
page is left out. public/robots.txt points crawlers here.

    python3 tools/sitemap.py
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from email.utils import format_datetime
from pathlib import Path
from xml.sax.saxutils import escape
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"


def site() -> str:
    m = re.search(r"site:\s*'([^']+)'", (ROOT / "astro.config.mjs").read_text())
    if not m:
        raise SystemExit("astro.config.mjs has no site: '...'")
    return m.group(1).rstrip("/")


def feed(base: str, rels: list[str]) -> int:
    """The 30 newest articles as RSS."""
    items = []
    for r in rels:
        f = ROOT / "src/content" / f"{r}.md"
        if not f.is_file():
            continue
        head = f.read_text().split("\n---\n", 1)[0]
        meta = {k: json.loads(v) for k, v in re.findall(r'^(title|description|date): (".*")$', head, re.M)}
        when = datetime.fromisoformat(meta["date"]).replace(tzinfo=ZoneInfo("America/Halifax"))
        items.append((when, f"{base}/{r}/", meta["title"], meta["description"]))
    items = sorted(items, reverse=True)[:30]
    body = "".join(f"<item><title>{escape(t)}</title><link>{u}</link><guid>{u}</guid>"
                   f"<pubDate>{format_datetime(w)}</pubDate><description>{escape(d)}</description></item>\n" for w, u, t, d in items)
    (DIST / "feed.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
        f"<title>Flux &amp; Filament</title><link>{base}/</link><description>Soundings from an Atlantic-based maker's bench.</description>"
        f'<language>en-CA</language><atom:link href="{base}/feed.xml" rel="self" type="application/rss+xml"/>\n{body}</channel></rss>\n')
    return len(items)


def main() -> int:
    argparse.ArgumentParser(description=__doc__.split("\n\n")[0]).parse_args()
    if not DIST.is_dir():
        raise SystemExit("no dist/: build first")
    base = site()
    rels = sorted(f.parent.relative_to(DIST).as_posix() for f in DIST.rglob("index.html"))
    urls = [base + ("/" if r == "." else f"/{r}/") for r in rels]
    body = "".join(f"  <url><loc>{escape(u)}</loc></url>\n" for u in urls)
    (DIST / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n")
    print(f"sitemap: {len(urls)} pages; feed: {feed(base, rels)} articles")
    return 0


if __name__ == "__main__":
    sys.exit(main())
