#!/usr/bin/env python3
# Generated 2026-12-09 - Claude Opus 5.5 - DEFINITIONS.md: the breakdown of S-ATLAS with one short definition per node
# Revised 2026-12-09 - Claude Opus 5.5 - two columns generated from the SToST registers, at the request of the authority
# Revised 2026-12-09 - Claude Opus 5.5 - section 5, Routes, approved by the authority with the kind rule (SATLAS-RES-000-001)
# Revised 2026-12-09 - Claude Opus 5.5 - section 6, Lifecycle stages, at the request of the authority
# Revised 2026-12-10 - Claude Opus 5.5 - section 6.1, the stages to examine first of PRP-002 v0.4.0 (decision D8)
"""Writes DEFINITIONS.md, the breakdown of S-ATLAS with one short definition for each chapter, group and subdivision,
laid out like the tables of S1000D Issue 7, Chap 8.2.5, with two more columns from the SToST registers. It writes
only with --apply.

    python3 -B tools/build_definitions.py ROOT                          # plan: say whether the file would change
    python3 -B tools/build_definitions.py ROOT --apply [--date DATE]    # write DEFINITIONS.md

Codes, titles, levels and order come from the coded folders, read as tools/build_stubs.py reads them. The columns
"Key stages and decisions" and "Reference sources · SToST" come from the SToST registers of the repository, found as
lint T9 finds them and read with studies/stost/stost_check.py: the references recorded at the node itself, direct or
inherited and reviewed, never the candidates a node only receives; then the routes of section 5. Section 6, the
lifecycle stages, comes from the constant LIFECYCLE of this script. The file keeps what
only a person writes: the version, date and status of its front matter, every definition, the rows of its table of
sources, its routes and the rows of its change log. Everything else is generated. A definition, a source row or a
route whose code is not a folder of the tree stops the run: it is never dropped. --date is the date of a file written for the first time.
"""
import argparse
from collections import defaultdict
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
SECTION_ROUTES = "5. Routes"
SECTION_STAGES = "6. Lifecycle stages"
SECTION_LOG = "Change log"
HEAD_TOP = "| Master range | Chapter | Title |"
HEAD_DEFS = ("| Chapter | Group | Subdivision | Title | Definition | Key stages and decisions | "
             "Reference sources · SToST |")
HEAD_DEFS_V02 = "| Chapter | Group | Subdivision | Title | Definition |"  # version 0.2.0 of the file, read once
HEAD_SOURCES = "| Chapter | State | Drafted | Sources |"
HEAD_ROUTES = "| Code | Kind | Stage | Decision | Route |"
KINDS = ("index", "pointer", "rule", "closure", "programme")
HEAD_STAGES = "| Stage | Name | Moment | Deliverable scope |"
# The LC-letter stages: codes and names of AGENTS.md section 3, from the lifecycle model of Q-plus-A at 4da4efd
# (02_LIFECYCLE_MODEL/README.md section 3); moments of PRP-002 section 8.2; the deliverable scope of the lifecycle
# model, condensed. A change here is a change of the glossary in DEFINITIONS.md, section 6.
LIFECYCLE = (
    ("LC-A", "Conceptual Design", "Definition",
     "First concept and first geometry, early proportions and feasibility, the initial requirements baseline and the "
     "initial watch list of upgrades."),
    ("LC-B", "Preliminary Design", "Definition",
     "Main geometry, sizing of the architecture, preliminary interfaces, the major configuration decisions, and the "
     "first logic of upgrade compatibility across controlled interfaces."),
    ("LC-C", "Detailed Design", "Definition",
     "Detailed product definition in CAD, material stack, consistency of the bill of materials with CAD, drawing "
     "preparation, and the detailed alignment of the breakdown structures."),
    ("LC-D", "Analysis / Verification Design", "Verification",
     "Analysis-ready geometry, verification set-up, simulation models, test logic and the planning of requirements "
     "verification."),
    ("LC-E", "Release Candidate", "Definition",
     "The engineering release candidate, before programme-level physical mock-up, qualification or certification "
     "use. The development articles of a scoped maturation cycle do not wait for it."),
    ("LC-F", "PMA and Wind Tunnel", "Verification",
     "Physical mock-up article: physical, installation and aerodynamic mock-ups, wind-tunnel preparation, and the "
     "development test articles of a scoped maturation cycle, from breadboard to test rig."),
    ("LC-G", "Qualification", "Verification",
     "Qualification test articles, qualification evidence, test reports and the records relevant to compliance."),
    ("LC-H", "Hardware and Software Embodiment", "Realization",
     "Hardware embodiment, digital configuration, software and data integration, and the binding of product data."),
    ("LC-I", "Installation and Interface", "Realization",
     "Installation closure, interface maturity, and readiness for integration in the aircraft or the system."),
    ("LC-J", "Certification", "Verification",
     "Certification configuration, compliance evidence and the artefacts that face the authority."),
    ("LC-K", "First Flight and Industrialization", "Realization",
     "First-flight configuration, manufacturing readiness and the transition to industrialization."),
    ("LC-L", "Operations", "Use",
     "In-service operational configuration, operations documentation, operator feedback and operational evidence."),
    ("LC-M", "MRO and Continuous Airworthiness", "Use",
     "Maintenance, repair and overhaul documentation, service bulletins and continued-airworthiness records."),
    ("LC-N", "Nature Sustainment", "Retirement",
     "Circular economy, retirement, reuse, disposal, recycling and environmental sustainment."),
)
STAGES = tuple(code for code, *_ in LIFECYCLE)
# The stages to examine first of each profile (decision D8): profile, stages, basis. The authoritative matrix, with its
# guidance for the author, is PRP-002 v0.4.0 section 7.1; a test checks that these rows repeat it.
HEAD_PROFILE_STAGES = "| Profile | Stages to examine first | Basis |"
PROFILE_STAGES = (
    ('`system`',
     '`LC-B`, `LC-C`, `LC-D`, `LC-G`, `LC-I`, `LC-M`',
     'Register: 24 nodes, 50 decisions, chapter 032; `LC-I` 17, as many as `LC-B` and `LC-C` together'),
    ('`structure`',
     'Load-bearing parts: `LC-D`, `LC-G`, then `LC-C`, `LC-M` · doors and closures: `LC-C`, `LC-I`',
     'Register: 5 nodes, 10 decisions, chapter 032'),
    ('`function`',
     '`LC-A`, `LC-B`, `LC-D`, `LC-J`',
     'Editorial examples only: `077-720` (§4.2)'),
    ('`interface`',
     '`LC-B`, `LC-C`, `LC-I`',
     'Register: one node, `032-950` (`LC-I`); editorial example `042-660` (§4.2)'),
    ('`activity`',
     '`LC-B`–`LC-C`; `LC-D`, `LC-G` where feasibility must be shown; `LC-J`–`LC-K`; `LC-L`–`LC-M`',
     'Editorial examples only: `012-110` (§8.4), `008-200` (§10.1)'),
    ('`information`',
     'The stage where the information originates or is approved, then the stages that use or update it',
     'Register: 12 nodes, 28 decisions, chapters 000 and 001; `LC-A` at 7 of the 12 nodes'),
    ('`governance`',
     'The stages in which the rule changes a decision or requires evidence',
     'Register: 8 nodes, 16 decisions over nine stages, chapter 000; editorial examples `000-050` and `059-200`, without rows (§4.2)'),
    ('`architecture class`',
     '`LC-A`, `LC-B`, `LC-J`',
     'Editorial examples only: `091` (§4.2)'),
)
CODE_LINK = re.compile(r"\[`(\d{3}(?:-\d{3})?)`\]\(([^)\s]+)\)")
HEAD_LOG = "| Version | Date | Change |"
FORBIDDEN = re.compile(r"\bTRL\b|\bLC-?0?\d{1,2}\b|\bG-ATLAS\b|\bCODE\b|YYYY-MM-DD|\|")
PIPE = re.compile(r"(?<!\\)\|")
STOST = "studies/stost/stost_check.py"
SHOWN = ("direct", "inherited, reviewed")  # a candidate is not yet a decision of the node (D-S4)
TO_EXAMINE = "To be examined"

INTRO = """\
Every chapter, group and subdivision of S-ATLAS, with a short definition of what it covers. The layout follows the \
tables of definitions of a maintained SNS in S1000D Issue 7, Chap 8.2.5 \
(DMC-S1000D-A-50-50-0000-00A-017A-D, 2026-07-16), from its Table 3: one table per chapter, the chapter first, then its \
groups and subdivisions. Only the layout is taken; no text of S1000D is reproduced. [INDEX.md](INDEX.md) gives the \
same tree with a link to every README.

[`tools/build_definitions.py`](tools/build_definitions.py) writes the codes, titles and order from the folders, the \
last two columns from the SToST registers and the routes of section 5, and the table of lifecycle stages of section \
6; lint T11 checks them. The definitions are written by hand in this file, \
their only home. Every definition is plane 2, doctrine of the authority, and stays proposed until it is ratified at \
merge. A blank definition is not yet written.

The last two columns say when a node is needed, to decide what, and which document to open. **Key stages and \
decisions** gives each decision recorded at the node: its lifecycle stage, which section 6 explains, and the \
question it answers, with the IDs \
of its references. **Reference sources · SToST** gives each reference: the type of document, the body that publishes \
it and its identifier. Its ID opens the reference card in the views of its register, with the edition, the scope, the \
official source, the limit and the evidence still needed. A finding on a reference follows it, such as the recognition \
of an edition by an authority, which is not the body that publishes it. The common sources of the band reach every \
node as candidates: they are listed once, in the [root README](README.md#common-sources-by-stage), and appear here \
only where a node keeps or narrows them. A decision that no reference answers may carry a route of section 5, \
marked *route*: the page that answers it, or the evidence of the programme. "To be examined" marks a node with \
neither a reference nor a route, whose own decisions are not yet researched: the place to contribute. A reference names a plane-1 document; that it bears on the decision is plane 2, and \
applicability belongs to the programme."""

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
7. A node's README expands its definition and agrees with it. Report a disagreement; do not settle it in either file.
8. One home per term (decision D3): a definition says what its code covers and does not define the terms it uses. A \
band term is defined in `000-010`, a chapter term in the chapter's `NNN-900`.
9. The last two columns are generated: to change them, change the SToST register or the routes of section 5, and run \
the tool."""

ROUTES_INTRO = """\
Decisions that no SToST reference answers, one row each, written by hand. The route names the page of this \
repository that holds the answer, or says that the evidence of the programme holds it. The tool shows each route in \
the last two columns of its node, after the references; a route with the stage and the question of a reference joins \
its decision. Kinds: `index`, the node holds its children only, and the route opens them; `pointer`, another page \
answers, and the route opens it; `rule`, the node holds an S-ATLAS rule itself; `closure`, the closure group of a \
chapter; `programme`, the evidence of the programme answers, held downstream, and S-ATLAS holds no value. In a \
route, a link whose text is a code opens the README of that code."""

STAGES_INTRO = """\
The stages that the column **Key stages and decisions** and section 5 name. They are the LC-letter stages of the \
[lifecycle model of Q-plus-A](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/02_LIFECYCLE_MODEL/\
README.md#3-controlled-lc-letter-stages) at `4da4efd`, section 3, with the names of [AGENTS.md](AGENTS.md#3-closed-\
vocabularies), section 3. The moments group them as the README model does, \
[PRP-002](studies/SATLAS-RVW-PRP-002_readme-editorial-model_v0.4.0_2026-12-10.md#82-moments-and-stages) section 8.2. \
The deliverable scope condenses the column of the same name in the lifecycle model. Each stage is a deliverable layer \
of the programme: its revisions keep its letter, and its own gate releases it. A node names only the stages in which \
its question, its evidence or its home changes (PRP-002 section 8.1). There is one LC-letter axis: S-ATLAS writes no \
numbered stage and no technology readiness level. The tool writes this table from its constant `LIFECYCLE`."""

PROFILE_STAGES_INTRO = """\
The profile of a node orients the author of its README toward the stages to examine first; the type of object and \
the decisions that belong to it decide which stages the README publishes, and one node can have several key stages. \
The authoritative matrix, with its guidance for the author, is \
[PRP-002](studies/SATLAS-RVW-PRP-002_readme-editorial-model_v0.4.0_2026-12-10.md#71-stages-to-examine-first) section 7.1, decision D8; this \
view repeats its stages and its basis. The basis is the count of the band register at binding 0.8.0, or the \
editorial examples of PRP-002, cited by its sections, where no decision of the profile is registered. The tool writes this table from its \
constant `PROFILE_STAGES`."""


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
    """The cells of a table row, split on the pipes that are not escaped, or None when the line is not one."""
    s = line.strip()
    if len(s) < 2 or not (s.startswith("|") and s.endswith("|")):
        return None
    return [c.strip() for c in PIPE.split(s[1:-1])]


def row(values):
    return "|" + "|".join(f" {v} " if v else " " for v in values) + "|"


def parse(text):
    """(front matter kept, definitions by code, source rows by chapter, routes, change log rows) of the file."""
    kept = {}
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if m:
        for line in m.group(1).split("\n"):
            key, _, value = line.partition(":")
            if key.strip() in ("version", "date", "status"):
                kept[key.strip()] = value.strip().strip('"')
    defs, sources, routes, log, section = {}, {}, [], [], None
    for n, line in enumerate(text.split("\n"), 1):
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        c = cells(line)
        if c is None or all(re.fullmatch(r":?-+:?", x) for x in c):
            continue
        if section == SECTION_DEFS and line.strip() not in (HEAD_DEFS, HEAD_DEFS_V02):
            if len(c) not in (5, 7):
                raise SystemExit(f"STOP: {FILE} line {n}: a row of the definitions has {len(c)} cells, not 7")
            code = next((x for x in c[:3] if x), "")
            if code in defs:
                raise SystemExit(f"STOP: {FILE} line {n}: {code} has two rows")
            defs[code] = c[4]
        elif section == SECTION_SOURCES and line.strip() != HEAD_SOURCES:
            if len(c) != 4 or c[0] in sources:
                raise SystemExit(f"STOP: {FILE} line {n}: a source row has 4 cells and one chapter")
            sources[c[0]] = c
        elif section == SECTION_ROUTES and line.strip() != HEAD_ROUTES:
            if len(c) != 5:
                raise SystemExit(f"STOP: {FILE} line {n}: a route has 5 cells: code, kind, stage, decision, route")
            routes.append(c)
        elif section == SECTION_LOG and line.strip() != HEAD_LOG:
            if len(c) != 3:
                raise SystemExit(f"STOP: {FILE} line {n}: a change log row has 3 cells")
            log.append(c)
    return kept, defs, sources, routes, log


def checker(root):
    """The SToST checker of the repository, loaded from its file as lint T9 loads it."""
    import importlib.util
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("stost_check", root / STOST)
    st = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(st)
    return st


def views_of(root, register, st):
    """(repository path, text) of the generated views that name the register, or (None, "")."""
    name = pathlib.PurePosixPath(register).name
    for p in sorted((root / register).parent.glob("*.md")):
        if st.view_register(p.read_bytes()) == name:
            return p.relative_to(root).as_posix(), p.read_text(encoding="utf-8")
    return None, ""


def flat(text):
    """One line, with its pipes escaped, for a table cell."""
    return " ".join(str(text).split()).replace("|", r"\|")


def stost_columns(root):
    """({code: decisions}, {code: sources cell items}, problems) from every SToST register of the repository; a
    decision is [stage index, stage, question, IDs of its references]."""
    import satlas_lint  # noqa: E402  (tools/, on the path above); the register discovery of lint T9
    registers = satlas_lint.stost_registers(root)
    if not registers:
        return {}, {}, []
    if not (root / STOST).is_file():
        raise SystemExit(f"STOP: {STOST} is missing; the SToST registers cannot be read")
    st = checker(root)
    decisions, references, findings, problems = defaultdict(dict), defaultdict(list), defaultdict(list), []
    tree = {code for _, _, code, _ in nodes(root)}
    for register in registers:
        try:
            d = st.yaml.safe_load((root / register).read_text(encoding="utf-8"))
            projected = st.validate(d)
        except (OSError, UnicodeError, st.yaml.YAMLError, st.RegisterError) as exc:
            raise SystemExit(f"STOP: {register}: {exc}; lint T9 reports it")
        b = d["binding"]
        views, text = views_of(root, register, st)
        cards = set(re.findall(r"(?m)^### (\S+)$", text))
        for node, resolved in projected.items():
            shown = sorted(((b["stages"].index(stage), question, source), key, origin)
                           for (stage, question, source), (key, _, origin) in resolved.items() if origin in SHOWN)
            found = [g for g, gap in d["gaps"].items() if node in gap["nodes"]]
            if (shown or found) and node not in tree and node != b["root"]:
                problems.append(f"{FILE}: {register} records references or findings at {node}, which is not a node "
                                f"of the tree")
            attached = set()
            for (index, question, _), key, origin in shown:
                link, stage = d["links"][key], b["stages"][index]
                s = d["sources"][link["source"]]
                decisions[node].setdefault((index, register, question), [stage, d["questions"][question]["text"], []])
                decisions[node][(index, register, question)][2].append(key)
                target = f"{views}#{st.heading_anchor(key)}" if views and key in cards else register
                item = f"**{flat(s['type'])}** · {flat(s['publisher'])} · {flat(' / '.join(s['identifiers']))} · [{key}]({target})"
                if origin != "direct":
                    item += f" · from `{link['node']}`"
                for gap_id in link["gaps"]:
                    gap = d["gaps"][gap_id]
                    label = "recognition" if gap["type"] == "edition-recognition" else "finding"
                    item += f" · {label} {gap_id} {gap['state']}"
                    attached.add(gap_id)
                references[node].append(((index, register, question, key), item))
            for gap_id, gap in sorted(d["gaps"].items()):
                if node in gap["nodes"] and gap["state"] == "open" and gap_id not in attached:
                    findings[node].append(f"Open finding {gap_id}, {gap['type'].replace('-', ' ')}: {flat(gap['question'])}")
    left = {code: [[index, stage, flat(question), sorted(keys)]
                   for (index, _, _), (stage, question, keys) in sorted(items.items())]
            for code, items in decisions.items()}
    right = {code: [item for _, item in sorted(references.get(code, []))] + findings.get(code, [])
             for code in set(references) | set(findings)}
    return left, right, problems


def with_routes(left, right, routes):
    """The two cells of each node: its decisions and references, then its routes. A route with the stage and the
    question of a decision joins it."""
    decisions = {code: [list(entry) for entry in entries] for code, entries in left.items()}
    sources = {code: list(items) for code, items in right.items()}
    for code, kind, stage, decision, route in routes:
        entries = decisions.setdefault(code, [])
        same = [e for e in entries if e[1] == stage and e[2] == decision]
        if same:
            same[0][3] = same[0][3] + ["route"]
        else:
            entries.append([STAGES.index(stage) if stage in STAGES else len(STAGES), stage, decision, ["route"]])
        sources.setdefault(code, []).append(f"Route · {kind} · {route}")
    cells_left = {code: "<br>".join(f"**{stage}** — {text} ({', '.join(keys)})"
                                    for _, stage, text, keys in sorted(entries, key=lambda e: e[0]))
                  for code, entries in decisions.items() if entries}
    cells_right = {code: "<br>".join(items) for code, items in sources.items() if items}
    return cells_left, cells_right


def render(root, kept, defs, sources, routes, log, day, columns=None):
    """The whole file, from the folders, from the SToST registers and from what the file keeps."""
    tree = nodes(root)
    codes = {code: depth for _, depth, code, _ in tree}
    stray = sorted(code for code, text in defs.items() if text and codes.get(code, 1) < 2)  # a blank row goes
    if stray:
        raise SystemExit(f"STOP: {FILE} defines codes that are not chapters, groups or subdivisions of the tree: "
                         f"{', '.join(stray)}; move or delete each by hand")
    stray = sorted(code for code in sources if codes.get(code) != 2)
    if stray:
        raise SystemExit(f"STOP: {FILE} has source rows for codes that are not chapters of the tree: {', '.join(stray)}")
    stray = sorted({r[0] for r in routes if codes.get(r[0], 1) < 2})
    if stray:
        raise SystemExit(f"STOP: {FILE} has routes for codes that are not chapters, groups or subdivisions of the "
                         f"tree: {', '.join(stray)}; move or delete each by hand")
    order = {code: i for i, (_, _, code, _) in enumerate(tree)}
    routes = sorted(routes, key=lambda r: (order[r[0]], STAGES.index(r[2]) if r[2] in STAGES else len(STAGES)))
    left, right, _ = columns if columns is not None else stost_columns(root)
    left, right = with_routes(left, right, routes)

    def line(values, code):
        return row(values + [defs.get(code, ""), left.get(code, TO_EXAMINE), right.get(code, TO_EXAMINE)])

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
                    f"Table {number}. Chapter {code} — {title}", "", HEAD_DEFS, "|---|---|---|---|---|---|---|",
                    line([code, "", "", title], code)]
            for _, d, c, t in tree[i + 1:]:
                if d <= 2:
                    break
                out.append(line(["", c, "", t] if d == 3 else ["", "", c, t], c))
            out.append("")
    out += ["## " + SECTION_SOURCES, "",
            "One row for each chapter that holds a definition: its state, the date of drafting and the sources, "
            "each with its plane.", "", HEAD_SOURCES, "|---|---|---|---|"]
    out += [row(sources[code]) for _, depth, code, _ in tree if depth == 2 and code in sources]
    out += ["", "## " + SECTION_ROUTES, "", ROUTES_INTRO, "", HEAD_ROUTES, "|---|---|---|---|---|"]
    out += [row(r) for r in routes]
    out += ["", "## " + SECTION_STAGES, "", STAGES_INTRO, "", HEAD_STAGES, "|---|---|---|---|"]
    out += [row([f"`{code}`", name, moment, scope]) for code, name, moment, scope in LIFECYCLE]
    out += ["", "### 6.1 Stages to examine first", "", PROFILE_STAGES_INTRO, "", HEAD_PROFILE_STAGES, "|---|---|---|"]
    out += [row([p, s, b.replace("(§", "(PRP-002 §")]) for p, s, b in PROFILE_STAGES]
    out += ["", "## " + SECTION_LOG, "", HEAD_LOG, "|---|---|---|"] + [row(r) for r in log]
    return "\n".join(out) + "\n"


def build(root, day=None, columns=None):
    """(path, text as it stands or None, text to write)."""
    path = root / FILE
    old = path.read_text(encoding="utf-8") if path.is_file() else None
    day = day or date.today().isoformat()
    if not draft_readme.valid_date(day):
        raise SystemExit(f"STOP: the date {day} is not a real date written YYYY-MM-DD")
    kept, defs, sources, routes, log = parse(old or "")
    return path, old, render(root, kept, defs, sources, routes, log, day, columns)


def problems(root):
    """T11: the file is what this script writes, and its definitions and sources follow its rules."""
    try:
        columns = stost_columns(root)
        path, old, new = build(root, "2000-01-01", columns)
    except SystemExit as stop:
        return [str(stop)]
    if old is None:
        return [f"{FILE}: missing; run python3 -B tools/build_definitions.py . --apply"]
    out = list(columns[2])
    if old != new:
        out.append(f"{FILE}: differs from what tools/build_definitions.py writes; run it with --apply")
    kept, defs, sources, routes, _ = parse(old)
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
    readme = {code: f"{rel}/README.md" for rel, _, code, _ in nodes(root)}
    seen = set()
    for code, kind, stage, decision, route in routes:
        where = f"{FILE}: the route of {code} at {stage}"
        if kind not in KINDS:
            out.append(f"{where} has kind {kind!r}, not one of {', '.join(KINDS)}")
        if stage not in STAGES:
            out.append(f"{where} names no stage from LC-A to LC-N")
        if not decision.endswith("?") or not route:
            out.append(f"{where} needs a decision written as a question and a route")
        for text in (decision, route):
            m = FORBIDDEN.search(text)
            if m:
                out.append(f"{where} holds {m.group(0)!r}")
        for target_code, target in CODE_LINK.findall(route):
            if readme.get(target_code) not in (target, target.rstrip("/") + "/README.md"):
                out.append(f"{where} links {target_code} to {target}, not to the README of {target_code}")
        if (code, stage, decision) in seen:
            out.append(f"{where} repeats the decision {decision!r}")
        seen.add((code, stage, decision))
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
