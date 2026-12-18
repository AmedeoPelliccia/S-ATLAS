"""Count and check relative link occurrences in this repository's Markdown dialect.

Run on a clean tree. Each inline destination counts once, including images, repeats
and same-document fragments. Counts are by source directory. Fenced code, inline
code, external URLs, reference-style links and raw HTML links are outside the count.
Check ATX heading fragments, named anchors and the offline explorer's case IDs.
No network, JavaScript execution, HTML rendering or full CommonMark parser.
"""
import argparse
from collections import Counter
from functools import lru_cache
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[2]
LINK = re.compile(r'\]\((?:<([^>]+)>|([^\s()]+))(?:\s+"[^"]*")?\)')


def lines(path):
    fence = None
    for number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        if fence:
            if fence.fullmatch(line):
                fence = None
            continue
        start = re.match(r" {0,3}(`{3,}|~{3,})", line)
        if start:
            mark = start[1]
            fence = re.compile(r" {0,3}%s{%d,}\s*" % (mark[0], len(mark)))
        else:
            yield number, line


@lru_cache(maxsize=None)
def fragments(path):
    if path.suffix.lower() == ".md":
        ids = set()
        for _, line in lines(path):
            ids.update(re.findall(r'<a\s+(?:id|name)="([^"]+)"', line))
            heading = re.match(r" {0,3}#{1,6}\s+(.+)", line)
            if heading:
                label = re.sub(r"\s+#+\s*$", "", heading[1]).strip().lower()
                base = re.sub(r"[^\w -]", "", label).replace(" ", "-")
                slug, n = base, 0
                while slug in ids:
                    n += 1
                    slug = f"{base}-{n}"
                ids.add(slug)
        return ids
    if path.suffix.lower() == ".html":
        text = path.read_text(encoding="utf-8")
        ids = set(re.findall(r'<[^>]+\sid="([^"]+)"', text))
        snapshot = re.search(r'<script id="snapshot" type="application/json">(.*?)</script>', text, re.S)
        if snapshot:
            data = json.loads(snapshot[1])
            for group in ("records", "scenarios", "engineering"):
                ids.update(row["id"] for row in data.get(group, []))
        return ids
    return set()


def inspect(root, core_only=False):
    fragments.cache_clear()
    root = root.resolve()
    scope = root / "System-of-Systems" if core_only else root
    counts, errors = Counter(), []
    for path in sorted(scope.rglob("*.md")):
        relative = path.relative_to(root)
        if ".git" in relative.parts:
            continue
        if not path.resolve().is_relative_to(scope):
            errors.append(f"{relative} outside scope")
            continue
        counts["markdown_files"] += 1
        nav = "navigation" in relative.parts[:-1]
        if nav:
            counts["navigation_files"] += 1
        for number, line in lines(path):
            for match in LINK.finditer(re.sub(r"(`+).*?\1", "", line)):
                href = match[1] or match[2]
                url = urlsplit(href)
                if url.scheme or url.netloc:
                    continue
                counts["relative_links"] += 1
                counts["navigation_links" if nav else "other_links"] += 1
                target = unquote(url.path)
                if target.startswith(("/", "\\")) or re.match("[a-zA-Z]:", target):
                    errors.append(f"{relative}:{number} outside scope {href}")
                    continue
                dest = (path.parent / target).resolve() if target else path
                reason = None
                if not dest.is_relative_to(scope):
                    reason = "outside scope"
                elif not dest.exists():
                    reason = "missing target"
                elif url.fragment:
                    counts["fragments"] += 1
                    if not dest.is_file() or unquote(url.fragment) not in fragments(dest):
                        reason = "unknown fragment"
                if reason:
                    errors.append(f"{relative}:{number} {reason} {href}")
    if not counts["markdown_files"]:
        errors.append("No Markdown files found")
    return dict(scope="core" if core_only else "tree", **counts, errors=errors)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--root", type=Path, default=ROOT, help="repository root to inspect")
    cli.add_argument("--core-only", action="store_true", help="restrict sources and targets to the core")
    args = cli.parse_args()
    report = inspect(args.root, args.core_only)
    print(json.dumps(report, indent=2))
    sys.exit(1 if report["errors"] else 0)
