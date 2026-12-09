#!/usr/bin/env python3
# Generated 2026-12-09 - Claude Opus 5.5 - checks a README against the README model PRP-002 and the rules of AGENTS.md
"""Checks READMEs against the README model. It writes nothing.

    python3 -B tools/check_readme.py PATH [PATH ...]    # check these files fully
    python3 -B tools/check_readme.py --all ROOT         # every README.md of the repository, and the worked examples

Checks on a README that declares a role (a draft or a reviewed README), and on every worked example
  C1  front matter: the fields of the model; a known level, role and status; a profile only for a home or a
      template, from the eight profiles; agnostic: true; version x.y.z; a real date YYYY-MM-DD; document ID from
      the code; a closure is the group NNN-900 of a chapter; a subdivision is never an index
  C2  the title line and the header line agree with the front matter
  C3  the level-2 sections of the role, in order: the common core for a home, a template or a closure, with
      section 4 named after the primary profile, Record or Closure, and a subsection for each secondary profile
      of a home; scope, children, children by moment and change log for an index. A pointer is free.
  C4  the lifecycle section of a home, a template or a closure holds its table: the header of the model, a
      separator, then rows whose stage cells name stages LC-A to LC-N; no TRL and no stage numbers such as LC01
      anywhere, code spans included
  C5  no placeholder outside code spans, no Title in the title, no question in italics of a template, no other
      question in italics and no whole line in italics: AGENTS.md step 7 deletes each once it is answered
Check on every README.md
  C6  every comment that looks like a marker is the begin marker, the end marker or the note that
      studies/stost/stost_check.py writes. A comment looks like a marker when it names SToST in any letter case,
      when its first word is one edit away from SToST, or when it carries node=, register= or views=
Limit: an edited question or instruction of a template that is neither a question nor a whole line goes unseen.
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
STAR = re.compile(r"(?<!\*)\*([^*\n]+)\*(?!\*)")  # the italics of draft_readme.prompts()
UNDERSCORE = re.compile(r"(?<![_\w])_([^_\n]+)_(?![_\w])")
WHOLE_ITALIC = re.compile(r"\*(?!\*)[^*\n]+\*|_(?!_)[^_\n]+_")
MARKER_KEYS = re.compile(r"\b(?:node|register|views)=")


_MARKERS = []


def stost_markers():
    """Begin pattern, end line and note line of studies/stost/stost_check.py, loaded when first needed (it needs PyYAML)."""
    if not _MARKERS:
        spec = importlib.util.spec_from_file_location("stost_check", ROOT / "studies/stost/stost_check.py")
        st = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(st)
        _MARKERS.extend([st.README_BEGIN, st.README_END, st.README_NOTE])
    return _MARKERS


PROMPTS = draft_readme.prompts()
SECTION4 = {k.replace("-", " "): label for k, (label, _, _) in draft_readme.PROFILES.items()}


def front(text):
    """Front matter as a mapping of raw values, or None."""
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    pairs = (line.split(":", 1) for line in m.group(1).split("\n") if ":" in line and not line.startswith(" "))
    return {k.strip(): v.strip() for k, v in pairs}


def unquote(value):
    return value[1:-1] if len(value) >= 2 and value[0] == value[-1] == '"' else value


def near(word, target="stost"):
    """True when WORD is TARGET or one edit away: a letter inserted, deleted or changed, or two neighbours swapped."""
    if word == target:
        return True
    if len(word) == len(target):
        diff = [i for i, (a, b) in enumerate(zip(word, target)) if a != b]
        return len(diff) == 1 or (len(diff) == 2 and diff[1] == diff[0] + 1 and word[diff[0]] == target[diff[1]]
                                  and word[diff[1]] == target[diff[0]])
    if abs(len(word) - len(target)) != 1:
        return False
    short, longer = sorted((word, target), key=len)
    return any(longer[:i] + longer[i + 1:] == short for i in range(len(longer)))


def marker_like(line):
    """A comment of LINE names SToST in any letter case, starts one edit away from it, or carries a marker's keys."""
    for m in re.finditer(r"<!--(.*?)(?:-->|$)", line):
        inner = m.group(1)
        first = re.match(r"\s*([A-Za-z][A-Za-z_-]*)", inner)
        if "stost" in inner.casefold() or MARKER_KEYS.search(inner) or (
                first and near(re.sub(r"[^a-z]", "", first.group(1).casefold()))):
            return True
    return False


def check_markers(lines):
    """C6: a comment that looks like a marker is the begin marker, the end marker or the note."""
    out = []
    for n, line in enumerate(lines, 1):
        if "<!--" in line and marker_like(line):
            body = line[:-1] if line.endswith("\r") else line
            begin, end, note = stost_markers()
            if not (begin.fullmatch(body) or body in (end, note)):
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
    if not draft_readme.valid_date(unquote(fm.get("date", ""))):
        out.append("C1 date must be a real date written YYYY-MM-DD")
    if role == "closure" and (level != "group" or not re.fullmatch(r"\d{3}-900", code)):
        out.append("C1 the closure role belongs to the group NNN-900 of a chapter")
    if role == "index" and level == "subdivision":
        out.append("C1 a subdivision has no children, so it cannot be an index")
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
    elif title.split(" — ", 1)[1].strip() == "Title":
        out.append("C5 placeholder Title left in the title")
    body = text.split("\n---\n", 1)[1].split("\n") if "\n---\n" in text else []
    content = [line for line in body if line.strip()]
    if not content or content[0] != f"# {title}":
        out.append(f"C2 the first line after the front matter must be '# {title}'")
    want = f" · **Role:** {role}" + (f" · **Profile:** {', '.join(profiles)}" if profiles else "") + f" · **Status:** {status}"
    if len(content) < 2 or not content[1].startswith(f"**{level.capitalize()}**") or not content[1].endswith(want):
        out.append(f"C2 the header line must start with '**{level.capitalize()}**' and end with '{want.strip()}'")
    heads = [line[3:] for line in lines if line.startswith("## ")]
    out += check_sections(role, heads, profiles, lines)
    if role in ("home", "template", "closure"):
        out += check_lifecycle(lines, required=True)
    else:
        out += check_lifecycle(lines)
    for n, line in enumerate(lines, 1):
        if re.search(r"\bTRL\b|\bLC-?0?\d{1,2}\b", line):
            out.append(f"C4 line {n}: TRL or a stage number; stages are LC-A to LC-N")
        bare = CODE_SPAN.sub("", line)  # a code span may name a placeholder: 000-090 explains them
        if not line.startswith("<!--") or "stost" in line.casefold():
            m = PLACEHOLDER.search(bare)
            if m:
                out.append(f"C5 line {n}: placeholder {m.group(0)} left")
        out += check_italics(n, line)
    return out


def check_italics(n, line):
    """C5 on one line: italics are read as draft_readme.prompts() reads them, code spans kept, bold removed."""
    out = []
    plain = re.sub(r"\*\*[^*\n]+\*\*", "", line)
    for seg in [m.strip() for m in STAR.findall(plain) + UNDERSCORE.findall(plain)]:
        if seg in PROMPTS:
            out.append(f"C5 line {n}: question of the template left: {seg[:70]}")
        elif seg.endswith("?"):
            out.append(f"C5 line {n}: a question in italics is left: {seg[:70]}")
    if not out and WHOLE_ITALIC.fullmatch(line.strip()):
        out.append(f"C5 line {n}: a line in italics is left; answer it, then delete it: {line.strip()[:70]}")
    return out


def check_sections(role, heads, profiles, lines):
    """C3: the level-2 sections of the role in order, and section 4 named after the role or the primary profile."""
    out = []
    if role in ("home", "template", "closure"):
        ok = len(heads) == len(CORE) and all(h.startswith(c) if c == "4. " else (h == c or h.startswith(c + ":"))
                                             for h, c in zip(heads, CORE))
        if not ok:
            return ["C3 the level-2 sections must be, in order: " + " · ".join(c.strip() for c in CORE)]
        want = {"template": "Record", "closure": "Closure"}.get(role) or (SECTION4.get(profiles[0]) if profiles else None)
        if want and heads[3] != f"4. {want}":
            out.append(f"C3 section 4 must read '4. {want}'")
        if role == "home":
            for p in profiles[1:]:
                if p in SECTION4 and f"### {SECTION4[p]}, secondary profile" not in lines:
                    out.append(f"C3 the secondary profile {p} needs the subsection '### {SECTION4[p]}, secondary profile'")
    elif role == "index":
        want = ["1. Scope", "2. Children", "3. Children by moment", "Change log"]
        if heads != want:
            out.append("C3 the level-2 sections of an index must be, in order: " + " · ".join(want))
    return out


def check_lifecycle(lines, required=False):
    """C4 on the section Lifecycle and information needs, whatever its number: each table in it has the header of
    the model, then a separator, then rows whose first cell names stages LC-A to LC-N. REQUIRED: a table must be there."""
    out, inside, found, tables, row = [], False, False, 0, 0
    for n, line in enumerate(lines, 1):
        if line.startswith("## "):
            inside = "Lifecycle and information needs" in line
            found, row = found or inside, 0
            continue
        if not inside:
            continue
        if not line.startswith("|"):
            row = 0
            continue
        row += 1
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if row == 1:
            tables += 1
            if line.strip() != LIFECYCLE:
                out.append(f"C4 line {n}: the lifecycle table header must be {LIFECYCLE}")
        elif row == 2:
            if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                out.append(f"C4 line {n}: the second line of the lifecycle table must be its separator")
        elif not STAGE_CELL.fullmatch(re.sub(r"[`\s]", "", cells[0])):
            out.append(f"C4 line {n}: the stage cell {cells[0]!r} must name stages LC-A to LC-N")
    if required and found and not tables:
        out.append("C4 the section Lifecycle and information needs has no table")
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
    if not a.all and not a.paths:
        p.error("give one or more paths, or --all ROOT")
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
