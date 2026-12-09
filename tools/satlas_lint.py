#!/usr/bin/env python3
# Generated 2026-12-07 - Claude Opus 5.5 - checks of the S-ATLAS tree: grammar L2x10, one README per coded folder, identity, links, agnosticism
"""Checks the S-ATLAS repository. It writes nothing.

    python3 -B tools/satlas_lint.py .                     # every check
    python3 -B tools/satlas_lint.py . --deny FILE         # also refuse the words of FILE, one per line (for example programme identifiers)

Checks
  T1  coded folders follow the grammar: range NNN-NN9, chapter NNN, group NNN-S00, subdivision NNN-SD0 nested in its group
  T2  a coded folder holds exactly one file, README.md
  T3  the front matter of a group or a subdivision carries its own code, document id and level, and agnostic: true;
      any front matter of a coded folder gives its own code, and a code made only of digits in double quotes
      (a YAML 1.1 reader takes 001 or 010 written bare for the integers 1 and 8)
  T4  every relative link of every Markdown file resolves
  T5  no retired name (G-ATLAS) and no denied word
  T6  every stub README equals the stub that tools/build_stubs.py writes from the folders, with its own source line
  T7  INDEX.md equals the index that tools/build_stubs.py writes from the folders
  T8  a children table of a README written by hand lists every child folder, with the title of the folder,
      and a row that links points at the folder of its own code
  T9  every README block between SToST markers equals what studies/stost/stost_check.py --project-apply writes
      from the register it names, and the views it links to are current (added 2026-12-09); every register of the
      repository (a .yaml file opening with format: and holding a binding:) is checked, so a block that its binding
      lists in readme_blocks cannot go missing; marker paths are written from the root; register names are unique
  T10 a README that declares a role, and every worked example, meets the README model (tools/check_readme.py): front
      matter, title and header lines, sections in order, stages LC-A to LC-N, no placeholder or question of a template
      left; every SToST comment of a README is a valid marker; the templates in studies/stost/templates equal what
      tools/draft_readme.py writes (added 2026-12-09)
  T11 DEFINITIONS.md equals what tools/build_definitions.py writes from the folders, from the SToST registers and
      from the definitions it holds;
      no definition holds TRL, a stage number or a placeholder; each chapter with a definition has its source row,
      with a state, a date and its sources (added 2026-12-09)
Exit status 0 when every check passes.
"""
import os
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_stubs  # noqa: E402

HEADS = {"Range", "Chapter", "Group", "Subdivision"}


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def children_tables(text):
    """Rows (code, title, link or None) of every table whose header reads Range, Chapter, Group or Subdivision,
    then Title or Name."""
    lines = text.split("\n")
    for i, line in enumerate(lines[:-1]):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|") or len(cells) < 2 or cells[0] not in HEADS or cells[1] not in ("Title", "Name"):
            continue
        rows = []
        for row in lines[i + 2:]:
            if not row.startswith("|"):
                break
            c = [x.strip() for x in row.strip().strip("|").split("|")]
            m = re.search(r"`(\d{3}(?:[-–]\d{3})?)`", c[0])
            link = re.search(r"\]\(([^)\s]+)\)", c[0])
            if m and len(c) > 1:
                rows.append((m.group(1).replace("–", "-"), c[1], link.group(1) if link else None))
        yield rows

TITLE = r"[A-Za-z0-9][A-Za-z0-9-]*"
RANGE = re.compile(rf"^(\d{{2}})0-(\d{{2}})9_{TITLE}$")
CHAPTER = re.compile(rf"^(\d{{3}})_{TITLE}$")
GROUP = re.compile(rf"^(\d{{3}})-(\d)00_{TITLE}$")
SUB = re.compile(rf"^(\d{{3}})-(\d)([1-9])0_{TITLE}$")
SUPPORT = {"tools", "studies", "audits", ".github", ".git"}
LINK = re.compile(r"\]\(<?(?!https?:|mailto:|#)([^)\s<>]+)>?\)")   # also the form ](<target>) of CommonMark
RETIRED = re.compile(r"(?i)g-?atlas")


def front(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return dict(l.split(":", 1) for l in m.group(1).split("\n") if ":" in l and not l.startswith(" ")) if m else {}


STOST = "studies/stost/stost_check.py"


def stost_registers(root):
    """Repository paths of the SToST registers: .yaml files whose first line opens with format: and with a binding:."""
    found = []
    for p in sorted(root.rglob("*.yaml")):
        if ".git" in p.relative_to(root).parts:
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        if text.startswith("format:") and re.search(r"(?m)^binding:", text):
            found.append(p.relative_to(root).as_posix())
    return found


def stost_blocks(root):
    """T9: README blocks between SToST markers equal their generated form, and every block a register requires exists.
    Loads the checker when the repository holds a register or a README opts in."""
    registers = stost_registers(root)
    marked = any("<!-- SToST:" in p.read_text(encoding="utf-8") for p in root.rglob("README.md")
                 if ".git" not in p.relative_to(root).parts)
    if not registers and not marked:
        return []
    if not (root / STOST).is_file():
        return [f"{STOST} is missing"]
    import importlib.util
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("stost_check", root / STOST)
    st = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(st)
    out = []
    names = [pathlib.PurePosixPath(r).name for r in registers]
    out += [f"register file name {n} is used twice; a view names its register by file name"
            for n in sorted({n for n in names if names.count(n) > 1})]
    try:
        named = {register for _, _, register, _ in st.find_blocks(root)}
    except st.RegisterError as exc:
        return out + [str(exc)]
    for register in sorted(set(registers) | named):
        if not (root / register).is_file():
            out.append(f"{register}: the register named by a README is missing")
            continue
        try:
            problems, changes = st.project(root / register, root)
        except (OSError, UnicodeError, st.yaml.YAMLError, st.RegisterError) as exc:
            out.append(f"{register}: {exc}")
            continue
        out += problems
        out += [f"{c[0].relative_to(root).as_posix()}: block differs; run {STOST} {register} --project-apply ."
                for c in changes]
    return out


def readme_model(root):
    """T10: the README model, the SToST comments of every README and the generated templates."""
    import check_readme  # noqa: E402  (tools/, on the path above)
    import draft_readme  # noqa: E402
    return check_readme.check_tree(root) + draft_readme.stale_templates(root)


def definitions(root):
    """T11: DEFINITIONS.md, its generated breakdown and the rules of its definitions."""
    import build_definitions  # noqa: E402  (tools/, on the path above)
    return build_definitions.problems(root)


def main(argv):
    root = pathlib.Path(argv[1]).resolve()
    deny = []
    if "--deny" in argv:
        deny = [w.strip() for w in pathlib.Path(argv[argv.index("--deny") + 1]).read_text(encoding="utf-8").splitlines() if w.strip()]
    bad = {k: [] for k in ("T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8", "T9", "T10", "T11")}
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
        text = (d / "README.md").read_text(encoding="utf-8")
        f = front(text)
        code = name.split("_", 1)[0]
        if depth >= 3:
            level = "group" if depth == 3 else "subdivision"
            want = {"code": code, "document_id": f"S-ATLAS-{code}", "level": level, "agnostic": "true"}
            wrong = [k for k, v in want.items() if f.get(k, "").strip().strip('"') != v]
            if wrong:
                bad["T3"].append(f"{rel}: {', '.join(wrong)}")
        if "code" in f:
            raw = f["code"].strip()
            if raw.strip('"') != code:
                bad["T3"].append(f"{rel}: code {raw} is not the code of the folder")
            elif code.isdigit() and raw != f'"{code}"':
                bad["T3"].append(f"{rel}: code {raw} must be written in double quotes")
        if depth >= 2 and build_stubs.is_stub(text):
            source = next((l for l in text.split("\n") if l.startswith("**Source")), None)
            if source is None or text != build_stubs.render_stub(rel.parts, build_stubs.children(d, depth), source):
                bad["T6"].append(str(rel))
    index = root / build_stubs.INDEX
    if not index.is_file() or index.read_text(encoding="utf-8") != build_stubs.build_index(root):
        bad["T7"].append(f"{build_stubs.INDEX}: run tools/build_stubs.py . --index --apply")
    for d in [root] + sorted(p for p in root.rglob("*") if p.is_dir()):
        rel = d.relative_to(root)
        depth = len(rel.parts)
        if depth > 3 or (depth and rel.parts[0] in SUPPORT) or not (d / "README.md").is_file():
            continue
        text = (d / "README.md").read_text(encoding="utf-8")
        if build_stubs.is_stub(text) or (depth and not build_stubs.GRAMMAR[depth].match(d.name)):
            continue
        kids = {build_stubs.code_of(k): build_stubs.title_of(k) for k in build_stubs.children(d, depth)}
        folders = {build_stubs.code_of(k): k for k in build_stubs.children(d, depth)}
        for rows in children_tables(text):
            listed = {code: title for code, title, _ in rows}
            for code, title, link in rows:
                if code in kids and norm(title) != norm(kids[code]):
                    bad["T8"].append(f"{rel or 'README'}: {code} reads '{title}', the folder reads '{kids[code]}'")
                if code in folders and link and os.path.normpath(link.split("#")[0]) not in (folders[code], f"{folders[code]}/README.md"):
                    bad["T8"].append(f"{rel or 'README'}: {code} links {link}, its folder is {folders[code]}")
            for code in sorted(set(kids) - set(listed)):
                bad["T8"].append(f"{rel or 'README'}: child folder {code} is not listed")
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
             "T4": "relative links resolve", "T5": "no retired or denied word", "T6": "stubs match the folders",
             "T7": "the index matches the folders", "T8": "children tables match the folders",
             "T9": "generated SToST blocks match their register",
             "T10": "READMEs with a role meet the README model",
             "T11": "DEFINITIONS.md matches the folders and its rules"}
    bad["T9"] = stost_blocks(root)
    bad["T10"] = readme_model(root)
    bad["T11"] = definitions(root)
    for k, v in bad.items():
        print(f"{'PASS' if not v else 'FAIL'} {k} {names[k]}" + (f": {len(v)}" if v else ""))
        for line in v[:20]:
            print(f"     {line}")
    print(f"{coded} coded folders checked")
    return 1 if any(bad.values()) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
