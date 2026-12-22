#!/usr/bin/env python3
"""The old maker sites' addresses, mapped page by page to their new ones.

src/data/redirects.json holds, for each old host, every page its sitemap
listed and the page it now lives at here, plus where anything else on that
host goes (the section's front page) and where its deck downloads went.
Whatever serves the redirects reads that file; this tool writes and checks it.

    python3 tools/redirects.py --refresh   # re-read the old sites' live sitemaps, rewrite the file
    python3 tools/redirects.py --check     # fail unless every target is a page in dist/ (run after a build)

--refresh only works while the old sites are still up; once they redirect,
the file is the record. An old page whose slug didn't carry over goes in
MANUAL below.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).parent))
from bay import sections  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src" / "data" / "redirects.json"
DIST = ROOT / "dist"
UA = "flux-and-filament-chart/0.1"
# old path -> new path, for pages that didn't keep their slug (none so far)
MANUAL: dict[str, dict[str, str]] = {}


def sitemap(host: str) -> list[str]:
    req = urllib.request.Request(f"https://{host}/sitemap.xml", headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        xml = r.read().decode()
    return [urlsplit(u).path for u in re.findall(r"<loc>([^<]+)</loc>", xml)]


def built(path: str) -> bool:
    """Is this site path a page (or file) in dist/?"""
    rel = path.lstrip("/")
    f = DIST / rel
    return (f / "index.html").is_file() if path.endswith("/") else f.is_file()


def refresh() -> dict:
    out = {}
    for key, s in sections().items():
        if "old" not in s:
            continue
        host = urlsplit(s["old"]).netloc
        pages = {}
        for path in sitemap(host):
            pages[path] = MANUAL.get(host, {}).get(path) or (f"/{key}/" if path == "/" else f"/{key}{path}")
        out[host] = {
            "section": key,
            "pages": dict(sorted(pages.items())),
            "downloads": {"from": "/downloads/", "to": f"/downloads/{key}/"},
            "otherwise": f"/{key}/",
        }
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--refresh", action="store_true", help="re-read the old sitemaps and rewrite the file")
    g.add_argument("--check", action="store_true", help="fail unless every target is a built page")
    args = ap.parse_args()
    if args.refresh:
        data = refresh()
        OUT.write_text(json.dumps(data, indent=2) + "\n")
        print(f"wrote {OUT.relative_to(ROOT)}: " + ", ".join(f"{h} {len(v['pages'])}" for h, v in data.items()))
    data = json.loads(OUT.read_text())
    if not DIST.is_dir():
        raise SystemExit("no dist/: build first")
    bad = [f"{host}{old} -> {new}" for host, v in data.items()
           for old, new in [*v["pages"].items(), ("(other)", v["otherwise"])] if not built(new)]
    for b in bad:
        print(f"no page: {b}")
    if bad:
        return 1
    print("redirects: " + ", ".join(f"{h} {len(v['pages'])} pages" for h, v in data.items()) + ", every target built")
    return 0


if __name__ == "__main__":
    sys.exit(main())
