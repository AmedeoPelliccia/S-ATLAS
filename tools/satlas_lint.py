#!/usr/bin/env python3
# Generated 2026-12-07 - Claude Opus 5.5 - checks of the S-ATLAS tree: grammar L2x10, one README per coded folder, identity, links, agnosticism
"""Checks the S-ATLAS repository. It writes nothing.

    python3 -B tools/satlas_lint.py .                     # every check
    python3 -B tools/satlas_lint.py . --deny FILE         # also refuse the words of FILE, one per line (for example programme identifiers)

Checks
  T1  coded folders follow the grammar: range NNN-NN9, chapter NNN, group NNN-S00, subdivision NNN-SD0 nested in its group
  T2  a coded folder holds exactly one file, README.md
  T3  the front matter of a group or a subdivision carries its own code, document id and level, and agnostic: true
  T4  every relative link of every Markdown file resolves
  T5  no retired name (G-ATLAS) and no denied word
Exit status 0 when every check passes.
"""
import os
import pathlib
import re
import sys

TITLE = r"[A-Za-z0-9][A-Za-z0-9-]*"
RANGE = re.compile(rf"^(\d{{2}})0-(\d{{2}})9_{TITLE}$")
CHAPTER = re.compile(rf"^(\d{{3}})_{TITLE}$")
GROUP = re.compile(rf"^(\d{{3}})-(\d)00_{TITLE}$")
SUB = re.compile(rf"^(\d{{3}})-(\d)([1-9])0_{TITLE}$")
SUPPORT = {"tools", "studies", "audits", ".github", ".git"}
LINK = re.compile(r"\]\((?!https?:|mailto:|#)([^)\s]+)\)")
RETIRED = re.compile(r"(?i)g-?atlas")


def front(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return dict(l.split(":", 1) for l in m.group(1).split("\n") if ":" in l and not l.startswith(" ")) if m else {}


def main(argv):
    root = pathlib.Path(argv[1]).resolve()
    deny = []
    if "--deny" in argv:
        deny = [w.strip() for w in pathlib.Path(argv[argv.index("--deny") + 1]).read_text(encoding="utf-8").splitlines() if w.strip()]
    bad = {k: [] for k in ("T1", "T2", "T3", "T4", "T5")}
    coded = 0
    for d in sorted(p for p in root.rglob("*") if p.is_dir()):
        rel = d.relative_to(root)
        if rel.parts[0] in SUPPORT:
            continue
        depth, name, parent = len(rel.parts), d.name, d.parent.name
        if depth == 1:
            m = RANGE.match(name)
            ok = bool(m) and m.group(1) == m.group(2)
        elif depth == 2:
            m, r = CHAPTER.match(name), RANGE.match(parent)
            ok = bool(m and r) and m.group(1)[:2] == r.group(1)
        elif depth == 3:
            m, c = GROUP.match(name), CHAPTER.match(parent)
            ok = bool(m and c) and m.group(1) == c.group(1)
        elif depth == 4:
            m, g = SUB.match(name), GROUP.match(parent)
            ok = bool(m and g) and m.group(1, 2) == g.group(1, 2)
        else:
            ok = False
        if not ok:
            bad["T1"].append(str(rel))
            continue
        coded += 1
        files = sorted(f.name for f in d.iterdir() if f.is_file())
        if files != ["README.md"]:
            bad["T2"].append(f"{rel}: {files}")
            continue
        if depth >= 3:
            code, level = name.split("_", 1)[0], "group" if depth == 3 else "subdivision"
            f = front((d / "README.md").read_text(encoding="utf-8"))
            want = {"code": code, "document_id": f"S-ATLAS-{code}", "level": level, "agnostic": "true"}
            wrong = [k for k, v in want.items() if f.get(k, "").strip().strip('"') != v]
            if wrong:
                bad["T3"].append(f"{rel}: {', '.join(wrong)}")
    for md in sorted(root.rglob("*.md")):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8")
        for raw in LINK.findall(text):
            target = raw.split("#")[0]
            if target and not (md.parent / target).exists():
                bad["T4"].append(f"{md.relative_to(root)} -> {raw}")
        if md.relative_to(root).parts[0] not in ("audits", "studies"):        # audits and studies may quote what they correct
            for m in RETIRED.finditer(text):
                bad["T5"].append(f"{md.relative_to(root)}: {m.group(0)}")
            for w in deny:
                if re.search(rf"\b{re.escape(w)}\b", text):
                    bad["T5"].append(f"{md.relative_to(root)}: {w}")
    names = {"T1": "grammar of coded folders", "T2": "one README per coded folder", "T3": "identity in the front matter",
             "T4": "relative links resolve", "T5": "no retired or denied word"}
    for k, v in bad.items():
        print(f"{'PASS' if not v else 'FAIL'} {k} {names[k]}" + (f": {len(v)}" if v else ""))
        for line in v[:20]:
            print(f"     {line}")
    print(f"{coded} coded folders checked")
    return 1 if any(bad.values()) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
