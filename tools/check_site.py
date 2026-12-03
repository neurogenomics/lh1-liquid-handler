#!/usr/bin/env python3
"""Check the links, images and website safety of README.md and every Markdown page in docs/.

Run from the repository root:   python tools/check_site.py [--quiet]

The docs/ folder is published as a website by GitHub Pages (Jekyll with kramdown). This script does the checks that
matter for that without needing Jekyll:
  * every relative link and image points at a file that exists (and, for a link to a heading, at a heading that exists);
  * links from docs/ do not climb out of docs/ with "../" (those work on GitHub but break on the website: use a full
    https://github.com/neurogenomics/lh1-liquid-handler/blob/main/... link instead);
  * full links to this repository on GitHub point at a file or folder that exists here;
  * every reference-style link [text][id] has a definition;
  * no page in docs/ contains text that Jekyll's Liquid templating or kramdown would misread: double braces, brace-percent
    tags outside a raw block, double dollar signs (kramdown maths), or a bare file name with an underscore after a digit
    (kramdown can read the underscores as italics).
External links are counted, not fetched.

Exit status 0 = no problems; 1 = at least one problem (each printed as page:line: message).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
REPO_URL = re.compile(r"^https://github\.com/neurogenomics/lh1-liquid-handler/(?:blob|tree|raw)/main/([^#?]*)")
INLINE = re.compile(r"(!?)\[((?:[^\[\]]|\[[^\]]*\])*)\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
REFUSE = re.compile(r"(!?)\[((?:[^\[\]]|\[[^\]]*\])+)\]\[([^\]]*)\]")
REFDEF = re.compile(r"^\s{0,3}\[([^\]]+)\]:\s*<?(\S+?)>?(?:\s+.*)?$")
HTML_SRC = re.compile(r"<(?:img|a|source)\b[^>]*?\s(?:src|href)=\"([^\"]+)\"", re.I)
EXPLICIT_ID = re.compile(r"(?:<a\s+(?:id|name)=\"([^\"]+)\"|\{#([\w\-]+)\})")


def slugs(text: str) -> set[str]:
    """possible heading ids: GitHub's rule and kramdown's (close but not identical)"""
    t = re.sub(r"<[^>]+>", "", text)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)      # link text only
    t = t.replace("`", "").replace("*", "").strip()
    out = set()
    gh = re.sub(r"[^\w\- ]", "", t.lower()).replace(" ", "-")
    out.add(gh)
    kd = re.sub(r"[^a-z0-9\- ]", "", t.lower())
    kd = re.sub(r"^[^a-z]+", "", kd).replace(" ", "-")
    out.add(kd)
    return {s for s in out if s}


def scan_lines(path: Path):
    """yield (line_no, text) outside fenced code blocks"""
    fence = None
    for i, ln in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        m = re.match(r"^\s{0,3}(`{3,}|~{3,})", ln)
        if m:
            if fence is None:
                fence = m.group(1)[0]
            elif m.group(1)[0] == fence:
                fence = None
            continue
        if fence is None:
            yield i, ln


def anchors_of(path: Path, cache={}) -> set[str]:
    if path in cache:
        return cache[path]
    ids, seen = set(), {}
    for _, ln in scan_lines(path):
        m = re.match(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$", ln)
        if m:
            for s in slugs(m.group(2)):
                n = seen.get(s, 0)
                ids.add(s if n == 0 else f"{s}-{n}")
                seen[s] = n + 1
        for a, b in EXPLICIT_ID.findall(ln):
            ids.add(a or b)
    cache[path] = ids
    return ids


def strip_code_spans(ln: str) -> str:
    return re.sub(r"(`+)(.+?)\1", lambda m: " " * len(m.group(0)), ln)


def check_page(page: Path, problems: list, stats: dict):
    in_docs = DOCS in page.parents
    rel = page.relative_to(ROOT)
    defs, uses = {}, []
    raw = False
    for ln_no, ln in scan_lines(page):
        m = REFDEF.match(ln)
        if m:
            defs[m.group(1).lower()] = (ln_no, m.group(2))
            continue
        text = strip_code_spans(ln)
        if in_docs:
            if "{% raw %}" in ln:
                raw = True
            if not raw and ("{{" in text or "{%" in text):
                problems.append(f"{rel}:{ln_no}: Liquid would read this as a template tag ('{{{{' or '{{%'); wrap it in "
                                "{% raw %} ... {% endraw %} or reword")
            if "{% endraw %}" in ln:
                raw = False
            bare = re.sub(r"\]\([^)]*\)", "]", re.sub(r"<[^>]+>|https?://\S+", "", text))
            for w in re.findall(r"\S*[0-9]_\S*?_(?![A-Za-z0-9])\S*", bare):   # kramdown: a closing _ not followed by a letter
                problems.append(f"{rel}:{ln_no}: kramdown may set part of '{w[:60]}' in italics (an underscore after a "
                                "digit); put the name in `backticks`")
            if "$$" in text:
                problems.append(f"{rel}:{ln_no}: kramdown reads '$$' as the start of a maths block; reword")
        for bang, _txt, target in INLINE.findall(text):
            uses.append((ln_no, bang == "!", target))
        for bang, txt, ref in REFUSE.findall(text):
            key = (ref or txt).lower()
            uses.append((ln_no, bang == "!", ("REF", key)))
        for target in HTML_SRC.findall(text):
            uses.append((ln_no, False, target))
    for ln_no, is_img, target in uses:
        if isinstance(target, tuple):
            key = target[1]
            if key not in defs:
                problems.append(f"{rel}:{ln_no}: reference link [{key}] has no definition")
                continue
            target = defs[key][1]
        check_target(page, rel, ln_no, is_img, target, in_docs, problems, stats)


def check_target(page, rel, ln_no, is_img, target, in_docs, problems, stats):
    kind = "image" if is_img else "link"
    if target.startswith(("mailto:",)):
        return
    m = REPO_URL.match(target)
    if m:
        stats["repo"] += 1
        p = ROOT / unquote(m.group(1)).rstrip("/")
        if not p.exists():
            problems.append(f"{rel}:{ln_no}: {kind} to this repository on GitHub, but {m.group(1)} does not exist here")
        return
    if re.match(r"^[a-z][a-z0-9+.\-]*:", target, re.I):
        stats["external"] += 1
        return
    stats["relative"] += 1
    path_part, _, frag = target.partition("#")
    path_part = unquote(path_part.split("?")[0])
    if not path_part:
        dest = page
    else:
        if path_part.startswith("/"):
            problems.append(f"{rel}:{ln_no}: {kind} '{target}' starts with '/': use a relative path")
            return
        dest = (page.parent / path_part).resolve()
        if in_docs and DOCS.resolve() not in dest.parents and dest != DOCS.resolve():
            problems.append(f"{rel}:{ln_no}: {kind} '{target}' leaves docs/: it will break on the website; use a full "
                            "https://github.com/neurogenomics/lh1-liquid-handler/blob/main/... link")
            return
        if not dest.exists():
            problems.append(f"{rel}:{ln_no}: {kind} target '{target}' does not exist")
            return
    if frag and dest.suffix == ".md":
        if frag.lower() not in anchors_of(dest):
            problems.append(f"{rel}:{ln_no}: {kind} '{target}': no heading or anchor '#{frag}' in {dest.relative_to(ROOT)}")


def main(argv) -> int:
    pages = [ROOT / "README.md"] + sorted(p for p in DOCS.rglob("*.md")
                                          if not any(part.startswith("_") for part in p.relative_to(DOCS).parts))
    problems, stats = [], {"relative": 0, "repo": 0, "external": 0}
    for p in pages:
        if p.exists():
            check_page(p, problems, stats)
    for x in problems:
        print(x)
    print(f"check_site: {len(pages)} pages, {stats['relative']} relative links and images, {stats['repo']} links to "
          f"this repository on GitHub, {stats['external']} external links (not fetched), {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
