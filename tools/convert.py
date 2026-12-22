#!/usr/bin/env python3
"""Convert exploring_* MkDocs Material pages into Flux & Filament content.

RETIRED 2026-12-22. The converted pages in src/content/ are now the source,
edited by hand, and the navs were frozen into src/data/sections.json. This is
kept as the record of how the three old sites were converted. Writing again
would overwrite every edit made since, so it writes only with --overwrite;
--check (which writes nothing) still shows how far the pages have moved on.

The MkDocs sources stay untouched; this writes standard Markdown with
remark-directive blocks into src/content/<section>/, and copies each page's
figures into public/images/<section>/.

    python3 tools/convert.py            # convert every page in PAGES
    python3 tools/convert.py --check    # fail if any output is stale

What it rewrites:
- the H1 and the difficulty admonition under it become front matter
  (heading, level) plus an :::about block;
- !!! / ??? / ???+ admonitions become :::type[Title] directives, collapsed
  ones with {collapsed} or {open}; nesting is kept by colon count;
- <figure markdown> blocks become plain HTML figures with site paths;
- the Quick Recap card grid becomes a :::recap list;
- the Anki snippet include becomes front matter `deck` and ::flashcards;
- code fences keep their title and drop linenums (line numbers are on
  everywhere in the new site);
- links: a converted page links to its new address, anything else to the
  live page on its old site, so nothing in the prototype dead-ends;
- the --- rules between sections are dropped; headings carry structure.
"""
from __future__ import annotations

import argparse
import posixpath
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT.parent  # source_code/

sys.path.insert(0, str(Path(__file__).parent))
from bay import sections  # noqa: E402
from relight import relight  # noqa: E402

# section -> (source repo, its old site's URL), from src/data/sections.json
SITES = {key: (s["repo"], s["old"]) for key, s in sections().items() if "repo" in s}  # sections merged from an old site

def nav_pages(section: str) -> list[str]:
    """Every page in the site's mkdocs nav, in nav order, but its home page."""
    nav = (SRC / SITES[section][0] / "mkdocs.yaml").read_text().split("\nnav:\n", 1)[1]
    out = []
    for line in nav.splitlines():
        if line and not line.startswith((" ", "#")):
            break
        m = re.search(r"(\S+)\.md\s*$", line)
        if m and not line.lstrip().startswith("#") and m.group(1) != "index":
            out.append(m.group(1))
    return out


# (section, slug) for every page: the whole nav moves (slugs may hold a folder, tools/breadboards)
PAGES = [(s, slug) for s in SITES for slug in nav_pages(s)]
def overview_slugs(section: str) -> list[str]:
    """Each topic's Overview page, from the site's nav (not the tools shelf's)."""
    nav = (SRC / SITES[section][0] / "mkdocs.yaml").read_text().split("\nnav:\n", 1)[1]
    out, group = [], None
    for line in nav.splitlines():
        if line and not line.startswith((" ", "#")):
            break
        g = re.match(r"^  - (.+):\s*$", line)
        if g:
            group = g.group(1).strip('"')
        o = re.match(r"^      - Overview: (\S+)\.md$", line)
        if o and group != "Practical Tools":
            out.append(o.group(1))
    return out


TOPICS = [(s, slug) for s in SITES for slug in overview_slugs(s)]
CONVERTED = set(PAGES)


def standalone_slugs(section: str) -> list[str]:
    """Pages outside every topic: top-level nav entries (Start Here) and the tools shelf's overview."""
    nav = (SRC / SITES[section][0] / "mkdocs.yaml").read_text().split("\nnav:\n", 1)[1]
    out, group = [], None
    for line in nav.splitlines():
        if line and not line.startswith((" ", "#")):
            break
        g = re.match(r"^  - (.+):\s*$", line)
        if g:
            group = g.group(1).strip('"')
        top = re.match(r"^  - [^:]+: (\S+)\.md\s*$", line)
        if top and top.group(1) != "index":
            out.append(top.group(1))
        o = re.match(r"^      - Overview: (\S+)\.md$", line)
        if o and group == "Practical Tools":
            out.append(o.group(1))
    return out


STANDALONE = {(s, slug) for s in SITES for slug in standalone_slugs(s)}

# Interactive pieces the MkDocs pages never had: (section, slug) ->
# {heading the piece goes just before: directive line}.
INSERTS = {
    ("radio", "decibels"): {"## S-Meters: Decibels on Your Receiver": "::dbcalc"},
    ("electronics", "diodes_and_leds"): {"### Why a Resistor, and Not Just the Right Voltage": "::ledcalc"},
    ("electronics", "voltage_divider"): {"### Why You Can't Power Things From a Divider": "::dividercalc"},
    ("electronics", "resistor_color_codes"): {"## Why Only Certain Values Exist": "::colourcalc"},
    ("radio", "dipoles_and_verticals"): {"## Idea Two: Shape Sets the Pattern and Polarization": "::antennacalc"},
}

ADMONITION = re.compile(r'^(?P<ind> *)(?P<kind>!!!|\?\?\?\+?) (?P<type>[a-z]+)(?: "(?P<title>[^"]*)")?\s*$')
FIGURE_IMG = re.compile(r'!\[(?P<alt>[^\]]*)\]\((?P<src>[^)\s]+)\)(?:\{\s*width="(?P<w>\d+)"\s*\})?')
LINK = re.compile(r'\]\((?P<target>[^)\s]+)\)')
FENCE = re.compile(r'^(?P<ind> *)``` ?(?P<lang>[\w+-]+)(?P<rest>.*)$')


def site_of_url(url: str) -> tuple[str, str] | None:
    for section, (_, base) in SITES.items():
        if url == base or url.startswith(base + "/"):
            return section, url[len(base) + 1 :]
    return None


def rewrite_target(target: str, section: str, base: str = "") -> str:
    """Map an old link target to the new site, or to the live old page.

    base: the docs folder a relative target starts from. A Markdown link is
    relative to its file's folder; an href in inline SVG or HTML is relative
    to the old page's URL, which MkDocs serves as a folder (page/).
    """
    if target.startswith("#"):
        return target
    hit = site_of_url(target)
    if hit:
        sec, path = hit
    elif re.match(r"^[a-z]+:", target):
        return target
    else:
        sec, path = section, target
        if base and not path.startswith("/"):
            keep = "/" if path.partition("#")[0].endswith("/") else ""
            p, hsh, a = path.partition("#")
            path = (posixpath.normpath(posixpath.join(base, p)) + keep if p else "") + hsh + a
    path, _, anchor = path.partition("#")
    slug = path.removesuffix(".md").removesuffix("/").removesuffix("index")
    slug = slug.rstrip("/")
    frag = f"#{anchor}" if anchor else ""
    if (sec, slug) in CONVERTED:
        return f"/{sec}/{slug}/{frag}"
    if not slug:
        return f"/{sec}/{frag}"
    return f"{SITES[sec][1]}/{slug}/{frag}"


def rewrite_links(text: str, section: str, page: str = "") -> str:
    def sub(m: re.Match) -> str:
        t = m.group("target")
        if t.startswith(("images/", "downloads/", "/images/", "/downloads/")):  # already the new site's
            return m.group(0)
        return f"]({rewrite_target(t, section, posixpath.dirname(page))})"

    return LINK.sub(sub, text)


def block_extent(lines: list[str], start: int, indent: int) -> int:
    """Index after the indented body that belongs to the line at start."""
    i = start + 1
    while i < len(lines):
        line = lines[i]
        if line.strip() and len(line) - len(line.lstrip(" ")) < indent + 4:
            break
        i += 1
    while i > start + 1 and not lines[i - 1].strip():
        i -= 1
    return i


def dedent(lines: list[str], n: int) -> list[str]:
    return [l[n:] if l.startswith(" " * n) else l.lstrip(" ") for l in lines]


def depth(lines: list[str]) -> int:
    """How deeply admonitions nest inside these lines (0 = none)."""
    best = 0
    for line in lines:
        m = ADMONITION.match(line)
        if m:
            best = max(best, 1 + len(m.group("ind")) // 4)
    return best


def convert_admonitions(lines: list[str]) -> list[str]:
    out: list[str] = []
    i = 0
    while i < len(lines):
        m = ADMONITION.match(lines[i])
        if not m or m.group("ind"):
            out.append(lines[i])
            i += 1
            continue
        end = block_extent(lines, i, 0)
        body = dedent(lines[i + 1 : end], 4)
        while body and not body[0].strip():
            body.pop(0)
        inner = convert_admonitions(body)
        colons = ":" * (3 + depth(body))
        kind = m.group("kind")
        attrs = "{collapsed}" if kind == "???" else "{open}" if kind == "???+" else ""
        title = m.group("title")
        label = f"[{title}]" if title else ""
        out.append(f"{colons}{m.group('type')}{label}{attrs}")
        out.extend(inner)
        out.append(colons)
        i = end
    return out


def local(src: str, page: str) -> str:
    """A path in the old docs/, from a page that may sit in a folder (tools/x.md uses ../images/)."""
    return posixpath.normpath(posixpath.join(posixpath.dirname(page), src))


def convert_assets(text: str, section: str, page: str, images: set[str], downloads: list[str]) -> str:
    """Images and downloads linked outside a figure: copied, and pointed at /images/ and /downloads/."""
    def sub(m: re.Match) -> str:
        path = local(m.group("t"), page)
        if path.startswith("images/"):
            images.add(path)
            return f"]({'/images/' + section + '/' + path.removeprefix('images/')}{m.group('rest')})"
        if path.startswith("downloads/"):
            name = path.removeprefix("downloads/")
            if name not in downloads:
                downloads.append(name)
            return f"](/downloads/{section}/{name}{m.group('rest')})"
        return m.group(0)

    return re.sub(r"\]\((?P<t>(?:\.\./)*(?:images|downloads)/[^)\s]+)(?P<rest>[^)]*)\)", sub, text)


def convert_figures(text: str, section: str, page: str, images: set[str]) -> str:
    def sub(m: re.Match) -> str:
        block = m.group(1)
        img = FIGURE_IMG.search(block)
        cap = re.search(r"<figcaption>(.*?)</figcaption>", block, re.S)
        src = local(img.group("src"), page)
        images.add(src)
        width = f' width="{img.group("w")}"' if img.group("w") else ""
        alt = img.group("alt").replace('"', "&quot;")
        caption = f"\n  <figcaption>{cap.group(1).strip()}</figcaption>" if cap else ""
        return (
            f'<figure>\n  <img src="/images/{section}/{src.removeprefix("images/")}" '
            f'alt="{alt}"{width} loading="lazy">{caption}\n</figure>'
        )

    return re.sub(r"<figure markdown>\n(.*?)\n</figure>", sub, text, flags=re.S)


def convert_recap(text: str) -> str:
    def sub(m: re.Match) -> str:
        items = re.split(r"^-   ", m.group(1), flags=re.M)[1:]
        out = [":::recap"]
        for item in items:
            parts = [p.strip() for p in re.split(r"\n\s*---\s*\n", item, maxsplit=1)]
            head = parts[0]
            body = re.sub(r"\s*\n\s*", " ", parts[1]) if len(parts) > 1 else ""
            out.append(f"- {head}\n  {body}")
        out.append(":::")
        return "\n".join(out)

    return re.sub(r'<div class="grid cards[^"]*" markdown>\n(.*?)\n</div>', sub, text, flags=re.S)


ICON = re.compile(r":(?:material|octicons|fontawesome)-[\w-]+:(?:\{[^}]*\})?\s*")


def convert_icons(text: str) -> str:
    """Material's icon shortcodes go: the words beside them carry the meaning."""
    return ICON.sub("", text)


def convert_annotations(text: str) -> str:
    """A code annotation `// (1)!` keeps its number; the numbered list after the block explains it."""
    return re.sub(r"\((\d+)\)!", r"(\1)", text)


def convert_attr_lists(text: str) -> str:
    """Material's `{ .class }` after a link or image: a button, a crop. The plain link or image stays."""
    return re.sub(r"(\]\([^)]*\))\{[^}\n]*\}", r"\1", text)


def convert_grids(text: str) -> str:
    """A card grid that is not the Quick Recap becomes a :::grid, set like the recap."""
    return text.replace(":::recap", ":::grid")


def convert_tabs(lines: list[str]) -> list[str]:
    """Content tabs (=== "Name") become ::::tabs with one :::tab[Name] each, shown one after another."""
    out, i = [], 0
    while i < len(lines):
        m = re.match(r'^(\s*)=== "(.+)"\s*$', lines[i])
        if not m:
            out.append(lines[i])
            i += 1
            continue
        ind = len(m.group(1))
        tabs = []
        while i < len(lines):
            m = re.match(r'^(\s*)=== "(.+)"\s*$', lines[i])
            if not m or len(m.group(1)) != ind:
                break
            end = block_extent(lines, i, ind)
            tabs.append((m.group(2), dedent(lines[i + 1:end], ind + 4)))
            i = end
            while i < len(lines) and not lines[i].strip() and i + 1 < len(lines) and re.match(r'^\s*=== "', lines[i + 1]):
                i += 1
        # an outer fence needs more colons than any admonition nested inside it
        tab = ":" * (3 + max(depth(body) for _, body in tabs))
        pad = " " * ind
        out.append(f"{pad}{tab}:tabs")
        for name, body in tabs:
            out.append(f"{pad}{tab}tab[{name}]")
            out += [(pad + l) if l.strip() else l for l in body]
            out.append(pad + tab)
        out.append(f"{pad}{tab}:")
    return out


def convert_snippets(text: str, section: str, page: str) -> str:
    """An SVG snippet (a transit map) is inlined, its links pointed at the new site."""
    repo = SITES[section][0]

    def sub(m: re.Match) -> str:
        svg = (SRC / repo / m.group(1)).read_text()
        svg = re.sub(r"<\?xml[^>]*>\s*", "", svg)
        svg = re.sub(r'href="([^"]+)"', lambda h: f'href="{rewrite_target(h.group(1), section, page)}"', svg)
        return relight(svg).strip()

    return re.sub(r'^--8<-- "(docs/images/[^"]+\.svg)"$', sub, text, flags=re.M)


def convert_math(lines: list[str]) -> list[str]:
    """Arithmatex's \\[ ... \\] and \\( ... \\) become remark-math's $$ blocks and inline $$...$$; code is left alone."""
    out, in_code = [], False
    for line in lines:
        if re.match(r"^\s*```", line):
            in_code = not in_code
        if in_code:
            out.append(line)
            continue
        ind = line[: len(line) - len(line.lstrip())]
        m = re.match(r"^\s*\\\[(.*?)\\\]\s*$", line)
        if m:  # a whole formula on one line
            out += [f"{ind}$$", f"{ind}{m.group(1).strip()}", f"{ind}$$"]
            continue
        if re.match(r"^\s*\\\[\s*$", line) or re.match(r"^\s*\\\]\s*$", line):
            out.append(f"{ind}$$")
            continue
        if re.match(r"^\s*\\\[", line):  # opens with the formula's first line
            out += [f"{ind}$$", f"{ind}{line.strip()[2:].strip()}"]
            continue
        if re.search(r"\\\]\s*$", line):
            out += [line.rstrip()[:-2].rstrip(), f"{ind}$$"]
            continue
        out.append(re.sub(r"\\\((.+?)\\\)", lambda mm: f"$${mm.group(1).strip()}$$", line))  # $$ inline: single $ is off, prices use it
    return out


def convert_fences(lines: list[str]) -> list[str]:
    out = []
    for line in lines:
        m = FENCE.match(line)
        if m:
            rest = re.sub(r'\s*linenums="\d+"', "", m.group("rest")).strip()
            line = f"{m.group('ind')}```{m.group('lang')}{' ' + rest if rest else ''}"
        out.append(line)
    return out


def yaml_str(text: str) -> str:
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def split_front_matter(text: str) -> tuple[str, str]:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return m.group(1), text[m.end() :]


STAGE_ITEM = re.compile(r"^- \*\*\[(?P<t>[^\]]+)\]\((?P<u>[^)\s]+)\)\*\* — (?P<hook>.+)$")


def convert_topic(body: str) -> str:
    """An Overview page: the transit map becomes ::topicmap (drawn from the
    structure), and each stage's article list becomes a :::cards block."""
    body = re.sub(r'<figure class="transit-map">.*?</figure>', "::topicmap", body, flags=re.S)
    out, cards = [], []

    def flush():
        if cards:
            out.append(":::cards")
            for t, u, hook in cards:
                out.extend([f"- [{t}]({u})", "", f"  {hook}", ""])
            out.extend([":::", ""])
            cards.clear()

    for line in body.splitlines():
        m = STAGE_ITEM.match(line)
        if m:
            cards.append((m.group("t"), m.group("u"), m.group("hook")))
            continue
        if cards and not line.strip():
            continue
        flush()
        out.append(line)
    flush()
    return "\n".join(out)


# The old sites called each other "Exploring Electronics", "this site's sister site" and so on.
# Here they are sections of one site. Anki deck names stay: they are the real decks' names in
# the downloads, set in italics or shown in code blocks. Specific sentences first, then patterns.
ONE_SITE_SENTENCES = [
    ("The foundations live on this site's sister site, **[Exploring Electronics](/electronics/)**, so they're written once and shared rather than repeated here. The path keeps that site's own reading order",
     "The foundations live in the **[Electronics](/electronics/)** section, so they're written once and shared rather than repeated here. The path keeps that section's own reading order"),
    ("Two lines on Exploring Electronics meet at Radio Fundamentals, where this site's line begins.",
     "Two lines in Electronics meet at Radio Fundamentals, where Radio's line begins."),
    ("[Exploring Electronics](/electronics/) — the full sister site, including",
     "[Electronics](/electronics/) — the whole section, including"),
    ("(which [Exploring Radio](/radio/start_here/) maps to this site's articles)",
     "(which [Start Here](/radio/start_here/) in Radio maps to these articles)"),
    ("[Start Here on Exploring Radio]", "[Start Here in Radio]"),
    ("This is the site's **exam-prep** deck", "This is the Radio section's **exam-prep** deck"),
]
NAMES = "Electronics|Radio|CNC"


def one_site(text: str) -> str:
    """Rewrite the old sites' names for each other as sections of this one, outside code."""
    for old, new in ONE_SITE_SENTENCES:
        text = text.replace(old, new)
    out, fence = [], None
    for line in text.split("\n"):
        m = re.match(r"\s*(`{3,}|~{3,})", line)
        if m and (fence is None or m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence)):
            fence = None if fence else m.group(1)
            out.append(line)
            continue
        if fence:
            out.append(line)
            continue
        line = line.replace("this site's", "this section's").replace("this site’s", "this section’s")
        # "every circuit on this site" meant the old site, which was one section of this one
        line = re.sub(r"\b(on|in|from|throughout|over) this site\b",
                      lambda m: ("in" if m.group(1) == "on" else m.group(1)) + " this section", line)
        line = line.replace("On this site", "In this section").replace("this site", "this section")
        line = re.sub(rf"\*\*On Exploring ({NAMES})\*\*", r"**In \1**", line)
        line = re.sub(rf">Exploring ({NAMES})</text>", r">\1</text>", line)  # a figure's label
        line = re.sub(rf", on Exploring ({NAMES})", r", in \1", line)  # link titles in figures
        line = re.sub(rf"Exploring ({NAMES})' ", r"\1' ", line)
        line = re.sub(rf"\(Exploring ({NAMES})\)", r"(\1)", line)
        line = re.sub(rf"^(\s*[-*] )\[Exploring ({NAMES})\]", r"\1[\2]", line)  # a list of links
        line = re.sub(rf"(^|[.!?] )\[Exploring ({NAMES})\]", r"\1[The \2 section]", line)
        line = re.sub(rf"\[Exploring ({NAMES})\]", r"[the \1 section]", line)
        line = re.sub(rf" on Exploring ({NAMES})\b", r" in the \1 section", line)
        line = re.sub(rf"(^|[.!?] )Exploring ({NAMES})\b(?!\*)", r"\1The \2 section", line)
        line = re.sub(rf"(?<!\*)Exploring ({NAMES})\b(?!\*)", r"the \1 section", line)
        out.append(line)
    return "\n".join(out)


def convert_page(section: str, page: str) -> tuple[str, set[str], list[str]]:
    repo, _ = SITES[section]
    text = (SRC / repo / "docs" / f"{page}.md").read_text()
    fm, body = split_front_matter(text)
    meta = [l for l in fm.splitlines()]
    images: set[str] = set()
    downloads: list[str] = []

    h1 = re.search(r"^# (.+)$", body, re.M)
    body = body[: h1.start()] + body[h1.end() :]
    meta.append(f'heading: "{h1.group(1)}"')

    about = re.search(r'^!!! abstract "([^"]+)"\n((?:    .*\n|\n)+?)(?=\S)', body, re.M)
    if about:
        if about.group(1) in ("Beginner", "Intermediate", "Advanced"):
            meta.append(f"level: {about.group(1)}")  # a shelf page's is titled after the shelf: no level
        lede = "\n".join(dedent(about.group(2).rstrip().splitlines(), 4))
        body = body[: about.start()] + f":::about\n{lede}\n:::\n\n" + body[about.end() :]

    snip = re.search(r'^--8<-- "snippets/anki/(\w+)\.md"$', body, re.M)
    if snip:
        slug = snip.group(1)
        block = (SRC / repo / "snippets" / "anki" / f"{slug}.md").read_text()
        paras = [p.strip() for p in block.split("\n\n") if p.strip()]
        blurb = paras[2]
        cards = re.search(r"Add (\d+) cards", block).group(1)
        detail = re.sub(r"\s*\[How the flashcards work\]\([^)]*\)", "", paras[4])
        meta += [
            "deck:",
            f"  file: /downloads/{section}/{slug}.apkg",
            f"  cards: {cards}",
            f"  blurb: {yaml_str(blurb)}",
            f"  detail: {yaml_str(detail)}",
        ]
        downloads.append(f"{slug}.apkg")
        body = body[: snip.start()] + "::flashcards" + body[snip.end() :]

    if (section, page) in STANDALONE:
        meta.append("kind: standalone")
    if (section, page) in TOPICS:
        meta.append("kind: topic")
        body = convert_topic(body)
    # tabs first: everything inside them is indented, and later passes don't keep indentation
    body = "\n".join(convert_tabs(body.splitlines()))
    body = convert_figures(body, section, page, images)
    body = convert_assets(body, section, page, images, downloads)
    body = convert_recap(body)
    if not re.search(r"^## Quick Recap\s*\n\s*:::recap", body, re.M):
        body = convert_grids(body)
    else:  # only the grid under Quick Recap is the recap
        head, _, tail = body.partition("## Quick Recap")
        body = convert_grids(head) + "## Quick Recap" + tail
    body = convert_snippets(body, section, page)
    body = convert_attr_lists(convert_annotations(convert_icons(body)))
    lines = convert_math(convert_fences(body.splitlines()))
    lines = convert_admonitions(lines)
    lines = [l for l in lines if l.strip() != "---"]
    body = rewrite_links("\n".join(lines), section, page)
    for heading, directive in INSERTS.get((section, page), {}).items():
        if f"\n{heading}\n" not in body:
            raise SystemExit(f"{section}/{page}: no heading {heading!r} to insert {directive} before")
        body = body.replace(f"\n{heading}\n", f"\n{directive}\n\n{heading}\n")
    body = one_site(re.sub(r"\n{3,}", "\n\n", body).strip() + "\n")
    meta = [one_site(l) if l.startswith(("description:", "  blurb:", "  detail:")) else l for l in meta]

    meta.append(f"section: {section}")
    header = "---\n" + "\n".join(meta) + "\n---\n\n"
    note = f"<!-- Converted from {repo}/docs/{page}.md by tools/convert.py. -->\n\n"
    return header + note + body, images, downloads


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--check", action="store_true", help="fail if any output is stale; write nothing")
    ap.add_argument("--overwrite", action="store_true", help="really rewrite src/content from the old sites, losing every edit since")
    args = ap.parse_args()
    if not args.check and not args.overwrite:
        print("convert.py is retired: src/content/ is the source now, and converting again would overwrite it.\n"
              "Pass --check to compare with the old sites, or --overwrite if you really mean it.", file=sys.stderr)
        return 2
    stale = []
    for section, page in PAGES:
        repo, _ = SITES[section]
        text, images, downloads = convert_page(section, page)
        dest = ROOT / "src" / "content" / section / f"{page}.md"
        figures = {}
        for src in sorted(images):
            out = ROOT / "public" / "images" / section / src.removeprefix("images/")
            figures[out] = SRC / repo / "docs" / src
        if args.check:
            if not dest.exists() or dest.read_text() != text:
                stale.append(str(dest.relative_to(ROOT)))
            for out, src in figures.items():
                if src.suffix == ".svg" and (not out.exists() or out.read_text() != relight(src.read_text())):
                    stale.append(str(out.relative_to(ROOT)))
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text)
        for out, src in figures.items():
            out.parent.mkdir(parents=True, exist_ok=True)
            if src.suffix == ".svg":  # relit for the warm-grey paper (tools/relight.py)
                out.write_text(relight(src.read_text()))
            else:
                shutil.copyfile(src, out)
        for name in downloads:
            out = ROOT / "public" / "downloads" / section / name
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SRC / repo / "docs" / "downloads" / name, out)
        print(f"{section}/{page}: {len(images)} figures, {len(downloads)} decks")
    if stale:
        print("stale:", *stale, sep="\n  ")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
