#!/usr/bin/env python3
# Generated 2026-12-09 - Claude Opus 5.5 - DEFINITIONS.md: the breakdown of S-ATLAS with one short definition per node
"""Writes DEFINITIONS.md, the breakdown of S-ATLAS with one short definition for each chapter, group and subdivision,
laid out like the tables of S1000D Issue 7, Chap 8.2.5. It writes only with --apply.

    python3 -B tools/build_definitions.py ROOT                          # plan: say whether the file would change
    python3 -B tools/build_definitions.py ROOT --apply [--date DATE]    # write DEFINITIONS.md

Codes, titles, levels and order come from the coded folders, read as tools/build_stubs.py reads them. The file keeps
what only a person writes: the version, date and status of its front matter, every definition, the rows of its table
of sources and the rows of its change log. Everything else is generated. A definition or a source row whose code is
not a folder of the tree stops the run: it is never dropped. --date is the date of a file written for the first time.
"""
import argparse
from datetime import date
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_stubs  # noqa: E402
import draft_readme  # noqa: E402

FILE = "DEFINITIONS.md"
DOC_ID = "SATLAS-DEF-001"
TITLE = "S-ATLAS — Breakdown and Definitions"
STATES = ("proposed", "ratified")
SECTION_DEFS = "3. Definitions"
SECTION_SOURCES = "4. Sources of the definitions"
SECTION_LOG = "Change log"
HEAD_TOP = "| Master range | Chapter | Title |"
HEAD_DEFS = "| Chapter | Group | Subdivision | Title | Definition |"
HEAD_SOURCES = "| Chapter | State | Drafted | Sources |"
HEAD_LOG = "| Version | Date | Change |"
FORBIDDEN = re.compile(r"\bTRL\b|\bLC-?0?\d{1,2}\b|\bG-ATLAS\b|\bCODE\b|YYYY-MM-DD")

INTRO = """\
Every chapter, group and subdivision of S-ATLAS, with a short definition of what it covers. The layout follows the \
tables of definitions of a maintained SNS in S1000D Issue 7, Chap 8.2.5 \
(DMC-S1000D-A-50-50-0000-00A-017A-D, 2026-07-16), from its Table 3: one table per chapter, the chapter first, then its \
groups and subdivisions. Only the layout is taken; no text of S1000D is reproduced. [INDEX.md](INDEX.md) gives the \
same tree with a link to every README.

[`tools/build_definitions.py`](tools/build_definitions.py) writes the codes, titles and order from the folders, and \
lint T11 checks them. The definitions are written by hand in this file, their only home. Every definition is plane 2, \
doctrine of the authority, and stays proposed until it is ratified at merge. A blank definition is not yet written."""

RULES = """\
1. One sentence, two at most: what the node covers at its level, a function, a subject or a record, and its boundary.
2. A chapter covers its groups, a group covers its subdivisions, and a subdivision narrows its group.
3. Programme-agnostic: no programme, configuration, heritage aircraft, value, applicability or effectivity. A zone is \
effectivity, not an address.
4. Functions, not molecules: say what the node does or holds; name a technology only where the title of the node \
already binds it.
5. Draft from the doctrine of the node, which the source line of its stub opens, and record the sources in section 4. \
A definition drafted without a doctrine source says so there. Never copy the text of S1000D, ATA or any other standard.
6. Current terms only: S-ATLAS, Energy-Carrier, stages LC-A to LC-N; no TRL. No `|` inside a definition.
7. A node's README expands its definition and agrees with it. Report a disagreement; do not settle it in either file."""


def nodes(root):
    """(relative path, depth, code, title) of every coded folder, in the order of the tree; depth 1 is a master range."""
    out = []

    def walk(folder, rel, depth):
        for name in build_stubs.children(folder, depth):
            out.append((rel / name, depth + 1, build_stubs.code_of(name), build_stubs.title_of(name)))
            walk(folder / name, rel / name, depth + 1)
    walk(root, pathlib.PurePosixPath(), 0)
    return out


def cells(line):
    """The cells of a table row, or None when the line is not one."""
    s = line.strip()
    if len(s) < 2 or not (s.startswith("|") and s.endswith("|")):
        return None
    return [c.strip() for c in s[1:-1].split("|")]


def row(values):
    return "|" + "|".join(f" {v} " if v else " " for v in values) + "|"


def parse(text):
    """(front matter kept, definitions by code, source rows by chapter, change log rows) of the file as it stands."""
    kept = {}
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if m:
        for line in m.group(1).split("\n"):
            key, _, value = line.partition(":")
            if key.strip() in ("version", "date", "status"):
                kept[key.strip()] = value.strip().strip('"')
    defs, sources, log, section = {}, {}, [], None
    for n, line in enumerate(text.split("\n"), 1):
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        c = cells(line)
        if c is None or all(re.fullmatch(r":?-+:?", x) for x in c):
            continue
        if section == SECTION_DEFS and line.strip() != HEAD_DEFS:
            if len(c) != 5:
                raise SystemExit(f"STOP: {FILE} line {n}: a row of the definitions has {len(c)} cells, not 5")
            code = next((x for x in c[:3] if x), "")
            if code in defs:
                raise SystemExit(f"STOP: {FILE} line {n}: {code} has two rows")
            defs[code] = c[4]
        elif section == SECTION_SOURCES and line.strip() != HEAD_SOURCES:
            if len(c) != 4 or c[0] in sources:
                raise SystemExit(f"STOP: {FILE} line {n}: a source row has 4 cells and one chapter")
            sources[c[0]] = c
        elif section == SECTION_LOG and line.strip() != HEAD_LOG:
            if len(c) != 3:
                raise SystemExit(f"STOP: {FILE} line {n}: a change log row has 3 cells")
            log.append(c)
    return kept, defs, sources, log


def render(root, kept, defs, sources, log, day):
    """The whole file, from the folders and from what the file keeps."""
    tree = nodes(root)
    codes = {code: depth for _, depth, code, _ in tree}
    stray = sorted(code for code, text in defs.items() if text and codes.get(code, 1) < 2)  # a blank row goes
    if stray:
        raise SystemExit(f"STOP: {FILE} defines codes that are not chapters, groups or subdivisions of the tree: "
                         f"{', '.join(stray)}; move or delete each by hand")
    stray = sorted(code for code in sources if codes.get(code) != 2)
    if stray:
        raise SystemExit(f"STOP: {FILE} has source rows for codes that are not chapters of the tree: {', '.join(stray)}")
    version, when, status = kept.get("version", "0.1.0"), kept.get("date", day), kept.get("status", "proposed")
    log = log or [["0.1.0", when, "First issue: the breakdown of the tree; no definition yet"]]
    out = ["---", f"document_id: {DOC_ID}", f'title: "{TITLE}"', f'version: "{version}"', f'date: "{when}"',
           f"status: {status}", "agnostic: true", "---", "", f"# {TITLE}", "", INTRO, "",
           "## 1. Writing a definition", "", RULES, "", "## 2. Top level breakdown", "",
           "Table 1. Master ranges and chapters", "", HEAD_TOP, "|---|---|---|"]
    for _, depth, code, title in tree:
        if depth == 1:
            out.append(row([code.replace("-", "–"), "", title]))
        elif depth == 2:
            out.append(row(["", code, title]))
    out += ["", "## " + SECTION_DEFS, ""]
    number, ranges, chapters = 1, 0, 0
    for i, (rel, depth, code, title) in enumerate(tree):
        if depth == 1:
            ranges, chapters = ranges + 1, 0
            out += [f"### 3.{ranges} Master range [`{code.replace('-', '–')}`]({rel}/README.md) — {title}", ""]
        elif depth == 2:
            number, chapters = number + 1, chapters + 1
            out += [f"#### 3.{ranges}.{chapters} Chapter [`{code}`]({rel}/README.md) — {title}", "",
                    f"Table {number}. Chapter {code} — {title}", "", HEAD_DEFS, "|---|---|---|---|---|",
                    row([code, "", "", title, defs.get(code, "")])]
            for _, d, c, t in tree[i + 1:]:
                if d <= 2:
                    break
                out.append(row(["", c, "", t, defs.get(c, "")] if d == 3 else ["", "", c, t, defs.get(c, "")]))
            out.append("")
    out += ["## " + SECTION_SOURCES, "",
            "One row for each chapter that holds a definition: its state, the date of drafting and the sources, "
            "each with its plane.", "", HEAD_SOURCES, "|---|---|---|---|"]
    out += [row(sources[code]) for _, depth, code, _ in tree if depth == 2 and code in sources]
    out += ["", "## " + SECTION_LOG, "", HEAD_LOG, "|---|---|---|"] + [row(r) for r in log]
    return "\n".join(out) + "\n"


def build(root, day=None):
    """(path, text as it stands or None, text to write)."""
    path = root / FILE
    old = path.read_text(encoding="utf-8") if path.is_file() else None
    day = day or date.today().isoformat()
    if not draft_readme.valid_date(day):
        raise SystemExit(f"STOP: the date {day} is not a real date written YYYY-MM-DD")
    kept, defs, sources, log = parse(old or "")
    return path, old, render(root, kept, defs, sources, log, day)


def problems(root):
    """T11: the file is what this script writes, and its definitions and sources follow its rules."""
    try:
        path, old, new = build(root, "2000-01-01")
    except SystemExit as stop:
        return [str(stop)]
    if old is None:
        return [f"{FILE}: missing; run python3 -B tools/build_definitions.py . --apply"]
    out = [] if old == new else [f"{FILE}: differs from what tools/build_definitions.py writes; run it with --apply"]
    kept, defs, sources, _ = parse(old)
    if kept.get("status") not in STATES:
        out.append(f"{FILE}: status must be one of {', '.join(STATES)}")
    if not draft_readme.valid_date(kept.get("date", "")):
        out.append(f"{FILE}: the date must be a real date written YYYY-MM-DD")
    depth = {code: d for _, d, code, _ in nodes(root)}
    chapter_of = {code: code.split("-")[0] for code in depth}
    for code, text in defs.items():
        m = FORBIDDEN.search(text)
        if text and m:
            out.append(f"{FILE}: the definition of {code} holds {m.group(0)!r}")
    defined = {chapter_of[c] for c, text in defs.items() if text and c in chapter_of}
    for chapter in sorted(defined - set(sources)):
        out.append(f"{FILE}: chapter {chapter} holds definitions but no row in section 4")
    for chapter in sorted(set(sources) - defined):
        out.append(f"{FILE}: chapter {chapter} has a row in section 4 but no definition")
    for chapter, c in sorted(sources.items()):
        if c[1] not in STATES or not draft_readme.valid_date(c[2]) or not c[3]:
            out.append(f"{FILE}: the source row of {chapter} needs a state ({', '.join(STATES)}), a date and sources")
    return out


def main(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("root", type=pathlib.Path)
    p.add_argument("--apply", action="store_true")
    p.add_argument("--date", help="date of a file written for the first time, YYYY-MM-DD; default today")
    a = p.parse_args(argv)
    path, old, new = build(a.root.resolve(), a.date)
    state = "new" if old is None else "current" if old == new else "to update"
    if a.apply and state == "new":
        draft_readme.write_atomic(path, new)
    elif a.apply and state == "to update":
        draft_readme.write_if_unchanged(path, old, new)
    print(f"{'APPLY' if a.apply else 'PLAN '} {FILE}: {state}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
