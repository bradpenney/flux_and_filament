#!/usr/bin/env python3
"""Fetch the land heights the home and section charts are drawn with.

Reads Mapzen's Terrarium elevation tiles from the AWS Terrain Tiles open
dataset (no key), decodes them with the standard library, and stores a grid of
heights in whole metres over the chart's area as tools/data/terrain.json,
so the site builds offline and the charts stay deterministic.

    python3 tools/terrain.py            # fetch (cached in ~/.cache/flux-terrain), write the grid

Heights in Canada come from Natural Resources Canada's Canadian Digital
Elevation Model, under the Open Government Licence - Canada; the charts credit
it beside the OpenStreetMap coastline.
"""
from __future__ import annotations

import argparse
import base64
import json
import math
import struct
import sys
import urllib.request
import zlib
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "data" / "terrain.json"
CACHE = Path.home() / ".cache" / "flux-terrain"
ZOOM = 13                  # about 11 m to a pixel at this latitude
STEP = 1 / 2400            # grid step in degrees: about 35 m north-south
URL = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"
# the home chart's frame (tools/chart.py) with a margin: south, west, north, east
BBOX = (44.17, -64.55, 44.33, -64.15)


def tile_of(lon: float, lat: float, z: int) -> tuple[float, float]:
    n = 2 ** z
    x = (lon + 180) / 360 * n
    y = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
    return x, y


def png_rgb(data: bytes) -> tuple[int, int, list[bytes]]:
    """Decode an 8-bit RGB or RGBA PNG: (width, height, rows of RGB bytes)."""
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    pos, idat, width = 8, b"", 0
    while pos < len(data):
        length, kind = struct.unpack(">I4s", data[pos:pos + 8])
        body = data[pos + 8:pos + 8 + length]
        if kind == b"IHDR":
            width, height, depth, colour = struct.unpack(">IIBB", body[:10])
            assert depth == 8 and colour in (2, 6), (depth, colour)
            bpp = 3 if colour == 2 else 4
        elif kind == b"IDAT":
            idat += body
        pos += 12 + length
    raw = zlib.decompress(idat)
    stride = width * bpp
    rows, prev = [], bytearray(stride)
    for r in range(height):
        f = raw[r * (stride + 1)]
        line = bytearray(raw[r * (stride + 1) + 1:(r + 1) * (stride + 1)])
        for i in range(stride):
            a = line[i - bpp] if i >= bpp else 0
            b = prev[i]
            c = prev[i - bpp] if i >= bpp else 0
            if f == 1:
                line[i] = (line[i] + a) & 255
            elif f == 2:
                line[i] = (line[i] + b) & 255
            elif f == 3:
                line[i] = (line[i] + (a + b) // 2) & 255
            elif f == 4:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                line[i] = (line[i] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        rows.append(bytes(line) if bpp == 3 else bytes(v for k, v in enumerate(line) if k % 4 != 3))
        prev = line
    return width, height, rows


def tile(z: int, x: int, y: int) -> list[bytes]:
    path = CACHE / f"{z}_{x}_{y}.png"
    if not path.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(URL.format(z=z, x=x, y=y), headers={"User-Agent": "flux-and-filament-chart/0.1"})
        with urllib.request.urlopen(req, timeout=60) as r:
            path.write_bytes(r.read())
    return png_rgb(path.read_bytes())[2]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.parse_args()
    south, west, north, east = BBOX
    cols = round((east - west) / STEP) + 1
    rows = round((north - south) / STEP) + 1
    tiles: dict = {}
    heights = []
    for j in range(rows):
        lat = north - j * STEP
        for i in range(cols):
            lon = west + i * STEP
            tx, ty = tile_of(lon, lat, ZOOM)
            key = (int(tx), int(ty))
            if key not in tiles:
                tiles[key] = tile(ZOOM, *key)
            px = min(255, int((tx - key[0]) * 256))
            py = min(255, int((ty - key[1]) * 256))
            r, g, b = tiles[key][py][px * 3:px * 3 + 3]
            heights.append(round(r * 256 + g + b / 256 - 32768))
    packed = base64.b64encode(zlib.compress(struct.pack(f"<{len(heights)}h", *heights), 9)).decode()
    OUT.write_text(json.dumps({
        "source": "AWS Terrain Tiles (Mapzen Terrarium), zoom %d" % ZOOM,
        "licence": "Canadian Digital Elevation Model, Natural Resources Canada, Open Government Licence - Canada",
        "bbox": BBOX, "step": STEP, "cols": cols, "rows": rows,
        "heights": packed,
    }) + "\n")
    print(f"wrote {OUT.relative_to(ROOT)}: {cols}x{rows} heights from {len(tiles)} tiles, "
          f"{min(heights)}..{max(heights)} m, {OUT.stat().st_size // 1024} KiB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
