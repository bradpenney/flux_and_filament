#!/usr/bin/env python3
"""Write dist/_headers: the security headers Cloudflare sends with every page.  Runs last in the build.

The content policy names each inline script by its hash, read from the built pages, so a script nobody
wrote can't run and an edited one is never forgotten. Inline event handlers (onclick="...") can't be
named that way: the build fails if a page has one. Styles may be inline, because the figures, the code
blocks and the maths carry style attributes. The /api/ answers come from worker/index.js, not from here.
This file is the same in substrate_site and flux_and_filament.
"""
from __future__ import annotations

import argparse
import re
import sys
from base64 import b64encode
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path

DIST = Path(__file__).resolve().parent.parent / "dist"
LONGEST = 2000  # Cloudflare drops a longer line
BEACON = "https://static.cloudflareinsights.com"  # Cloudflare Web Analytics, added at the edge; it reports to our own /cdn-cgi/rum


class Page(HTMLParser):
    """The inline scripts and event handlers of one page."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.scripts: list[str] = []
        self.handlers: list[str] = []
        self.open = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.handlers += [k for k in a if k.startswith("on")]
        self.open = tag == "script" and "src" not in a and a.get("type") in (None, "", "module", "text/javascript")
        if self.open:
            self.scripts.append("")

    def handle_data(self, data):
        if self.open:
            self.scripts[-1] += data

    def handle_endtag(self, tag):
        self.open = False


def main() -> int:
    argparse.ArgumentParser(description=__doc__.split("\n\n")[0]).parse_args()
    hashes: set[str] = set()
    faults = []
    for f in sorted(DIST.rglob("*.html")):
        page = Page()
        page.feed(f.read_text())
        hashes |= {f"'sha256-{b64encode(sha256(s.encode()).digest()).decode()}'" for s in page.scripts}
        faults += [f"{f.relative_to(DIST)}: {h}= would be blocked; use addEventListener" for h in page.handlers]
    policy = "; ".join([
        "default-src 'self'",
        f"script-src 'self' 'wasm-unsafe-eval' {BEACON} {' '.join(sorted(hashes))}",  # wasm: Pagefind's search
        "style-src 'self' 'unsafe-inline'", "img-src 'self' data:", "font-src 'self' data:",
        "object-src 'none'", "base-uri 'none'", "form-action 'self'", "frame-ancestors 'none'"])
    headers = {
        "Content-Security-Policy": policy,
        "Strict-Transport-Security": "max-age=31536000",
        "X-Content-Type-Options": "nosniff",
        "X-Frame-Options": "DENY",
        "Referrer-Policy": "strict-origin-when-cross-origin",
        "Permissions-Policy": "camera=(), geolocation=(), microphone=()",
    }
    faults += [f"{k} is {len(k + v) + 4} characters, over {LONGEST}" for k, v in headers.items() if len(k + v) + 4 > LONGEST]
    if faults:
        print("\n".join(faults), file=sys.stderr)
        return 1
    (DIST / "_headers").write_text("/*\n" + "".join(f"  {k}: {v}\n" for k, v in headers.items()))
    print(f"headers: {len(headers)}, naming {len(hashes)} inline scripts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
