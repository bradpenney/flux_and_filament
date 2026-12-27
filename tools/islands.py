#!/usr/bin/env python3
"""List the islands on the LaHave chart that nothing uses yet.

A new section (3D printing, ...) needs one island for itself, big enough to
read on the home chart, and one for each of its topics nearby. This prints
every island inside the home chart's frame that no section or topic in
src/data/sections.json stands on, biggest first, with a point inside each to
paste into sections.json.

    python3 tools/islands.py            # the free islands
    python3 tools/islands.py --check    # fail if any island stands for two things
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import math

from bay import FINE, HOME, Sea, View, inside, sections  # noqa: E402


def interior(sea: Sea, view: View, lab: int) -> tuple[float, float]:
    """The cell of the island furthest from its own shore: a point well inside it."""
    best, at = -1, None
    cells = [c for c, l in enumerate(sea.label) if l == lab]
    edge = {c for c in cells if any(sea.label[n] != lab for n in (c - 1, c + 1, c - sea.nx, c + sea.nx) if 0 <= n < len(sea.label))}
    for c in cells[:: max(1, len(cells) // 400)]:
        i, j = c % sea.nx, c // sea.nx
        d = min(((e % sea.nx - i) ** 2 + (e // sea.nx - j) ** 2 for e in edge), default=0)
        if d > best:
            best, at = d, (i * FINE, j * FINE)
    return view.unproject(*at)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--check", action="store_true", help="fail if any island stands for two things")
    args = ap.parse_args()
    # three times the home chart's detail, so narrow channels keep islands apart
    view = View(HOME.w * 3, HOME.h * 3, HOME.inset * 3, HOME.west, HOME.east, HOME.south)
    sea = Sea(view)
    things = [(key, what, p) for key, s in sections().items()
              for what, p in [("the section", s["island"]["at"])] + [(f"topic {n + 1}", q) for n, q in enumerate(s["topic_islands"])]]
    clash = []
    # judged at the scale each section chart is drawn: there narrow channels part islands
    from relief import fit  # noqa: E402
    whole = Sea(HOME)
    for key, s in sections().items():
        v = fit([tuple(q) for q in s["topic_islands"]] or [tuple(s["island"]["at"])])
        local = Sea(v, whole)
        loops = [l for l in local.coast() if math.dist(l[0], l[-1]) < 1e-6]
        seen: dict[int, str] = {}
        for k, what, p in things:
            x, y = v.project(*p)
            if not (0 <= x <= v.w and 0 <= y <= v.h):
                continue
            # the island a reader sees: the smallest drawn outline around the point
            outline = min((l for l in loops if inside((x, y), l)), key=len, default=None)
            lab = id(outline) if outline and local.label[local.at(x, y)] else 0
            name = f"{k} {what}"
            if not lab:
                clash.append(f"{name} at {p} is not on land")
            elif lab in seen and key not in (k, seen[lab].split()[0]):
                pass  # two of another section's islands, run together at this chart's scale, which doesn't mark them
            elif lab in seen and seen[lab] != name and not (what == "topic 1" and seen[lab] == f"{k} the section"):
                clash.append(f"{name} shares an island with {seen[lab]}")
            else:
                seen.setdefault(lab, name)
    clash = sorted(set(clash))
    used = {sea.label[sea.at(*view.project(*p))] for _, _, p in things}
    if clash:
        print("\n".join(clash), file=sys.stderr)
        return 1
    if args.check:
        print("every island stands for one thing")
        return 0
    mpp = view.metres_per_px()
    size: dict[int, int] = {}
    for l in sea.label:
        if l:
            size[l] = size.get(l, 0) + 1
    edge = {sea.label[c] for c in range(len(sea.label))
            if c % sea.nx in (0, sea.nx - 1) or c // sea.nx in (0, sea.ny - 1)}  # the mainland runs off the frame
    free = sorted((n, l) for l, n in size.items() if l not in used and l not in edge and n >= 4)
    print("free islands, biggest first (area; a point inside, lon, lat). About 0.1 km2 and up reads on the home chart:")
    for n, l in reversed(free[-30:]):
        lon, lat = interior(sea, view, l)
        print(f"  {n * (FINE * mpp) ** 2 / 1e6:6.3f} km2   [{lon:.4f}, {lat:.4f}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
