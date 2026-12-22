"""What every 3D printing figure generator shares: the two relight passes, the output
folder, and a few marks. how_fdm_printing_works.py predates this file and carries its own copy.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE.parent))  # illustrations/: style3d.py and the maker-paper relight.py

from relight import relight as paper  # noqa: E402
from style3d import AMBER, TEXT, text  # noqa: E402

_spec = importlib.util.spec_from_file_location("dusk", ROOT / "tools" / "relight.py")
_dusk = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_dusk)

# one colour per plastic, the same in every figure of the section
PLA = "#38a169"
PETG = "#3182ce"
TPU = "#d53f8c"


def label(x, y, s, anchor="start", size=15, fill=TEXT, weight="normal"):
    return text(x, y, s, size, fill, anchor, weight)


def arrow(x1, y1, x2, y2, colour=AMBER, width=2.4):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{colour}" '
            f'stroke-width="{width}" marker-end="url(#arrow)"/>')


def render(article: str, figures: dict) -> None:
    """Write each {name: fn} figure to public/images/printing/<article>/, relit for the page."""
    out = ROOT / "public" / "images" / "printing" / article
    out.mkdir(parents=True, exist_ok=True)
    for name, fn in figures.items():
        (out / name).write_text(_dusk.relight(paper(fn())))
        print("wrote", (out / name).relative_to(ROOT))
