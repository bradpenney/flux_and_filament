#!/usr/bin/env python3
"""Draw the charts as objects off the bench: the mouth of the LaHave in layers.

The same coast and heights as ever (tools/bay.py). The sea is stacked sheets, darker as they go
down; the land is birch, stepped by its true height. The home chart shows the sections, each
island made the way that section makes things: a circuit board, a wound coil, blue machining
wax, filament. A section's chart is a close-up in which its topics' islands are made of that,
with the reading order let into the sea in brass.

    python3 tools/relief.py                  # every chart; needs numpy and Pillow, 2 GB, 20 seconds each
    python3 tools/relief.py home cnc         # only these
    python3 tools/relief.py --check          # fail if one is stale; needs neither

Writes public/images/relief/<key>.webp and <key>-thumb.webp, and src/data/relief.json: where each
island's label goes, in percent of the picture. A new section needs an entry in MADE_OF.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import sys
from pathlib import Path

try:
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
except ImportError:                     # --check does without them
    np = None

sys.path.insert(0, str(Path(__file__).parent))
from bay import COAST, FINE, HOME, ROOT, TERRAIN, Sea, Terrain, View, sections  # noqa: E402

OUT = ROOT / "public" / "images" / "relief"
WHERE = ROOT / "src" / "data" / "relief.json"
STRUCTURE = ROOT / "src" / "data" / "structure.json"
rng = np.random.default_rng(1901) if np else None

VW, VH = 1500, 1140                     # chart px
# the home chart's frame: the islands and the river above them
VIEW = View(VW, VH, 0, -64.402, -64.262, 44.193)
K = 2                                   # picture px per chart px
W, H = VW * K, VH * K
BORDER = 120                            # the wooden frame round it
STEP = 15                               # one sheet's thickness, px
SEA = ["#a9c9cb", "#7fb0b8", "#5793a1", "#38778a", "#245c70", "#17465a"]   # shallow to deep
SHELF = [13, 30, 54, 88, 132]           # chart px from shore where each deeper sheet starts
BIRCH = ["#ecd9ae", "#e3cb98", "#d8bb83", "#cca96e", "#be965a"]            # low to high
CLIMB = {True: 14, False: 9}            # metres per sheet of land: the home chart, a close-up


def rgb(h: str) -> "np.ndarray":
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], "float32") / 255


def blur(a: np.ndarray, r: float) -> np.ndarray:
    """A gaussian blur, by three box passes along each axis."""
    n = max(1, int(round(math.sqrt(4 * r * r + 1)))) | 1
    for axis in (0, 1):
        for _ in range(3):
            p = np.concatenate([np.repeat(np.take(a, [0], axis), n // 2 + 1, axis), a, np.repeat(np.take(a, [-1], axis), n // 2, axis)], axis)
            c = np.cumsum(p, axis, dtype="float64")
            m = a.shape[axis]
            a = ((np.take(c, range(n, n + m), axis) - np.take(c, range(0, m), axis)) / n).astype("float32")
    return a


def enlarge(a: np.ndarray, soft: float) -> np.ndarray:
    im = Image.fromarray(a.astype("float32"), "F").resize((W, H), Image.Resampling.BICUBIC)
    return blur(np.asarray(im, "float32"), soft)


def away(solid: np.ndarray, far: int) -> np.ndarray:
    """Each cell's true distance to the nearest solid one, up to far."""
    up = np.where(solid, 0, far).astype("float32")
    for k in range(1, len(up)):
        up[k] = np.minimum(up[k], up[k - 1] + 1)
    for k in range(len(up) - 2, -1, -1):
        up[k] = np.minimum(up[k], up[k + 1] + 1)
    sq, best = up * up, np.full(up.shape, far * far, "float32")
    w = up.shape[1]
    for d in range(-far, far + 1):
        a, b = max(0, d), min(w, w + d)
        np.minimum(best[:, a:b], sq[:, a - d:b - d] + d * d, out=best[:, a:b])
    return np.sqrt(best)


def grain(h: int, w: int, along: float, across: float) -> np.ndarray:
    """Wood grain: noise stretched along x, bent a little."""
    a = rng.normal(0, 1, (h // 2 + 1, w // 2 + 1)).astype("float32")
    im = Image.fromarray(a, "F")
    small = im.resize((max(2, int(w / along)), max(2, int(h / across))), Image.Resampling.BOX)
    g = np.asarray(small.resize((w, h), Image.Resampling.BICUBIC), "float32")
    return g / (g.std() + 1e-6)


# What each island is made of. Each takes the island's mask, the distance in from its shore (px)
# and pixel grids centred on it, and gives (colour, extra height, shine).

def board(m, inside, x, y, colour):
    """A circuit board: soldermask over copper, gold pads, a chip and its traces."""
    im = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(im)
    ys, xs = np.nonzero(m)
    pitch = 30
    free = inside > 16
    used = np.zeros((H // pitch + 2, W // pitch + 2), bool)
    pads = []
    starts = rng.permutation(len(xs))[:900]
    for s in starts:                                  # traces: out along, then a 45 degree turn
        gx, gy = xs[s] // pitch, ys[s] // pitch
        if used[gy, gx]:
            continue
        dx, dy = [(1, 0), (0, 1), (1, 1), (-1, 1)][rng.integers(4)]
        line = [(gx, gy)]
        for k in range(int(rng.integers(3, 13))):
            if k and rng.random() < .22:
                dx, dy = (dx, dy or 1) if dy == 0 else (dx or 1, 0)
            nx, ny = line[-1][0] + dx, line[-1][1] + dy
            px, py = nx * pitch, ny * pitch
            if not (0 <= px < W and 0 <= py < H) or not free[py, px] or used[ny, nx]:
                break
            line.append((nx, ny))
        if len(line) < 3:
            continue
        for g in line:
            used[g[1], g[0]] = True
        d.line([(a * pitch, b * pitch) for a, b in line], fill=120, width=8, joint="curve")
        pads += [line[0], line[-1]]
    for a, b in pads:
        d.ellipse([a * pitch - 11, b * pitch - 11, a * pitch + 11, b * pitch + 11], fill=255)
        d.ellipse([a * pitch - 4, b * pitch - 4, a * pitch + 4, b * pitch + 4], fill=60)
    art = np.asarray(im, "float32") / 255
    copper, pad = (art > .3) & (art < .7), art >= .7
    base = np.where(copper[..., None], rgb(colour) * 1.35 + .05, rgb(colour) * .82)
    col = np.where(pad[..., None], rgb("#f0c766"), base)
    col = np.where((art > .1)[..., None] & (art < .3)[..., None], rgb("#2a1512"), col)
    edge = (inside < 9)[..., None]
    return np.where(edge, rgb("#e6c987"), col), copper * 1.2 + pad * 2.0, .55


def coil(m, inside, x, y, colour):
    """A coil wound to the island's own shape, in enamelled wire on a dark former."""
    turn = 17.0
    t = (inside % turn) / turn
    wire = np.clip(1 - ((t - .5) / .40) ** 2, 0, 1)
    tint = rgb(colour) * .92 + rgb("#d9834a") * .16
    col = np.where((wire > .04)[..., None], tint * (.55 + .75 * wire[..., None]), rgb("#3a0f2a"))
    return col, 7 * np.sqrt(wire), .8


def wax(m, inside, x, y, colour):
    """Blue machining wax, cut with a ball-end bit: the passes follow the shore inwards."""
    step = 21.0
    t = (inside % step) / step - .5
    scallop = 9 * (4 * t * t)
    level = np.floor(inside / (step * 3))
    return np.broadcast_to(rgb(colour) * 1.18 + .06, (H, W, 3)) * (1 + .05 * level[..., None]).clip(0, 1.25), scallop + level * 9, .42


def filament(m, inside, x, y, colour):
    """Melted plastic: two walls round the shore, then lines laid at 45 degrees."""
    wide = 13.0
    walls = inside < wide * 2.5
    along = np.where(walls, inside, (x + y) / math.sqrt(2))
    t = (along % wide) / wide - .5
    bead = np.sqrt(np.clip(1 - (t / .52) ** 2, 0, 1))
    tone = 1.12 + .10 * np.sin(np.floor(along / wide) * 2.4)
    return rgb(colour) * tone[..., None] * (.72 + .5 * bead[..., None]), 6.5 * bead, .75


MADE_OF = {"electronics": board, "radio": coil, "cnc": wax, "printing": filament}


def lit(height: np.ndarray, col: np.ndarray, shine: np.ndarray) -> np.ndarray:
    """Light from the top left: slopes, cast shadows, the dark in the corners, and a sheen."""
    gy, gx = np.gradient(height)
    n = np.sqrt(gx * gx + gy * gy + 1.6)
    lx, ly, lz = -.52, -.56, .645
    slope = (-gx * lx - gy * ly + 1.265 * lz) / n
    shade = np.zeros_like(height)
    for k in range(2, 66, 2):                         # march towards the light
        dx, dy = int(round(k * .68)), int(round(k * .73))
        s = np.roll(height, (dy, dx), (0, 1)) - k * .72 - height
        s[:dy], s[:, :dx] = 0, 0
        shade = np.maximum(shade, np.clip(s / 5, 0, 1))
    shade = blur(shade, 2.2)
    hollow = np.clip((blur(height, 26) - height) / 42, 0, .42)
    hx, hy, hz = -.30, -.62, .725                     # half-way to the eye, which is low and in front
    spec = np.clip((-gx * hx - gy * hy + 1.265 * hz) / n, 0, 1) ** 26
    light = (.40 + .86 * np.clip(slope, 0, 1.2) * (1 - .62 * shade)) * (1 - hollow)
    out = col * light[..., None] * np.array([1.04, 1.0, .95], "float32")
    return out + (spec * shine * (1 - shade))[..., None] * .5


def fit(points: list) -> View:
    """The close-up that holds a section's islands, with room beside them for their labels."""
    lons, lats = [p[0] for p in points], [p[1] for p in points]
    k = math.cos(math.radians(44.22))
    lon = max((max(lons) - min(lons)) * 1.42 + .008, .024)
    lat = max((max(lats) - min(lats)) * 1.3 + .007, .013)
    if lon * k / VW < lat / VH:
        lon = lat * VW / VH / k
    lat = lon * k * VH / VW
    west = (max(lons) + min(lons) - lon) / 2
    return View(VW, VH, 0, west, west + lon, (max(lats) + min(lats) - lat) / 2)


def relief(key: str) -> tuple[np.ndarray, list]:
    """The chart from straight above, and where on it each label's point goes."""
    home, every = key == "home", sections()
    if home:
        view = VIEW
        isles = [(k, s["island"]["at"]) for k, s in every.items()]
    else:
        isles = [(key, at) for at in every[key]["topic_islands"]]
        view = fit([at for _, at in isles])
    for k, _ in isles:
        if k not in MADE_OF:
            sys.exit(f"relief: nothing in MADE_OF says what {k}'s island is made of")
    sea = Sea(view, None if home else Sea(HOME))
    shape = (sea.ny, sea.nx)
    land_s = (np.array(sea.land, "float32").reshape(shape) > 0).astype("float32")
    label = np.array(sea.label).reshape(shape)
    dist = enlarge(away(land_s > 0, 90) * FINE, 9)
    land = enlarge(land_s, 2.4) > .5
    terrain = Terrain()
    hs = np.array([[terrain.at(*view.unproject(i * 6, j * 6)) for i in range(VW // 6 + 1)] for j in range(VH // 6 + 1)], "float32")
    metres = enlarge(hs, 9 if home else 16)

    # the sea: each sheet down is set back from the shore
    level = np.zeros((H, W), "float32")
    for s in SHELF:
        level += dist > s
    deep = np.stack([rgb(c) for c in SEA])[level.astype(int)]
    col = deep * (1 + .035 * grain(H, W, 260, 5))[..., None]
    height = -level * STEP
    shine = np.full((H, W), .10, "float32")

    # the land, in birch
    up = np.clip(np.floor((metres - 5) / CLIMB[home]), 0, len(BIRCH) - 1)
    g = grain(H, W, 330, 7) * .6 + grain(H, W, 90, 3) * .4
    birch = np.stack([rgb(c) for c in BIRCH])[up.astype(int)] * (1 + .045 * g)[..., None]
    col = np.where(land[..., None], birch, col).astype("float32")
    height = np.where(land, STEP * (1.4 + up), height).astype("float32")

    yy, xx = np.mgrid[0:H, 0:W].astype("float32")
    centres = [tuple(v * K for v in view.project(*at)) for _, at in isles]
    if not home and len(centres) > 1:                 # the reading order, in brass
        line = route(centres) & ~land
        col[line], shine[line] = rgb("#f0cc86"), .5
        height[line] += 3
    where = []
    for material in dict.fromkeys(k for k, _ in isles):   # one pass for every island of the same stuff
        mine = [(at, c) for (k, at), c in zip(isles, centres) if k == material]
        labs = sorted({sea.island(at) for at, _ in mine})
        m = (enlarge(np.isin(label, labs).astype("float32"), 2.4) > .5) & land
        half = np.asarray(Image.fromarray(m).resize((W // 2, H // 2)))
        inside = blur(np.asarray(Image.fromarray(away(~half, 420) * 2, "F").resize((W, H), Image.Resampling.BICUBIC), "float32"), 2)
        cx, cy = mine[0][1]
        c, extra, sh = MADE_OF[material](m, inside, xx - cx, yy - cy, every[material]["colour"])
        col = np.where(m[..., None], c, col).astype("float32")
        height = np.where(m, STEP * 2.3 + extra, height).astype("float32")
        shine = np.where(m, sh, shine).astype("float32")
        if home:                                      # a name goes on a big island, and just below a small one
            ys, xs = np.nonzero(m)
            big = m.sum() / (W * H) > .04
            where.append((float(np.median(xs)), float(np.median(ys))) if big else ((xs.min() + xs.max()) / 2, ys.max() + 74))
        if home and material == "radio":              # its signal, let into the sheets of the sea
            d = np.hypot(xx - cx, yy - cy)
            for r in (230, 330, 430, 530):
                ring = (np.abs(d - r) < 4.5) & ~land
                col[ring] = rgb("#e9b98a") * (1.05 - r / 1400)
                shine[ring] = .8
                height[ring] += 2
    if home:
        rose(col, height, shine)
    return lit(height, np.clip(col, 0, 1.3), shine), where if home else centres


def route(points: list) -> np.ndarray:
    """A dashed curve through the points (Catmull-Rom), as a mask."""
    im = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(im)
    line = []
    for i in range(len(points) - 1):
        p = [np.array(points[min(max(i + o, 0), len(points) - 1)]) for o in (-1, 0, 1, 2)]
        for u in np.linspace(0, 1, 200, endpoint=False):
            line.append(.5 * (2 * p[1] + (p[2] - p[0]) * u + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * u * u + (3 * p[1] - p[0] - 3 * p[2] + p[3]) * u ** 3))
    run = 0.0
    for a, b in zip(line, line[1:]):
        if run % 62 < 40:
            d.line([*a, *b], fill=255, width=17)
        run += float(np.hypot(*(b - a)))
    return np.asarray(im) > 127


def rose(col: np.ndarray, height: np.ndarray, shine: np.ndarray) -> None:
    """A compass rose let into the open sea, in birch and walnut, with a brass ring."""
    cx, cy, big = 2330, 1770, 300
    light, dark, ring = (Image.new("L", (W, H), 0) for _ in range(3))
    dl, dd, dr = (ImageDraw.Draw(i) for i in (light, dark, ring))
    for r_, width in ((big * .62, 7), (big * .70, 3)):
        dr.ellipse([cx - r_, cy - r_, cx + r_, cy + r_], outline=255, width=width)
    for k in range(72):
        a = math.radians(k * 5)
        dr.line([cx + math.sin(a) * big * .62, cy - math.cos(a) * big * .62, cx + math.sin(a) * big * .70, cy - math.cos(a) * big * .70], fill=255, width=3)
    for turn, long, wide in ((45, .56, .15), (0, 1.0, .17)):
        for q in range(4):
            a = math.radians(turn + q * 90)
            tip = (cx + math.sin(a) * big * long, cy - math.cos(a) * big * long)
            for side, on, off in ((-1, dl, dd), (1, dd, dl)):
                b = a + side * math.pi / 4
                pts = [(cx, cy), tip, (cx + math.sin(b) * big * wide, cy - math.cos(b) * big * wide)]
                on.polygon(pts, fill=255)
                off.polygon(pts, fill=0)
                dr.polygon(pts, fill=0)
    for im, c, up, sh in ((ring, "#dcb06a", 1.5, .8), (light, "#efe0bd", 3, .15), (dark, "#6b4429", 3, .15)):
        m = np.asarray(im) > 127
        col[m], shine[m] = rgb(c), sh
        height[m] += up


def framed(a: np.ndarray) -> Image.Image:
    """The chart in its frame: walnut, with the neat line's bars let into it."""
    b = BORDER
    w, h = W + 2 * b, H + 2 * b
    g = grain(h, w, 420, 6)
    wood = rgb("#5b3b26") * (1 + .13 * g)[..., None]
    height = np.full((h, w), 34, "float32")
    yy, xx = np.mgrid[0:h, 0:w].astype("float32")
    edge = np.minimum.reduce([xx, yy, w - 1 - xx, h - 1 - yy])
    height -= np.clip(10 - edge, 0, 10)
    im = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(im)
    lo, hi, n = 66, 92, 150
    for i in range(math.ceil((w - 2 * lo) / n)):
        x0, x1 = lo + i * n, min(lo + (i + 1) * n, w - lo)
        for y in (lo, h - hi):
            d.rectangle([x0, y, x1, y + hi - lo], fill=255 if i % 2 else 90)
    for i in range(math.ceil((h - 2 * lo) / n)):
        y0, y1 = lo + i * n, min(lo + (i + 1) * n, h - lo)
        for x in (lo, w - hi):
            d.rectangle([x, y0, x + hi - lo, y1], fill=255 if i % 2 else 90)
    inlay = np.asarray(im)
    wood = np.where((inlay == 255)[..., None], rgb("#efe2c4") * (1 + .03 * g)[..., None], wood)
    wood = np.where((inlay == 90)[..., None], rgb("#1f2b31"), wood)
    height[b:-b, b:-b] = -40
    out = lit(height, wood.astype("float32"), np.full((h, w), .16, "float32"))
    # the frame's shadow on the chart: light from the top left
    a = a.copy()
    for i in range(70):
        f = .45 + .55 * i / 70
        a[i, i:] *= f
        a[i + 1:, i] *= f
    out[b:-b, b:-b] = a
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype("uint8"))


# where the frame's corners land, seen from the front and a little to one side: 2400 x 1560
SIZE = (2400, 1640)
QUAD = [(330, 120), (2230, 40), (2360, 1370), (40, 1500)]


def tilt(im: Image.Image, where: list) -> tuple[Image.Image, list]:
    w, h = im.size
    m, v = [], []
    for (x, y), (X, Y) in zip(QUAD, [(0, 0), (w, 0), (w, h), (0, h)]):
        m += [[x, y, 1, 0, 0, 0, -X * x, -X * y], [0, 0, 0, x, y, 1, -Y * x, -Y * y]]
        v += [X, Y]
    c = np.linalg.solve(np.array(m, float), v)
    im = im.filter(ImageFilter.GaussianBlur(.7)).convert("RGBA")
    top = im.transform(SIZE, Image.Transform.PERSPECTIVE, tuple(c), Image.Resampling.BICUBIC)
    solid = np.asarray(top)[..., 3].astype("float32") / 255
    # the front edge's thickness, then the shadow on the page
    out = np.zeros((SIZE[1], SIZE[0], 4), "float32")
    sh = np.clip(blur(np.roll(solid, (58, 34), (0, 1)), 34), 0, 1) * .42 + np.clip(blur(np.roll(solid, (26, 10), (0, 1)), 9), 0, 1) * .25
    out[..., :3], out[..., 3] = rgb("#2a2018"), sh * .9
    side = np.zeros_like(solid)
    for k in range(1, 27):
        side = np.maximum(side, np.roll(solid, k, 0))
    for layer, alpha in ((np.broadcast_to(rgb("#3a2417"), (*solid.shape, 3)), side), (np.asarray(top)[..., :3].astype("float32") / 255, solid)):
        al = alpha[..., None]
        a0 = out[..., 3:]
        a1 = al + a0 * (1 - al)
        out[..., :3] = np.where(a1 > 0, (layer * al + out[..., :3] * a0 * (1 - al)) / np.maximum(a1, 1e-6), 0)
        out[..., 3:] = a1
    inv = np.linalg.inv(np.array([[c[0], c[1], c[2]], [c[3], c[4], c[5]], [c[6], c[7], 1]]))
    at = []
    for x, y in where:
        p = inv @ np.array([x + BORDER, y + BORDER, 1])
        at.append((round(float(p[0] / p[2]) / SIZE[0] * 100, 1), round(float(p[1] / p[2]) / SIZE[1] * 100, 1)))
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype("uint8"), "RGBA"), at


def flags(key: str, at: list, names: list) -> list:
    """Which side of its number each topic's name goes, so that at 780 px wide none covers another."""
    w, h = 780, 780 * SIZE[1] / SIZE[0]
    pts = [(x / 100 * w, y / 100 * h) for x, y in at]

    def box(p, name, side):
        x, y, n = *p, 9.0 * len(name) + 22
        return {"r": (x + 12, y - 15, x + 14 + n, y + 15), "l": (x - 14 - n, y - 15, x - 12, y + 15),
                "a": (x - n / 2, y - 47, x + n / 2, y - 17), "b": (x - n / 2, y + 17, x + n / 2, y + 47)}[side]

    def over(a, b):
        return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))

    chips = [(x - 16, y - 16, x + 16, y + 16) for x, y in pts]
    best = None
    for sides in itertools.product("rlba", repeat=len(pts)):
        bs = [box(p, n, s) for p, n, s in zip(pts, names, sides)]
        cost = sum(over(a, b) for a, b in itertools.combinations(bs, 2))
        cost += sum(over(b, c) for i, b in enumerate(bs) for j, c in enumerate(chips) if i != j)
        cost += sum(60 * (max(0, w * .10 - b[0]) + max(0, b[2] - w * .95)) for b in bs) + sum("rlba".index(s) * .1 for s in sides)
        if best is None or cost < best[0]:
            best = (cost, sides)
    if best[0] > 5:
        print(f"  {key}: some names still overlap a little ({best[0]:.0f} square px)")
    return list(best[1])


def board() -> Image.Image:
    """Open water, for the topics' route maps (tools/maps.py) to be let into: the deep sheets, faintly stepped."""
    w, h = 1600, 1200
    a = blur(rng.normal(0, 1, (h, w)).astype("float32"), 90)
    level = np.digitize(a / a.std(), [-.9, .1, 1.0]).astype(int)
    col = np.stack([rgb(c) for c in ("#1b5064", "#1f586d", "#235f75", "#276780")])[level] * (1 + .03 * grain(h, w, 260, 5))[..., None]
    out = lit((level * 7).astype("float32"), col.astype("float32"), np.full((h, w), .06, "float32"))
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype("uint8"))


def digest(key: str) -> str:
    """What a chart is drawn from: if this changes, it's stale."""
    every, src = sections(), hashlib.sha256()
    for f in (Path(__file__), Path(__file__).with_name("bay.py"), COAST, TERRAIN):
        src.update(f.read_bytes())
    of = {k: [s["island"]["at"], s["colour"]] for k, s in every.items()} if key == "home" else [every[key]["topic_islands"], every[key]["colour"], topics(key)]
    src.update(json.dumps(of).encode())
    return src.hexdigest()[:16]


def topics(key: str) -> list:
    return [t["name"] for t in json.loads(STRUCTURE.read_text())["sections"][key]["topics"]]


def main() -> int:
    every = ["home", *sections()]
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("keys", nargs="*", help=f"which charts ({', '.join(every)}); all of them if none is named")
    ap.add_argument("--check", action="store_true", help="fail if a chart is stale; write nothing")
    args = ap.parse_args()
    if bad := [k for k in args.keys if k not in every]:
        ap.error(f"no chart called {bad[0]}")
    data = json.loads(WHERE.read_text()) if WHERE.exists() else {}
    if args.check:
        stale = [k for k in every if data.get(k, {}).get("from") != digest(k) or not (OUT / f"{k}.webp").exists()]
        print(f"relief: stale: {' '.join(stale)} (python3 tools/relief.py {' '.join(stale)})" if stale else f"relief: in step ({len(every)} charts)")
        return 1 if stale else 0
    if np is None:
        sys.exit("relief: drawing needs numpy and Pillow")
    OUT.mkdir(parents=True, exist_ok=True)
    if not args.keys:
        board().save(OUT / "board.webp", quality=70, method=6)
    for key in args.keys or every:
        a, where = relief(key)
        if key != "home":
            if len(where) != len(topics(key)):
                sys.exit(f"relief: {key} has {len(topics(key))} topics and {len(where)} topic_islands")
            Image.fromarray((np.clip(a, 0, 1) * 255).astype("uint8")).resize((640, round(640 * H / W)), Image.Resampling.LANCZOS).save(OUT / f"{key}-thumb.webp", quality=80, method=6)
        pic, at = tilt(framed(a), where)
        pic.resize((1920, round(1920 * SIZE[1] / SIZE[0])), Image.Resampling.LANCZOS).save(OUT / f"{key}.webp", quality=82, method=6)
        if key == "home":
            data[key] = {"from": digest(key), "at": dict(zip(sections(), at))}
        else:
            data[key] = {"from": digest(key), "at": at, "side": flags(key, at, topics(key))}
        WHERE.write_text(json.dumps({k: data[k] for k in every if k in data}, indent=1) + "\n")
        print(f"wrote {key}.webp ({(OUT / f'{key}.webp').stat().st_size // 1024} KiB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
