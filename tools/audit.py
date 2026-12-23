"""Check the built site (dist/) for the faults this site has actually had.

    python3 tools/audit.py            # static checks; runs at the end of `npm run build`
    python3 tools/audit.py --phone    # also lay every page out at 390 and 360 px in headless Chromium

Static checks, every page:
  - every internal link, image and script points at a file that exists, and every #anchor at an id
  - no link to the old maker sites (they become redirects to here)
  - no TeX left unrendered (\\( \\[ $$ outside KaTeX), no Material/MkDocs syntax left unconverted
  - a <title>, one <h1>, and a meta description of 160 characters or fewer

--phone needs the Playwright Chromium headless shell (no Python package): it serves dist/ on a
free local port, injects a probe into a copy of each page, and lists anything wider than the
screen that is not inside its own scrolling box. It stops the server it started.

Exit 1 on any fault. Stdlib only.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import socket
import subprocess
import sys
import time
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
OLD_SITES = ("electronics.bradpenney.io", "radio.bradpenney.io", "cnc.bradpenney.io")
LEFTOVERS = [  # MkDocs Material syntax that reached the page as text
    (r"(!!!|\?\?\?\+?) [a-z]+\b", "admonition"),  # a page's text runs on across tags: no ^ anchors
    (r'=== "', "content tab"),
    (r":material-[\w-]+:", "icon"),
    (r"--8<--", "snippet include"),
    (r"\{\s*\.[\w-]+[^}]*\}", "attribute list"),
    (r":::+\s*[a-z]", "unconverted directive"),
]
CHROME = Path.home() / ".cache/ms-playwright/chromium_headless_shell-1234/chrome-headless-shell-linux64/chrome-headless-shell"


class Page(HTMLParser):
    """Collects what the checks need: ids, links, sources, text outside code and math."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.refs: list[tuple[str, str]] = []  # (attribute, value)
        self.text: list[str] = []
        self.skip = 0  # inside <code>, <pre>, <script>, <style>, KaTeX or an SVG
        self.stack: list[bool] = []
        self.title = ""
        self.in_title = False
        self.h1 = 0
        self.description: str | None = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "a" and "name" in a:
            self.ids.add(a["name"])
        for k in ("href", "src"):
            if a.get(k):
                self.refs.append((k, a[k]))
        if tag == "meta" and a.get("name") == "description":
            self.description = a.get("content", "")
        if tag == "title":
            self.in_title = True
        if tag == "h1":
            self.h1 += 1
        if tag in ("img", "br", "hr", "meta", "link", "input", "source", "wbr", "col", "area", "base", "embed", "param", "track"):
            return
        quiet = tag in ("code", "pre", "script", "style", "svg", "math", "textarea") or "katex" in (a.get("class") or "")
        self.stack.append(quiet)
        self.skip += quiet

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if tag in ("img", "br", "hr", "meta", "link", "input", "source", "wbr", "col", "area", "base", "embed", "param", "track"):
            return
        if self.stack:
            self.skip -= self.stack.pop()

    def handle_startendtag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        for k in ("href", "src"):
            if a.get(k):
                self.refs.append((k, a[k]))
        if tag == "meta" and a.get("name") == "description":
            self.description = a.get("content", "")

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if not self.skip:
            self.text.append(data)


def pages() -> list[Path]:
    return sorted(p for p in DIST.rglob("*.html") if "_m" not in p.relative_to(DIST).parts and "pagefind" not in p.parts)


DYNAMIC = ("/api/", "/cdn-cgi/")   # the logbook's paths: see components/Logbook.astro


def target(page: Path, ref: str) -> tuple[Path | None, str]:
    """The file a reference resolves to in dist/, and its fragment; None for external ones."""
    u = urlsplit(ref)
    if u.scheme or u.netloc or ref.startswith(("mailto:", "data:", "javascript:")):
        return None, ""
    if u.path.startswith(DYNAMIC):   # answered by worker/index.js or Cloudflare Access, not a file in dist/
        return None, ""
    path = unquote(u.path)
    if not path:
        return page, u.fragment
    base = DIST if path.startswith("/") else page.parent
    f = (base / path.lstrip("/")).resolve()
    if f.is_dir() or path.endswith("/"):
        f = f / "index.html"
    elif not f.suffix and (f.parent / f.name / "index.html").exists():
        f = f / "index.html"
    return f, u.fragment


def static() -> list[str]:
    faults = []
    parsed: dict[Path, Page] = {}
    for p in pages():
        parsed[p] = pg = Page()
        pg.feed(p.read_text())
    for p, pg in parsed.items():
        rel = p.relative_to(DIST)
        where = str(rel)
        for attr, ref in pg.refs:
            if any(s in ref for s in OLD_SITES):
                faults.append(f"{where}: links to an old site: {ref}")
                continue
            f, frag = target(p, ref)
            if f is None:
                continue
            if not f.exists():
                faults.append(f"{where}: {attr} points at a missing file: {ref}")
            elif frag and f.suffix == ".html":
                ids = parsed[f].ids if f in parsed else set()
                if unquote(frag) not in ids:
                    faults.append(f"{where}: no #{frag} on {f.relative_to(DIST)}")
        if rel.name == "index.html" and rel.parts[0] != "404.html":
            text = "".join(pg.text)
            for pat in (r"\\\(", r"\\\[", r"\$\$"):
                if re.search(pat, text):
                    faults.append(f"{where}: unrendered TeX ({pat.replace(chr(92), '')})")
            for pat, what in LEFTOVERS:
                m = re.search(pat, text, re.M)
                if m:
                    faults.append(f"{where}: leftover Material {what}: {m.group(0).strip()[:40]!r}")
            if not pg.title.strip():
                faults.append(f"{where}: no <title>")
            if pg.h1 != 1:
                faults.append(f"{where}: {pg.h1} <h1> elements")
            if pg.description is None:
                faults.append(f"{where}: no meta description")
            elif len(html.unescape(pg.description)) > 160:
                faults.append(f"{where}: description is {len(pg.description)} characters (160 at most)")
    return faults


PROBE = """<script>addEventListener('load',()=>setTimeout(()=>{const W=document.documentElement.clientWidth,out=[];
for(const e of document.querySelectorAll('body *')){const r=e.getBoundingClientRect();if(r.width<2)continue;
let p=e.parentElement,boxed=false;while(p){const s=getComputedStyle(p);if(/(auto|scroll|hidden)/.test(s.overflowX)&&p.getBoundingClientRect().right<=W+1){boxed=true;break}p=p.parentElement}
if(!boxed&&r.right>W+1)out.push(e.tagName.toLowerCase()+(typeof e.className==='string'&&e.className?'.'+e.className.split(' ')[0]:'')+' '+Math.round(r.right))}
const pre=document.createElement('pre');pre.id='overflow-out';pre.textContent=JSON.stringify({W,doc:document.documentElement.scrollWidth,out:out.slice(0,6)});document.body.append(pre)},300))</script>"""


def phone(widths=(390, 360)) -> list[str]:
    if not CHROME.exists():
        return [f"--phone needs the headless Chromium at {CHROME}"]
    tmp = DIST / "_m"
    shutil.rmtree(tmp, ignore_errors=True)
    found = [p for p in pages() if p.name == "index.html"]
    for p in found:
        q = tmp / p.relative_to(DIST)
        q.parent.mkdir(parents=True, exist_ok=True)
        q.write_text(p.read_text().replace("</body>", PROBE + "</body>"))
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    server = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1", "-d", str(DIST)],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    faults = []
    try:
        time.sleep(0.8)
        for w in widths:
            for p in found:
                rel = p.relative_to(DIST).parent
                url = f"http://127.0.0.1:{port}/_m/" + ("" if str(rel) == "." else f"{rel}/")
                dom = subprocess.run([str(CHROME), "--no-sandbox", "--hide-scrollbars", f"--window-size={w},800",
                                      "--virtual-time-budget=4000", "--dump-dom", url],
                                     capture_output=True, text=True, timeout=90).stdout
                m = re.search(r'<pre id="overflow-out">(.*?)</pre>', dom, re.S)
                if not m:
                    faults.append(f"{rel or '/'}: the probe did not report at {w} px")
                    continue
                r = json.loads(html.unescape(m.group(1)))
                if r["doc"] > r["W"] or r["out"]:
                    faults.append(f"{rel or '/'}: {r['doc']} px wide on a {w} px screen: {', '.join(r['out']) or 'the page itself'}")
    finally:
        server.terminate()
        server.wait()
        shutil.rmtree(tmp, ignore_errors=True)
    return faults


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--phone", action="store_true", help="also check every page's width at 390 and 360 px (slow)")
    args = ap.parse_args()
    if not DIST.exists():
        print("no dist/: run the build first")
        return 1
    faults = static()
    if args.phone:
        faults += phone()
    for f in faults:
        print(f)
    n = len([p for p in pages() if p.name == "index.html"])
    print(f"audit: {n} pages, {len(faults)} faults" + (" (with phone widths)" if args.phone else ""))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
