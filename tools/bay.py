#!/usr/bin/env python3
"""Shared drawing for the charts: the projection, the sea and the land.

tools/chart.py (the home chart) and tools/maps.py (the section charts) both
draw real coast at the mouth of the LaHave from tools/data/: OpenStreetMap's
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
TINTS = [(20, "#e1d19c"), (40, "#d8c48a"), (60, "#cfb679"), (80, "#c4a768")]  # hypsometric bands above LAND
SHORE = [5, 12, 22, 36]  # depth lines, px from land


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


# a neat line's graduation, in minutes of arc: the scale picks from these, so a close-up chart
# of a few islands is marked in tenths of a minute and the whole river mouth in whole minutes
STEPS = (0.1, 0.2, 0.5, 1, 2, 5, 10)   # no quarters: a label needs at most one decimal of a minute


def _step(px_per_min: float, least_px: float, divides: float = 0) -> float:
    """The finest step at least least_px apart (that divides `divides` evenly, if given)."""
    for s in STEPS:
        if s * px_per_min >= least_px and (not divides or abs(divides / s - round(divides / s)) < 1e-9):
            return s
    return divides or STEPS[-1]


def _angle(deg: float, step: float, hemi: str) -> str:
    """64.3729 -> 64°22.4′ with as many decimals of a minute as the step needs."""
    total = round(abs(deg) * 60 / step) * step
    d, m = divmod(total, 60)
    places = 0 if step >= 1 else (1 if round(step * 10, 6) == round(step * 10) else 2)
    return f"{int(round(d))}°{m:0{3 + places if places else 2}.{places}f}′{hemi}"


def neat_line(v: "View", band: int = 14, big: bool = False) -> list[str]:
    """A double frame whose bar alternates every graduation, with the true minutes labelled along
    the top (longitude) and the right (latitude), as on the home chart. The steps come from the scale.
    big: a phone chart, whose labels are drawn larger and so need more room between them."""
    o, i = v.inset - band, v.inset
    parts = [f'<rect x="{o}" y="{o}" width="{v.w - 2 * o}" height="{v.h - 2 * o}" fill="none" stroke="{INK}" stroke-width="1.2"/>',
             f'<rect x="{i}" y="{i}" width="{v.w - 2 * i}" height="{v.h - 2 * i}" fill="none" stroke="{INK}" stroke-width="0.8"/>']
    per_lon, per_lat = v.px_lon / 60, v.px_lat / 60          # px per minute
    cls = "grad big" if big else "grad"
    # labels first, then the finest bar that divides them, so every label sits on a bar's edge
    lon_lab = _step(per_lon, 210 if big else 150); lon_bar = _step(per_lon, 40, lon_lab)
    lat_lab = _step(per_lat, 120 if big else 60); lat_bar = _step(per_lat, 40, lat_lab)

    def bars(lo: float, hi: float, step: float):
        """(a, b) in minutes for each filled interval, clipped to [lo, hi]; parity is geographic."""
        k = math.floor(lo / step)
        while k * step < hi:
            if k % 2 == 0:
                yield max(k * step, lo), min((k + 1) * step, hi)
            k += 1

    w_min, e_min = v.west * 60, v.east * 60
    for a, b in bars(w_min, e_min, lon_bar):
        x0, x1 = v.project(a / 60, 0)[0], v.project(b / 60, 0)[0]
        parts.append(f'<rect x="{x0:.1f}" y="{o}" width="{x1 - x0:.1f}" height="{band}" fill="{INK}"/>'
                     f'<rect x="{x0:.1f}" y="{v.h - i}" width="{x1 - x0:.1f}" height="{band}" fill="{INK}"/>')
    s_min, n_min = v.south * 60, v.north * 60
    for a, b in bars(s_min, n_min, lat_bar):
        y0, y1 = v.project(0, b / 60)[1], v.project(0, a / 60)[1]
        parts.append(f'<rect x="{o}" y="{y0:.1f}" width="{band}" height="{y1 - y0:.1f}" fill="{INK}"/>'
                     f'<rect x="{v.w - i}" y="{y0:.1f}" width="{band}" height="{y1 - y0:.1f}" fill="{INK}"/>')
    k = math.ceil(w_min / lon_lab + 1e-9)
    while k * lon_lab < e_min - 1e-9:
        x = v.project(k * lon_lab / 60, 0)[0]
        if i + 30 < x < v.w - i - 30:
            parts.append(f'<text class="{cls}" x="{x:.0f}" y="{o - 5}" text-anchor="middle">'
                         f'{_angle(k * lon_lab / 60, lon_lab, "W" if k < 0 else "E")}</text>')
        k += 1
    k = math.ceil(s_min / lat_lab + 1e-9)
    while k * lat_lab < n_min - 1e-9:
        y = v.project(0, k * lat_lab / 60)[1]
        if i + 30 < y < v.h - i - 30:
            parts.append(f'<text class="{cls}" x="{v.w - o + 5}" y="{y:.0f}" transform="rotate(90 {v.w - o + 5} {y:.0f})" '
                         f'text-anchor="middle">{_angle(k * lat_lab / 60, lat_lab, "N" if k > 0 else "S")}</text>')
        k += 1
    return parts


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

    def depth_lines(self, d: float):
        g = [[max(0.0, 1 - self.dist[j * self.nx + i] / 60) for i in range(0, self.nx, 2)] for j in range(0, self.ny, 2)]
        return [chaikin(l, 2) for l in marching(1 - d / 60, g, FINE * 2) if len(l) > 6]


def topography(sea: Sea, terrain: Terrain, land_clip: str, heights=range(20, 140, 20), index=100) -> list[str]:
    """Hypsometric bands and height contours, clipped to the land."""
    view = sea.view
    nx, ny = view.w // CELL + 1, view.h // CELL + 1
    g = []
    for j in range(ny):
        row = []
        for i in range(nx):
            x, y = i * CELL, j * CELL
            on_land = sea.land[sea.at(x, y)] > 0 and 0 < i < nx - 1 and 0 < j < ny - 1
            row.append(terrain.at(*view.unproject(x, y)) if on_land else -5.0)
        g.append(row)
    # a light blur: the land's shape, not every hummock
    for _ in range(2):
        g = [[(sum(g[jj][ii] for jj in (j - 1, j, j + 1) for ii in (i - 1, i, i + 1)) / 9) if 0 < i < nx - 1 and 0 < j < ny - 1 else g[j][i]
              for i in range(nx)] for j in range(ny)]
    out = [f'<g clip-path="url(#{land_clip})">']
    lines = {lv: [chaikin(l, 2) for l in marching(lv, g) if len(l) > 8] for lv in heights}
    for lv, colour in TINTS:
        loops = [l for l in lines.get(lv, []) if math.dist(l[0], l[-1]) < 1e-6]
        if loops:
            out.append(f'<path d="{" ".join(path(l, 3) for l in loops)}" fill="{colour}" fill-rule="evenodd"/>')
    for lv in heights:
        major = lv % index == 0
        for l in lines[lv]:
            out.append(f'<path d="{path(l, 3)}" fill="none" stroke="{BROWN}" stroke-width="{1.0 if major else 0.55}" opacity="{0.8 if major else 0.55}"/>')
    out.append("</g>")
    return out


def water(sea: Sea) -> list[str]:
    """The shoal tint and the depth lines (distance from shore)."""
    lines = {d: sea.depth_lines(d) for d in SHORE}
    out = [f'<path d="{path(l)}" fill="{SHOAL}"/>' for l in lines[SHORE[0]] if math.dist(l[0], l[-1]) < 1e-6]
    for d, width, dash in [(SHORE[3], 0.7, "2 5"), (SHORE[2], 0.7, "6 4"), (SHORE[1], 0.8, ""), (SHORE[0], 0.9, "")]:
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        out += [f'<path d="{path(l)}" fill="none" stroke="{DEPTH}" stroke-width="{width}"{extra} opacity="0.75"/>' for l in lines[d]]
    return out
