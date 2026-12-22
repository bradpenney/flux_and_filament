#!/usr/bin/env python3
"""The old maker sites' addresses, mapped page by page to their new ones.

src/data/redirects.json holds, for each old host, every page its sitemap
listed and the page it now lives at here, plus where anything else on that
host goes (the section's front page) and where its deck downloads went.
Whatever serves the redirects reads that file; this tool writes and checks it.

    python3 tools/redirects.py --refresh   # re-read the old sites' live sitemaps, rewrite the file
    python3 tools/redirects.py --check     # fail unless every target is a page in dist/ (run after a build)
    python3 tools/redirects.py --live      # every old address answers 301 to its target, which answers 200 (network)

--refresh only works while the old sites are still up; once they redirect,
the file is the record. An old page whose slug didn't carry over goes in
MANUAL below.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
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


class NoFollow(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None  # report the redirect itself, don't follow it


def status(url: str) -> tuple[int, str]:
    """A HEAD request's status and Location, without following a redirect."""
    opener = urllib.request.build_opener(NoFollow)
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": UA})
    try:
        with opener.open(req, timeout=30) as r:
            return r.status, r.headers.get("Location", "")
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Location", "")


def live(data: dict) -> int:
    """Each old page must 301 to exactly its target, and the target must answer 200."""
    site = "https://fluxandfilament.io"
    bad, n = [], 0
    for host, v in data.items():
        for old, new in v["pages"].items():
            n += 1
            code, loc = status(f"https://{host}{old}")
            if code != 301 or loc != site + new:
                bad.append(f"{host}{old}: {code} {loc or '(no Location)'}, want 301 {site + new}")
                continue
            code, _ = status(site + new)
            if code != 200:
                bad.append(f"{site + new}: {code}, want 200")
    for b in bad:
        print(f"bad: {b}")
    print(f"live: {n - len(bad)} of {n} old addresses redirect to a working page")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--refresh", action="store_true", help="re-read the old sitemaps and rewrite the file")
    g.add_argument("--check", action="store_true", help="fail unless every target is a built page")
    g.add_argument("--live", action="store_true", help="request every old address and its target (network)")
    args = ap.parse_args()
    if args.live:
        return live(json.loads(OUT.read_text()))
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
