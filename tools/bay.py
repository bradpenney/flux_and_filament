#!/usr/bin/env python3
"""Shared drawing for the charts: the projection, the sea and the land.

tools/relief.py draws every chart, and tools/islands.py checks them, from the
real coast at the mouth of the LaHave from tools/data/: OpenStreetMap's
coastline (coast.py) and NRCan's heights (terrain.py). Not a script.
"""
from __future__ import annotations

import base64
import json
import math
import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COAST = ROOT / "tools" / "data" / "coast.json"
TERRAIN = ROOT / "tools" / "data" / "terrain.json"

SECTIONS_JSON = ROOT / "src" / "data" / "sections.json"


def sections() -> dict:
    """Every section, in nav order, from src/data/sections.json (the one place a section is defined)."""
    return json.loads(SECTIONS_JSON.read_text())["sections"]


CELL = 4   # contour grid step, px
FINE = 2   # land grid step, px

# the site's Dusk palette (src/styles/global.css :root), baked in: chart backgrounds are
# drawn as cached images, which page CSS cannot repaint
INK = "#1f2b31"
DEPTH = "#31687f"     # 4.7:1 on the page: soundings and stage names are text
SHOAL = "#cfdadb"
LAND = "#eadcae"
WATER = "#e4e0d9"
MAGENTA = "#a3166a"
BROWN = "#9a7446"


class View:
    """A rectangle of true longitude and latitude drawn into w x h px, inset px from the edge."""

    def __init__(self, w: int, h: int, inset: int, west: float, east: float, south: float):
        self.w, self.h, self.inset = w, h, inset
        self.west, self.east, self.south = west, east, south
        self.px_lon = (w - 2 * inset) / (east - west)
        self.px_lat = self.px_lon / math.cos(math.radians(south + 0.02))
        self.north = south + (h - 2 * inset) / self.px_lat

    def project(self, lon: float, lat: float) -> tuple[float, float]:
        return self.inset + (lon - self.west) * self.px_lon, self.inset + (self.north - lat) * self.px_lat

    def unproject(self, x: float, y: float) -> tuple[float, float]:
        return self.west + (x - self.inset) / self.px_lon, self.north - (y - self.inset) / self.px_lat

    def metres_per_px(self) -> float:
        return 111_320 / self.px_lat


class Terrain:
    """Land heights in metres (tools/terrain.py), sampled bilinearly."""

    def __init__(self):
        t = json.loads(TERRAIN.read_text())
        self.s, self.w, self.n, self.e = t["bbox"]
        self.step, self.cols, self.rows = t["step"], t["cols"], t["rows"]
        raw = zlib.decompress(base64.b64decode(t["heights"]))
        self.h = struct.unpack(f"<{self.cols * self.rows}h", raw)

    def at(self, lon: float, lat: float) -> float:
        fx = min(self.cols - 1.001, max(0.0, (lon - self.w) / self.step))
        fy = min(self.rows - 1.001, max(0.0, (self.n - lat) / self.step))
        i, j = int(fx), int(fy)
        dx, dy = fx - i, fy - j
        h = self.h
        c = self.cols
        top = h[j * c + i] * (1 - dx) + h[j * c + i + 1] * dx
        bot = h[(j + 1) * c + i] * (1 - dx) + h[(j + 1) * c + i + 1] * dx
        return top * (1 - dy) + bot * dy


def marching(level: float, g: list[list[float]], cell: int = CELL) -> list[list[tuple[float, float]]]:
    """Contour polylines at level, joined end to end (closed loops repeat)."""
    ny, nx = len(g), len(g[0])

    def lerp(p, q, vp, vq):
        t = (level - vp) / (vq - vp)
        return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))

    segs = []
    for j in range(ny - 1):
        row, below = g[j], g[j + 1]
        for i in range(nx - 1):
            v = [row[i], row[i + 1], below[i + 1], below[i]]
            inside = [x >= level for x in v]
            if all(inside) or not any(inside):
                continue
            pts = [(i * cell, j * cell), ((i + 1) * cell, j * cell),
                   ((i + 1) * cell, (j + 1) * cell), (i * cell, (j + 1) * cell)]
            cross = []
            for e in range(4):
                a, b = e, (e + 1) % 4
                if inside[a] != inside[b]:
                    cross.append(lerp(pts[a], pts[b], v[a], v[b]))
            if len(cross) == 2:
                segs.append((cross[0], cross[1]))
            elif len(cross) == 4:  # saddle: pair by centre value
                if sum(v) / 4 >= level:
                    segs += [(cross[0], cross[1]), (cross[2], cross[3])]
                else:
                    segs += [(cross[0], cross[3]), (cross[1], cross[2])]

    key = lambda p: (round(p[0], 3), round(p[1], 3))
    ends: dict = {}
    for s in segs:
        for p in s:
            ends.setdefault(key(p), []).append(s)
    used, lines = set(), []
    for s in segs:
        if id(s) in used:
            continue
        used.add(id(s))
        line = [s[0], s[1]]
        while True:
            nxt = [t for t in ends[key(line[-1])] if id(t) not in used]
            if not nxt:
                break
            t = nxt[0]
            used.add(id(t))
            line.append(t[1] if key(t[0]) == key(line[-1]) else t[0])
        lines.append(line)
    return lines


def chaikin(pts, rounds=2):
    closed = len(pts) > 2 and math.dist(pts[0], pts[-1]) < 1e-6
    for _ in range(rounds):
        new = []
        for k in range(len(pts) - 1):
            (x0, y0), (x1, y1) = pts[k], pts[k + 1]
            new += [(0.75 * x0 + 0.25 * x1, 0.75 * y0 + 0.25 * y1),
                    (0.25 * x0 + 0.75 * x1, 0.25 * y0 + 0.75 * y1)]
        if closed:
            new.append(new[0])
        else:
            new = [pts[0]] + new + [pts[-1]]
        pts = new
    return pts


def simplify(pts, eps: float = 0.5):
    """Douglas-Peucker: drop points within eps px of the line their neighbours make (invisible at 1:1)."""
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        (x0, y0), (x1, y1) = pts[i], pts[j]
        dx, dy = x1 - x0, y1 - y0
        n = math.hypot(dx, dy) or 1e-9
        best, at = 0.0, -1
        for k in range(i + 1, j):
            d = abs(dy * (pts[k][0] - x0) - dx * (pts[k][1] - y0)) / n if n > 1e-9 else math.dist(pts[k], pts[i])
            if d > best:
                best, at = d, k
        if best > eps:
            keep[at] = True
            stack += [(i, at), (at, j)]
    return [p for p, k in zip(pts, keep) if k]


def path(pts, step: float = 2.5) -> str:
    thin = [pts[0]]
    for p in pts[1:-1]:
        if math.dist(p, thin[-1]) >= step:
            thin.append(p)
    thin.append(pts[-1])
    closed = math.dist(thin[0], thin[-1]) < 1e-6
    pts = simplify(thin) if len(thin) > 3 else thin
    if closed and math.dist(pts[0], pts[-1]) >= 1e-6:
        pts.append(pts[0])
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + (" Z" if math.dist(pts[0], pts[-1]) < 1e-6 else "")


def inside(pt, poly) -> bool:
    x, y, hit = pt[0], pt[1], False
    for (x0, y0), (x1, y1) in zip(poly, poly[1:]):
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
            hit = not hit
    return hit


class Sea:
    """The land and water of a view, on a FINE grid.

    The coastline is drawn as walls and the sea flooded in: from the view's
    south-east corner (open Atlantic) for the home chart, or, for a close-up,
    from every cell the home chart already knows to be well out on the water.
    """

    def __init__(self, view: View, ref: "Sea | None" = None):
        self.view = view
        nx, ny = view.w // FINE + 1, view.h // FINE + 1
        self.nx, self.ny = nx, ny
        wall = bytearray(nx * ny)
        for way in json.loads(COAST.read_text())["ways"]:
            pts = [view.project(*p) for p in way]
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                if max(x0, x1) < -FINE or min(x0, x1) > view.w + FINE or max(y0, y1) < -FINE or min(y0, y1) > view.h + FINE:
                    continue
                n = max(1, int(math.dist((x0, y0), (x1, y1)) / (FINE * 0.4)))
                for k in range(n + 1):
                    i = round((x0 + (x1 - x0) * k / n) / FINE)
                    j = round((y0 + (y1 - y0) * k / n) / FINE)
                    if 0 <= i < nx and 0 <= j < ny:
                        wall[j * nx + i] = 1
        sea = bytearray(nx * ny)
        if ref is None:
            seeds = [(ny - 1) * nx + nx - 1]
            assert not wall[seeds[0]], "the south-east corner should be open sea"
        else:
            seeds = []
            for c in range(0, nx * ny, 7):
                if wall[c]:
                    continue
                lon, lat = view.unproject((c % nx) * FINE, (c // nx) * FINE)
                hx, hy = ref.view.project(lon, lat)
                if 0 <= hx <= ref.view.w and 0 <= hy <= ref.view.h and ref.dist[ref.at(hx, hy)] > 8:
                    seeds.append(c)
            assert seeds, "no open water in this view"
        for c in seeds:
            sea[c] = 1
        todo = list(seeds)
        while todo:
            c = todo.pop()
            i, j = c % nx, c // nx
            for d, ok in ((-1, i > 0), (1, i < nx - 1), (-nx, j > 0), (nx, j < ny - 1)):
                n = c + d
                if ok and not sea[n] and not wall[n]:
                    sea[n] = 1
                    todo.append(n)
        self.land = [0.0 if sea[c] else 0.5 if wall[c] else 1.0 for c in range(nx * ny)]
        # which island each piece of land is, and each cell's distance to the nearest land
        label = [0] * (nx * ny)
        count = 0
        for c in range(nx * ny):
            if self.land[c] > 0 and not label[c]:
                count += 1
                label[c] = count
                todo = [c]
                while todo:
                    a = todo.pop()
                    i, j = a % nx, a // nx
                    for di in (-1, 0, 1):
                        for dj in (-1, 0, 1):
                            if 0 <= i + di < nx and 0 <= j + dj < ny:
                                b = a + di + dj * nx
                                if self.land[b] > 0 and not label[b]:
                                    label[b] = count
                                    todo.append(b)
        big = 1e9
        dist = [0.0 if label[c] else big for c in range(nx * ny)]
        near = label[:]
        diag = math.sqrt(2) * FINE
        for order, steps in ((range(nx * ny), ((-1, FINE), (-nx, FINE), (-nx - 1, diag), (-nx + 1, diag))),
                             (range(nx * ny - 1, -1, -1), ((1, FINE), (nx, FINE), (nx + 1, diag), (nx - 1, diag)))):
            for c in order:
                i = c % nx
                for d, cost in steps:
                    n = c + d
                    if 0 <= n < nx * ny and abs(n % nx - i) <= 1 and dist[n] + cost < dist[c]:
                        dist[c], near[c] = dist[n] + cost, near[n]
        self.label, self.dist, self.near = label, dist, near

    def at(self, x, y):
        c = min(self.ny - 1, max(0, round(y / FINE))) * self.nx + min(self.nx - 1, max(0, round(x / FINE)))
        return c

    def island(self, lonlat) -> int:
        lab = self.label[self.at(*self.view.project(*lonlat))]
        assert lab, f"{lonlat} is not on land"
        return lab

    def size(self, lab: int) -> float:
        """An island's radius, px, as a circle of its area."""
        return math.sqrt(sum(1 for v in self.label if v == lab) * FINE * FINE / math.pi)

    def coast(self):
        nx = self.nx
        g = [[self.land[j * nx + i] for i in range(nx)] for j in range(self.ny)]
        # soften the grid's staircase before tracing
        soft = [[sum(g[jj][ii] for jj in (j - 1, j, j + 1) for ii in (i - 1, i, i + 1)) / 9
                 if 0 < i < nx - 1 and 0 < j < self.ny - 1 else 0.0 for i in range(nx)] for j in range(self.ny)]
        return [chaikin(l, 2) for l in marching(0.5, soft, FINE) if len(l) > 5]


# the whole river mouth, 64°32′ to 64°10′ W, from just south of the islands to past Riverport: the ground
# every close-up is judged against, and where tools/islands.py looks for free islands
HOME = View(1200, 600, 34, -(64 + 32 / 60), -(64 + 10 / 60), 44 + 11.2 / 60)
