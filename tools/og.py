#!/usr/bin/env python3
"""Draw the link-preview images: the picture a page shows when it is shared (Open Graph, 1200 x 630).

    python3 tools/og.py          # write public/og/<key>.png: home, then one per section

One image per section, not per page: a shared link already shows the page's own title beside the image.
Each is its chart (public/images/relief/<key>.webp) beside its name, as on the page. The page is drawn in
headless Chromium so it uses the site's own web fonts from node_modules (none are installed on the system).

Rerun after a chart or the logo changes: PNG output differs by renderer, so there is no --check.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHROME = Path.home() / ".cache/ms-playwright/chromium_headless_shell-1234/chrome-headless-shell-linux64/chrome-headless-shell"
W, H = 1200, 630
FONTS = ROOT / "node_modules"
SUBTITLE = "Soundings from an Atlantic-based maker’s bench"


def page(chart: Path, title: str, colour: str, line: str) -> str:
    mark = (ROOT / "src/assets/mark.svg").read_text()
    lit = FONTS / "@fontsource-variable/literata/files"
    plex = FONTS / "@fontsource/ibm-plex-sans/files"
    home = title == "Flux &amp; Filament"
    head = f'<div class="head">{mark}{"" if home else "<span>Flux &amp;<br>Filament</span>"}</div>'
    if home:
        title = "Flux &amp;<br>Filament"
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: Lit; font-style: italic; font-weight: 100 900; src: url('{(lit / "literata-latin-wght-italic.woff2").as_uri()}'); }}
@font-face {{ font-family: Plex; font-weight: 400; src: url('{(plex / "ibm-plex-sans-latin-400-normal.woff2").as_uri()}'); }}
html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #e4e0d9; }}
.chart {{ position: absolute; inset: 0; width: {W}px; height: {H}px; object-fit: cover; }}
.bar {{ position: absolute; left: 0; right: 0; top: 0; height: 12px; border-bottom: 2px solid #1f2b31;
        background: repeating-linear-gradient(90deg, #1f2b31 0 60px, #e4e0d9 60px 120px); }}
.chart {{ inset: 40px auto auto 330px; width: 940px; height: auto; }}
.card {{ position: absolute; left: 52px; top: 96px; width: 330px; }}
.head {{ display: flex; align-items: center; gap: 14px; font-family: Lit; font-style: italic; font-weight: 500; font-size: 30px; line-height: 1.05; color: #1f2b31; }}
.head svg {{ width: 84px; height: 84px; }}
.title {{ font-family: Lit; font-style: italic; font-weight: 500; font-size: {76 if home else 64}px; line-height: 1.05; color: #1f2b31;
          margin: 22px 0 0; padding-bottom: 8px; border-bottom: {0 if home else 6}px solid {colour}; display: inline-block; white-space: nowrap; }}
.line {{ font-family: Plex; font-size: 24px; color: #4a5559; margin: 16px 0 0; width: 230px; }}
</style></head><body>
<img class="chart" src="{chart.as_uri()}">
<div class="bar"></div>
<div class="card">{head}<div class="title">{title}</div><p class="line">{line}</p></div>
</body></html>"""


def shoot(html: str, out: Path, work: Path) -> None:
    src = work / (out.stem + ".html")
    src.write_text(html)
    subprocess.run([str(CHROME), "--no-sandbox", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--allow-file-access-from-files", f"--window-size={W},{H}", "--virtual-time-budget=4000",
                    f"--screenshot={out}", src.as_uri()], check=True, capture_output=True)
    print(f"wrote {out.relative_to(ROOT)}")


def main() -> int:
    if not CHROME.exists():
        print(f"no headless Chromium at {CHROME}", file=sys.stderr)
        return 1
    sections = json.loads((ROOT / "src/data/sections.json").read_text())["sections"]
    out = ROOT / "public/og"
    out.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        shoot(page(ROOT / "public/images/relief/home.webp", "Flux &amp; Filament", "#a3166a", SUBTITLE), out / "home.png", work)
        for key, s in sections.items():
            shoot(page(ROOT / f"public/images/relief/{key}.webp", s["name"], s["colour"], SUBTITLE), out / f"{key}.png", work)
    return 0


if __name__ == "__main__":
    os.chdir(ROOT)
    sys.exit(main())
