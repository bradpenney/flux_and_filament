#!/usr/bin/env python3
"""Write dist/sitemap.xml: every built page, from the build itself.

Runs after `astro build`, so a page is listed exactly when it exists. The 404
page is left out. public/robots.txt points crawlers here.

    python3 tools/sitemap.py
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"


def site() -> str:
    m = re.search(r"site:\s*'([^']+)'", (ROOT / "astro.config.mjs").read_text())
    if not m:
        raise SystemExit("astro.config.mjs has no site: '...'")
    return m.group(1).rstrip("/")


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
    print(f"sitemap: {len(urls)} pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
