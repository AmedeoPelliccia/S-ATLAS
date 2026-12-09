#!/usr/bin/env python3
# Generated 2026-12-09 - Claude Opus 5.5 - checks a README against the README model PRP-002 and the rules of AGENTS.md
"""Checks READMEs against the README model. It writes nothing.

    python3 -B tools/check_readme.py PATH [PATH ...]    # check these files fully
    python3 -B tools/check_readme.py --all ROOT         # every README.md of the repository, and the worked examples

Checks on a README that declares a role (a draft or a reviewed README), and on every worked example
  C1  front matter: the fields of the model; a known level, role and status; a profile only for a home or a
      template, from the eight profiles; agnostic: true; version x.y.z; date YYYY-MM-DD; document ID from the code
  C2  the title line and the header line agree with the front matter
  C3  a home, a template or a closure has the sections of the common core, in order
  C4  lifecycle rows name stages LC-A to LC-N only; no TRL and no stage numbers LC01-LC14 anywhere
  C5  no placeholder and no question in italics of a template is left
Check on every README.md
  C6  every SToST comment is a valid begin or end marker (studies/stost/stost_check.py)
Exit status 0 when every file passes.
"""
import argparse
import importlib.util
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import draft_readme  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXAMPLES = "studies/stost/templates/examples"
PROFILE_NAMES = {k.replace("-", " ") for k in draft_readme.PROFILES}
STATUSES = ("draft", "reviewed")
CORE = ("1. Scope", "2. Boundaries", "3. Relations", "4. ", "5. Programme data", "6. Sustainability",
        "7. Lifecycle and information needs", "8. Children", "Evidence and references", "Change log")
LIFECYCLE = "| Stage | Reader or owner | Decision or activity | Information or evidence | Home |"
STAGE_CELL = re.compile(r"LC-[A-N](?:(?:–|,|and|to)LC-[A-N])*")
PLACEHOLDER = re.compile(r"\b(?:CODE|PROFILE|REGISTER-PATH|VIEWS-PATH|NNN)\b|YYYY-MM-DD")
CODE_SPAN = re.compile(r"`[^`\n]*`")


def stost_markers():
    spec = importlib.util.spec_from_file_location("stost_check", ROOT / "studies/stost/stost_check.py")
    st = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(st)
    return st.README_BEGIN, st.README_END


BEGIN, END = stost_markers()
PROMPTS = draft_readme.prompts()


def front(text):
    """Front matter as a mapping of raw values, or None."""
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    pairs = (line.split(":", 1) for line in m.group(1).split("\n") if ":" in line and not line.startswith(" "))
    return {k.strip(): v.strip() for k, v in pairs}


def unquote(value):
    return value[1:-1] if len(value) >= 2 and value[0] == value[-1] == '"' else value


def check_markers(lines):
    out = []
    for n, line in enumerate(lines, 1):
        if "<!--" in line and "SToST" in line:
            body = line[:-1] if line.endswith("\r") else line
            if not (BEGIN.fullmatch(body) or body == END):
                out.append(f"C6 line {n}: a SToST comment that is not a valid marker: {body.strip()[:80]}")
    return out


def check(text, full=True):
    """Problems of one README text."""
    lines = text.split("\n")
    out = check_markers(lines)
    if not full:
        return out
    fm = front(text)
    if fm is None:
        return out + ["C1 no front matter"]
    need = ["document_id", "title", "code", "level", "role", "agnostic", "status", "version", "date"]
    out += [f"C1 missing field {k}" for k in need if k not in fm]
    role, level, status = fm.get("role", ""), unquote(fm.get("level", "")), unquote(fm.get("status", ""))
    code = unquote(fm.get("code", ""))
    if role not in draft_readme.ROLES:
        out.append(f"C1 role {role!r} is none of {', '.join(draft_readme.ROLES)}")
    if level not in draft_readme.LEVELS:
        out.append(f"C1 level {level!r} is none of {', '.join(draft_readme.LEVELS)}")
    if status not in STATUSES:
        out.append(f"C1 status {status!r} is none of {', '.join(STATUSES)}")
    if unquote(fm.get("agnostic", "")) != "true":
        out.append("C1 agnostic must be true")
    if not re.fullmatch(r"\d+\.\d+\.\d+", unquote(fm.get("version", ""))):
        out.append("C1 version must read x.y.z")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", unquote(fm.get("date", ""))):
        out.append("C1 date must read YYYY-MM-DD")
    if "document_id" in fm and unquote(fm["document_id"]) != f"S-ATLAS-{code}":
        out.append(f"C1 document_id must be S-ATLAS-{code}")
    profiles = []
    if "profile" in fm:
        m = re.fullmatch(r"\[(.*)\]", fm["profile"])
        profiles = [p.strip() for p in m.group(1).split(",")] if m else []
        if not m or not profiles or any(p not in PROFILE_NAMES for p in profiles) or len(set(profiles)) != len(profiles):
            out.append(f"C1 profile must be a list of distinct profiles: {', '.join(sorted(PROFILE_NAMES))}")
    if role in ("home", "template") and "profile" not in fm:
        out.append(f"C1 a {role} needs a profile")
    if role not in ("home", "template") and "profile" in fm:
        out.append(f"C1 a README with role {role} has no profile")
    title = unquote(fm.get("title", ""))
    if not title.startswith(f"{code} — "):
        out.append(f"C2 the title must start with '{code} — '")
    body = text.split("\n---\n", 1)[1].split("\n") if "\n---\n" in text else []
    content = [line for line in body if line.strip()]
    if not content or content[0] != f"# {title}":
        out.append(f"C2 the first line after the front matter must be '# {title}'")
    want = f" · **Role:** {role}" + (f" · **Profile:** {', '.join(profiles)}" if profiles else "") + f" · **Status:** {status}"
    if len(content) < 2 or not content[1].startswith(f"**{level.capitalize()}**") or not content[1].endswith(want):
        out.append(f"C2 the header line must start with '**{level.capitalize()}**' and end with '{want.strip()}'")
    heads = [line[3:] for line in lines if line.startswith("## ")]
    if role in ("home", "template", "closure"):
        ok = len(heads) == len(CORE) and all(h.startswith(c) if c == "4. " else (h == c or h.startswith(c + ":"))
                                             for h, c in zip(heads, CORE))
        if not ok:
            out.append("C3 the level-2 sections must be, in order: " + " · ".join(c.strip() for c in CORE))
    out += check_lifecycle(lines)
    for n, line in enumerate(lines, 1):
        bare = CODE_SPAN.sub("", line)
        if re.search(r"\bTRL\b|\bLC-?0?\d{1,2}\b", bare):
            out.append(f"C4 line {n}: TRL or a stage number; stages are LC-A to LC-N")
        if not line.startswith("<!--") or "SToST" in line:
            m = PLACEHOLDER.search(bare)
            if m:
                out.append(f"C5 line {n}: placeholder {m.group(0)} left")
        plain = re.sub(r"\*\*[^*\n]+\*\*", "", bare)
        for seg in re.findall(r"(?<!\*)\*([^*\n]+)\*(?!\*)", plain):
            if seg.strip() in PROMPTS:
                out.append(f"C5 line {n}: question of the template left: {seg.strip()[:70]}")
    return out


def check_lifecycle(lines):
    """C4 on the table of the section Lifecycle and information needs, whatever its number."""
    out, inside, table = [], False, False
    for n, line in enumerate(lines, 1):
        if line.startswith("## "):
            inside = "Lifecycle and information needs" in line
            table = False
            continue
        if not inside or not line.startswith("|"):
            continue
        if not table:
            table = True
            if line.strip() != LIFECYCLE:
                out.append(f"C4 line {n}: the lifecycle table header must be {LIFECYCLE}")
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if set(cells[0]) <= {"-", ":"}:
            continue
        if not STAGE_CELL.fullmatch(re.sub(r"[`\s]", "", cells[0])):
            out.append(f"C4 line {n}: the stage cell {cells[0]!r} must name stages LC-A to LC-N")
    return out


def check_tree(root):
    """C6 on every README.md; C1 to C5 on each README that declares a role, and on the worked examples."""
    out = []
    for path in sorted(root.rglob("README.md")):
        rel = path.relative_to(root)
        if ".git" in rel.parts:
            continue
        text = path.read_text(encoding="utf-8")
        fm = front(text) or {}
        out += [f"{rel.as_posix()}: {p}" for p in check(text, full="role" in fm)]
    for path in sorted((root / EXAMPLES).glob("*.md")):
        out += [f"{path.relative_to(root).as_posix()}: {p}" for p in check(path.read_text(encoding="utf-8"))]
    return out


def main(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("paths", nargs="*", type=pathlib.Path)
    p.add_argument("--all", type=pathlib.Path, metavar="ROOT")
    a = p.parse_args(argv)
    if a.all:
        problems = check_tree(a.all.resolve())
    else:
        problems = [f"{path}: {x}" for path in a.paths for x in check(path.read_text(encoding="utf-8"))]
    for line in problems:
        print(line)
    print(f"{'FAIL' if problems else 'PASS'} {len(problems)} problem{'' if len(problems) == 1 else 's'}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
