#!/usr/bin/env python3
"""Fetch the coastline the home chart is drawn from: the mouth of the LaHave River.

Run once, or when the chart's frame moves; chart.py reads the saved copy, so
the site builds offline and the chart stays deterministic.

    python3 tools/coast.py               # fetch, simplify, write tools/data/coast.json
    python3 tools/coast.py --from FILE   # the same, from an Overpass JSON response already saved

Coastline data © OpenStreetMap contributors, available under the Open Database
Licence (ODbL). The chart credits it in its cartouche.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "data" / "coast.json"
# generous around chart.py's frame, so every coastline that crosses it is whole
BBOX = (44.15, -64.55, 44.38, -64.15)  # south, west, north, east
QUERY = f'[out:json][timeout:120];way["natural"="coastline"]{BBOX};out geom;'.replace(" ", "")
SERVER = "https://overpass-api.de/api/interpreter"
TOLERANCE_M = 8.0  # Douglas-Peucker; the chart draws about 22 m to a pixel


def fetch() -> dict:
    data = urllib.parse.urlencode({"data": QUERY}).encode()
    for attempt in range(6):
        req = urllib.request.Request(SERVER, data=data, headers={"User-Agent": "flux-and-filament-chart/0.1"})
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.load(r)
        except Exception as e:  # the public server sheds load with 429/502/504
            print(f"attempt {attempt + 1}: {e}", file=sys.stderr)
            time.sleep(30)
    raise SystemExit("Overpass did not answer; try again later")


def simplify(pts: list[tuple[float, float]]) -> list[tuple[float, float]]:
    kx = math.cos(math.radians((BBOX[0] + BBOX[2]) / 2)) * 111_320
    ky = 111_320

    def dist(p, a, b):
        (px, py), (ax, ay), (bx, by) = [(q[0] * kx, q[1] * ky) for q in (p, a, b)]
        dx, dy = bx - ax, by - ay
        if dx == dy == 0:
            return math.hypot(px - ax, py - ay)
        t = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
        return math.hypot(px - ax - t * dx, py - ay - t * dy)

    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        if j <= i + 1:
            continue
        k, d = max(((m, dist(pts[m], pts[i], pts[j])) for m in range(i + 1, j)), key=lambda t: t[1])
        if d > TOLERANCE_M:
            keep[k] = True
            stack += [(i, k), (k, j)]
    return [p for p, kp in zip(pts, keep) if kp]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--from", dest="source", type=Path, help="an Overpass JSON response already saved")
    args = ap.parse_args()
    raw = json.loads(args.source.read_text()) if args.source else fetch()
    ways = []
    for w in raw["elements"]:
        pts = simplify([(g["lon"], g["lat"]) for g in w["geometry"]])
        ways.append([[round(x, 5), round(y, 5)] for x, y in pts])
    ways.sort()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "source": "OpenStreetMap natural=coastline ways, via the Overpass API",
        "licence": "© OpenStreetMap contributors, ODbL 1.0, https://www.openstreetmap.org/copyright",
        "fetched": date.today().isoformat(),
        "bbox": BBOX,
        "ways": ways,
    }, separators=(",", ":")) + "\n")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(ways)} ways, {sum(map(len, ways))} points")
    return 0


if __name__ == "__main__":
    sys.exit(main())
