"""Relight the maker sites' figures for Flux & Filament's warm-grey chart paper.

The old sites' figures were lit for a cream page (their own relight.py, run
by each generator). Here they sit on warm-grey paper, so tools/convert.py
passes every SVG figure through relight() as it copies it. The rules work by
role, not by figure:

- the plate (the `panel` gradient every figure is drawn on) becomes flat chart
  paper, a shade lighter than the page; its tan border becomes a rule grey;
- warm cream and tan shapes (boxes, chips, pills, text halos) become the same
  tones in warm grey;
- the warm brown ink and warm greys become the site's slate ink;
- dark text is darkened, hue kept, until it reads at 4.5:1 on the plate.

Saturated colours, the gradients that shade objects (bulbs, balls, LEDs),
white highlights and any shape marked data-shade="1" are left as drawn: they
are what the figure is about. A figure these rules get wrong is fixed here by
a narrower rule, or in its generator, never by hand in public/.
"""
from __future__ import annotations

import colorsys
import re

PLATE_TOP, PLATE_BOTTOM = "#eeebe5", "#e9e5de"   # the page is #e4e0d9
PLATE = PLATE_BOTTOM                              # contrast is judged on the darker end
RULE = "#aaa395"
INK = "#1f2b31"                                   # the site's --ink
SLATE_HUE = 200 / 360


def _rgb(c: str) -> tuple[float, float, float]:
    c = c.lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    return tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))


def _hex(rgb) -> str:
    return "#" + "".join(f"{round(max(0, min(1, v)) * 255):02x}" for v in rgb)


def lum(c: str) -> float:
    def lin(v):
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(v) for v in _rgb(c))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a: str, b: str = PLATE) -> float:
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def darken(c: str, target: float) -> str:
    h, l, s = colorsys.rgb_to_hls(*_rgb(c))
    while l > 0 and contrast(_hex(colorsys.hls_to_rgb(h, l, s))) < target:
        l -= 0.01
    return _hex(colorsys.hls_to_rgb(h, max(l, 0), s))


def warm_light(c: str) -> bool:
    """Cream, buff and tan: the old page's paper tones (not a saturated amber or orange)."""
    h, l, s = colorsys.rgb_to_hls(*_rgb(c))
    return 25 / 360 <= h <= 55 / 360 and l >= 0.62 and 0.12 <= s and (l >= 0.86 or s <= 0.7)


def warm_dark_neutral(c: str) -> bool:
    """The warm brown ink and warm greys the old relight used for text and lines."""
    h, l, s = colorsys.rgb_to_hls(*_rgb(c))
    return 25 / 360 <= h <= 55 / 360 and l < 0.62 and s <= 0.35


def regrey(c: str) -> str:
    """A cream or tan tone, as the same lightness of warm grey, a little darker to sit on grey paper."""
    h, l, s = colorsys.rgb_to_hls(*_rgb(c))
    return _hex(colorsys.hls_to_rgb(40 / 360, max(l - 0.05, 0), min(s * 0.2, 0.16)))


def slate(c: str) -> str:
    """A warm dark neutral, as the same lightness of the site's slate."""
    _, l, _ = colorsys.rgb_to_hls(*_rgb(c))
    if l < 0.2:
        return INK
    return _hex(colorsys.hls_to_rgb(SLATE_HUE, l, 0.1))


def _norm(c: str) -> str:
    c = c.lower()
    return "#" + "".join(ch * 2 for ch in c[1:]) if len(c) == 4 else c


def relight(svg: str) -> str:
    # the plate: flat paper, a hairline rule
    svg = re.sub(r'(<linearGradient id="[\w-]*panel"[^>]*>)(.*?)(</linearGradient>)',
                 lambda m: (m.group(1) + f'<stop offset="0" stop-color="{PLATE_TOP}"/>'
                            f'<stop offset="1" stop-color="{PLATE_BOTTOM}"/>' + m.group(3)),
                 svg, flags=re.S)
    svg = re.sub(r'(fill="url\(#[\w-]*panel\)"[^>]*?stroke=")#cdb68c(")', rf"\g<1>{RULE}\g<2>", svg)

    def element(m: re.Match) -> str:
        tag = m.group(0)
        name = m.group(1)
        if name in ("stop", "linearGradient", "radialGradient") or 'data-shade="1"' in tag:
            return tag
        is_text = name in ("text", "tspan")

        def colour(cm: re.Match) -> str:
            attr, sep, c = cm.group(1), cm.group(2), _norm(cm.group(3))
            if warm_light(c):
                c = regrey(c)
            elif warm_dark_neutral(c):
                c = slate(c)
            if is_text and attr == "fill" and lum(c) < 0.35:  # dark text: keep it readable on the plate
                c = darken(c, 4.5)
            return f'{attr}{sep}{c}'

        # as attributes (fill="#...") and inside style (style="stroke:#...", as schemdraw writes)
        return re.sub(r'\b(fill|stroke)(="|:\s*)(#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?)\b', colour, tag)

    return re.sub(r"<(\w+)\b[^>]*>", element, svg)
