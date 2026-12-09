#!/usr/bin/env python3
# Generated 2026-12-08 - Claude Opus 5.5 - stub READMEs for the folders of the S-ATLAS tree, and the index of the repository
"""Builds the folders of the S-ATLAS tree that do not exist yet, each with a stub README, then writes INDEX.md.
Without --apply it writes nothing and prints the plan. It never changes a README written by hand.

    python3 -B tools/build_stubs.py ROOT --tree TREE --map MAP --source SHA [--ranges 000-009,010-019]            # plan
    python3 -B tools/build_stubs.py ROOT --tree TREE --map MAP --source SHA [--ranges ...] --apply                # write
    python3 -B tools/build_stubs.py ROOT ... --check-source CLONE     # also check every source folder in a clone of Q-plus-A
    python3 -B tools/build_stubs.py ROOT --index [--apply]                                                         # INDEX.md only

TREE   the tree of the band, as JSON (S-ATLAS_tree.json)
MAP    the map from the folders of the source to the codes of the tree, as CSV (RENAME_MAP.csv)
SHA    the full commit of Q-plus-A whose folders hold the source text

A stub carries the identity of a node, its place, its children and the source of its text for the audit.
It carries no doctrine. A README is a stub while its front matter says status: stub; the audited text replaces it.
The code is written in double quotes: a YAML 1.1 reader takes 001 or 010 written bare for the integers 1 and 8.

When the plan refuses a node, the run writes nothing, INDEX.md included, and ends with status 1.

Closure groups: when the tree renamed a former group NNN-900 of the source into the closure group, the text of the
former group, with any overview merged into it, goes to the node named by the field former_text_to of the tree;
without that field, to the node of the chapter that carries the former title, or else to the Delta NNN-980
(README of the band, "Opening, closure and Delta"). The closure group itself then has no source.
"""
import argparse
import csv
import hashlib
import json
import pathlib
import posixpath
import re
import subprocess
import sys
import urllib.parse

VERSION = "0.3.1"
SOURCE_REPO = "https://github.com/AmedeoPelliccia/q-plus-a/tree"
SOURCE_BAND = "01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q+ATLANTIDE/000-099_S-ATLAS"
TITLE = r"[A-Za-z0-9][A-Za-z0-9-]*"
RANGE = re.compile(rf"^(\d{{2}})0-(\d{{2}})9_{TITLE}$")
CHAPTER = re.compile(rf"^(\d{{3}})_{TITLE}$")
GROUP = re.compile(rf"^(\d{{3}})-(\d)00_{TITLE}$")
SUB = re.compile(rf"^(\d{{3}})-(\d)([1-9])0_{TITLE}$")
GRAMMAR = {1: RANGE, 2: CHAPTER, 3: GROUP, 4: SUB}
LEVEL = {1: "master range", 2: "chapter", 3: "group", 4: "subdivision"}
TREE_LEVEL = {"chapter": 2, "section": 3, "subsection": 4}
CHILDREN = {1: ("Chapters", "Chapter"), 2: ("Groups", "Group"), 3: ("Subdivisions", "Subdivision")}
INDEX = "INDEX.md"


def code_of(name):
    return name.split("_", 1)[0]


def title_of(name):
    """The title of a folder, as the canonical register writes it: hyphens become spaces."""
    return name.split("_", 1)[1].replace("-", " ")


def front(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    pairs = (l.split(":", 1) for l in m.group(1).split("\n") if ":" in l and not l.startswith(" "))
    return {k.strip(): v.strip().strip('"') for k, v in pairs}


def is_stub(text):
    return front(text).get("status") == "stub"


def status_of(text):
    s = front(text).get("status")
    if s:
        return s
    m = re.search(r"\*\*Status:\*\*\s*([A-Za-z-]+)", text)
    return m.group(1) if m else ""


def children(d, depth):
    """Coded child folders of a folder at a depth (0 = the root), sorted by name."""
    if depth >= 4 or not d.is_dir():
        return []
    g = GRAMMAR[depth + 1]
    return sorted(c.name for c in d.iterdir() if c.is_dir() and g.match(c.name))


def render_stub(parts, kids, source):
    """The stub README of the folder whose path from the root is parts (range, chapter[, group[, subdivision]])."""
    depth = len(parts)
    code, title, parent = code_of(parts[-1]), title_of(parts[-1]), code_of(parts[-2])
    lines = ["---", f"document_id: S-ATLAS-{code}", f'title: "{code} — {title}"', f'code: "{code}"',
             f"level: {LEVEL[depth]}", "agnostic: true", "status: stub", 'version: "0.0.0"', "---", "",
             f"# {code} — {title}", "",
             f"**{LEVEL[depth].capitalize()}** of {LEVEL[depth - 1]} [`{parent}`](../README.md) · **Status:** stub, not yet audited", "",
             source, ""]
    if kids:
        head, col = CHILDREN[depth]
        lines += [f"## {head}", "", f"| {col} | Title |", "|---|---|"]
        lines += [f"| [`{code_of(k)}`]({k}/README.md) | {title_of(k)} |" for k in kids]
        lines += [""]
    lines += [f"Up: [`{parent}`](../README.md) · [S-ATLAS]({'../' * depth}README.md)", ""]
    return "\n".join(lines)


def source_url(sha, path):
    segments = f"{SOURCE_BAND}/{path}".split("/")
    return f"{SOURCE_REPO}/{sha}/" + "/".join(urllib.parse.quote(s, safe="-_.~") for s in segments)


def source_paragraph(code, paths, moved, sha):
    """moved maps a closure group to (code, relative link) of the node that receives its former text."""
    if code in moved:
        dest, link = moved[code]
        where = f"the Delta [`{dest}`]({link})" if dest.endswith("-980") else f"[`{dest}`]({link})"
        return f"**Source for the audit:** none. The text of the former group `{code}` of the source goes to {where}."
    if not paths:
        return "**Source for the audit:** none; the node is new in this tree."
    refs = [f"[`{p.rsplit('/', 1)[-1]}`]({source_url(sha, p)})" for p in paths]
    if len(refs) == 1:
        return f"**Source for the audit:** {refs[0]}, Q-plus-A at commit `{sha[:7]}`."
    return f"**Sources for the audit**, Q-plus-A at commit `{sha[:7]}`: " + " · ".join(refs) + "."


def sources(tree, merged):
    """Source folders of every code, and the closure groups whose former text goes to the Delta."""
    by = {n["code"]: n for n in tree["nodes"]}
    src = {n["code"]: ([n["canonical_path"]] if n.get("canonical_path") else []) for n in tree["nodes"]}
    for code, paths in merged.items():
        src.setdefault(code, []).extend(sorted(paths))
    moved = {}
    for n in tree["nodes"]:
        c = n["code"]
        if n["level"] != "section" or not c.endswith("-900") or n["origin"] != "canonical-renamed":
            continue
        dest = n.get("former_text_to")
        if not dest:
            former = norm(n["canonical_folder"][len(c) + 1:])
            same = [m["code"] for m in tree["nodes"] if m["code"][:3] == c[:3] and m["code"] != c
                    and norm(m["folder"][len(m["code"]) + 1:]) == former]
            if len(same) > 1:
                raise SystemExit(f"REFUSED: {c}: several nodes carry the former title: {same}")
            dest = same[0] if same else c[:3] + "-980"
        if dest not in by:
            raise SystemExit(f"REFUSED: {c}: the node {dest} that receives the former text is not in the tree")
        moved[c] = dest
        src[dest] = src[c] + src[dest]
        src[c] = []
    return src, moved


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def build_index(root):
    ranges = sorted(d.name for d in root.iterdir() if d.is_dir() and RANGE.match(d.name))
    total = {"chapter": 0, "group": 0, "subdivision": 0}
    stubs = 0
    body = []
    for r in ranges:
        count = {"chapter": 0, "group": 0, "subdivision": 0}
        items = []

        def walk(d, rel, depth):
            nonlocal stubs
            for k in children(d, depth):
                readme = d / k / "README.md"
                text = readme.read_text(encoding="utf-8") if readme.is_file() else ""
                status = status_of(text)
                stubs += status == "stub"
                count[LEVEL[depth + 1]] += 1
                mark = "" if status in ("", "stub") else f" · {status}"
                items.append(f"{'  ' * (depth - 1)}- [`{code_of(k)}`]({rel}/{k}/README.md) {title_of(k)}{mark}")
                walk(d / k, f"{rel}/{k}", depth + 1)

        walk(root / r, r, 1)
        for k in total:
            total[k] += count[k]
        rcode = code_of(r).replace("-", "–")
        summary = ", ".join(f"{v} {k}{'' if v == 1 else 's'}" for k, v in count.items()) if count["chapter"] else "no chapter folder yet"
        body += ["<details>", f"<summary><b><code>{rcode}</code> {title_of(r)}</b> · {summary}</summary>", "",
                 f"[Master range `{rcode}`]({r}/README.md)", ""] + items + ["", "</details>", ""]
    folders = len(ranges) + sum(total.values())
    head = ["# S-ATLAS — Index", "",
            "Every coded folder of this repository, with a link to its README. "
            "[`tools/build_stubs.py`](tools/build_stubs.py) writes this file from the folders: do not edit it by hand.", "",
            f"{folders} coded folders: {len(ranges)} master ranges, {total['chapter']} chapters, {total['group']} groups "
            f"and {total['subdivision']} subdivisions. {stubs} of them are stubs, not yet audited.", "",
            "A short definition of every chapter, group and subdivision, one table per chapter: "
            "[DEFINITIONS.md](DEFINITIONS.md).", "",
            "Up: [S-ATLAS](README.md)", ""]
    return "\n".join(head + body)


def sha256(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def main(argv):
    ap = argparse.ArgumentParser(description="Stub READMEs and the index of the S-ATLAS tree.")
    ap.add_argument("root")
    ap.add_argument("--tree")
    ap.add_argument("--map")
    ap.add_argument("--source")
    ap.add_argument("--ranges", default="", help="comma-separated master ranges, e.g. 000-009 (default: all)")
    ap.add_argument("--check-source", metavar="CLONE", help="a clone of Q-plus-A holding the source commit")
    ap.add_argument("--index", action="store_true", help="write INDEX.md only")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args(argv[1:])
    root = pathlib.Path(a.root).resolve()
    mode = "APPLY" if a.apply else "PLAN"
    print(f"build_stubs {VERSION} · {mode} · root {root}")

    if not a.index:
        if not (a.tree and a.map and a.source):
            ap.error("--tree, --map and --source are required (or --index)")
        if not re.fullmatch(r"[0-9a-f]{40}", a.source):
            ap.error("--source takes the full commit, 40 hexadecimal digits")
        print(f"tree   {a.tree}  sha256 {sha256(a.tree)}")
        print(f"map    {a.map}  sha256 {sha256(a.map)}")
        print(f"source Q-plus-A {a.source}")
        tree = json.loads(pathlib.Path(a.tree).read_text(encoding="utf-8"))
        merged = {}
        with open(a.map, encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                if row["action"] == "merged":
                    merged.setdefault(row["new_code"], set()).add(row["old_path"])
        src, moved = sources(tree, merged)
        by = {n["code"]: n for n in tree["nodes"]}
        rng = {r["code"]: r["folder"] for r in tree["ranges"]}
        want = [r for r in a.ranges.split(",") if r] or sorted(rng)
        unknown = [r for r in want if r not in rng]
        if unknown:
            ap.error(f"unknown master ranges: {', '.join(unknown)}")

        def parts(n):
            chain = []
            x = n
            while x:
                chain.append(x["folder"])
                x = by.get(x["parent"]) if x["parent"] else None
            return [rng[n["range"]]] + chain[::-1]

        if a.check_source:
            out = subprocess.run(["git", "-C", a.check_source, "ls-tree", "-r", "-d", "--name-only", a.source, SOURCE_BAND],
                                 capture_output=True, text=True, check=True).stdout
            have = {p[len(SOURCE_BAND) + 1:] for p in out.splitlines() if p.startswith(SOURCE_BAND + "/")}
            need = sorted({p for r in want for n in tree["nodes"] if n["range"] == r for p in src[n["code"]]})
            missing = [p for p in need if p not in have]
            print(f"source folders checked at {a.source[:7]}: {len(need)}, missing {len(missing)}")
            for p in missing[:20]:
                print(f"     missing {p}")
            if missing:
                return 1

        kids_of = {}
        for n in tree["nodes"]:
            if n["parent"]:
                kids_of.setdefault(n["parent"], []).append(n["folder"])

        totals = {}
        writes = []
        for r in want:
            plan = {"create": [], "update": [], "unchanged": [], "kept": [], "refused": []}
            if not (root / rng[r]).is_dir():
                plan["refused"].append(f"{rng[r]}: the master range folder is missing (rename or create it first)")
                totals[r] = plan
                continue
            nodes = sorted((n for n in tree["nodes"] if n["range"] == r), key=lambda n: parts(n))
            held = set()
            for n in nodes:
                p = parts(n)
                depth = len(p)
                d = root.joinpath(*p)
                rel = "/".join(p)
                if any("/".join(p[:i]) in held for i in range(2, depth)):
                    plan["refused"].append(f"{rel}: a parent folder is refused")
                    held.add(rel)
                    continue
                held.add(rel)
                if not GRAMMAR[TREE_LEVEL[n["level"]]].match(n["folder"]):
                    plan["refused"].append(f"{rel}: the folder name is outside the grammar")
                    continue
                parent_dir = root.joinpath(*p[:-1])
                twins = [c.name for c in parent_dir.iterdir() if c.is_dir() and code_of(c.name) == n["code"] and c.name != n["folder"]] if parent_dir.is_dir() else []
                if twins:
                    plan["refused"].append(f"{rel}: the repository holds {twins[0]} with the same code")
                    continue
                odd = [k for k in kids_of.get(n["code"], []) if depth == 4 or not GRAMMAR[depth + 1].match(k)]
                if odd:
                    plan["refused"].append(f"{rel}: {len(odd)} child folder names outside the grammar, e.g. {odd[0]}")
                    continue
                held.discard(rel)
                kids = sorted(set(kids_of.get(n["code"], [])) | set(children(d, depth)))
                links = {}
                if n["code"] in moved:
                    dest = moved[n["code"]]
                    target = "/".join(parts(by[dest]) + ["README.md"])
                    links[n["code"]] = (dest, posixpath.relpath(target, rel))
                text = render_stub(p, kids, source_paragraph(n["code"], src[n["code"]], links, a.source))
                readme = d / "README.md"
                if not readme.exists():
                    plan["create"].append(rel)
                    writes.append((readme, text))
                elif not is_stub(readme.read_text(encoding="utf-8")):
                    plan["kept"].append(rel)
                elif readme.read_text(encoding="utf-8") != text:
                    plan["update"].append(rel)
                    writes.append((readme, text))
                else:
                    plan["unchanged"].append(rel)
            totals[r] = plan

        for r, plan in totals.items():
            print(f"\n== {r}: create {len(plan['create'])} · update {len(plan['update'])} · unchanged {len(plan['unchanged'])}"
                  f" · kept (written by hand) {len(plan['kept'])} · refused {len(plan['refused'])}")
            for k in ("create", "update", "kept", "refused"):
                for line in plan[k][:300 if k != "refused" else 10]:
                    print(f"   {k:8s} {line}")
                if k == "refused" and len(plan[k]) > 10:
                    print(f"   refused  … {len(plan[k]) - 10} more")
        moves = sorted((c, d) for c, d in moved.items() if by[c]["range"] in want)
        if moves:
            print(f"\nclosure groups whose former text goes elsewhere: {len(moves)}, "
                  f"{sum(1 for _, d in moves if d.endswith('-980'))} to the Delta")
            for c, d in moves:
                print(f"   {c} -> {d}  {by[c]['canonical_folder']}")
        refused = sum(len(plan["refused"]) for plan in totals.values())
        if refused:
            print(f"\nREFUSED: the plan refuses {refused} node(s); nothing is written")
            return 1
        if a.apply:
            for readme, text in writes:
                readme.parent.mkdir(parents=True, exist_ok=True)
                readme.write_text(text, encoding="utf-8")
            print(f"\nwritten {len(writes)} README files")

    index = root / INDEX
    if a.apply:
        new = build_index(root)
        old = index.read_text(encoding="utf-8") if index.exists() else None
        if new != old:
            index.write_text(new, encoding="utf-8")
        print(f"{INDEX}: {'unchanged' if new == old else 'written'}")
    else:
        print(f"{INDEX}: written from the folders after the stubs (with --apply)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
