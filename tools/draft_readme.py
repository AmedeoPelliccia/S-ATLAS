#!/usr/bin/env python3
# Generated 2026-12-09 - Claude Opus 5.5 - README templates and node skeletons of the README model PRP-002, from one source
"""Writes the README templates and the skeleton of a node's README from one source. It writes only with --apply.

    python3 -B tools/draft_readme.py templates [--apply]          # the templates of studies/stost/templates
    python3 -B tools/draft_readme.py template NAME                # print one template
    python3 -B tools/draft_readme.py draw SEED [--stubs]          # one coded folder, drawn from SEED
    python3 -B tools/draft_readme.py skeleton CODE --role ROLE [--profile P [P ...]] [--register R --views V]
                                              [--date YYYY-MM-DD] [--apply]   # the skeleton of a node, from its stub

Templates: one per profile of a home (system, structure, function, interface, activity, information, governance,
architecture class) and one per other role (closure, record template, index, pointer). A skeleton keeps the stub's
code, title, level, parent link, source and children, and takes everything else from the template of its role and
profile. --apply writes it over the stub only: a README that is not a stub is never touched, and a README that
changed after it was read is left as it is. Every write goes through a temporary file in the same folder, renamed
over the target, which keeps its mode. There is no lock: the rename can still lose an edit made in the instant
between the last read and the rename.

Every line in italics is a question for the author: the answer replaces it. tools/check_readme.py reports any that
is left. Placeholders are CODE, Title, PROFILE, YYYY-MM-DD, REGISTER-PATH, VIEWS-PATH and NNN.
"""
import argparse
import contextlib
from datetime import date
import hashlib
import os
import pathlib
import re
import stat
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_stubs  # noqa: E402

TEMPLATE_DIR = "studies/stost/templates"
ROLES = ("index", "home", "template", "pointer", "closure")
LEVELS = ("band", "master range", "chapter", "group", "subdivision")
STAGES = ("LC-A", "LC-B", "LC-C", "LC-D", "LC-E", "LC-F", "LC-G", "LC-H", "LC-I", "LC-J", "LC-K", "LC-L", "LC-M", "LC-N")
MOMENTS = (("Definition", "`LC-A`, `LC-B`, `LC-C`, `LC-E`"), ("Verification", "`LC-D`, `LC-F`, `LC-G`, `LC-J`"),
           ("Realization", "`LC-H`, `LC-I`, `LC-K`"), ("Use", "`LC-L`, `LC-M`"), ("Retirement", "`LC-N`"))

# Profile matrix of PRP-002 §7: the title of section 4, the distinctive question and the required information.
PROFILES = {
    "system": ("System", "What does it do, within which boundary, and what does it exchange?", """\
- **Flows:** *what enters and leaves; each flow ends at an interface or a boundary row.*
- **Functions realized:** *each with its home.*
- **Modes:** *degraded modes included.*
- **Interfaces:** *each with the node that owns the other side.*
- **Maintenance:** *the nodes that act on it.*"""),
    "structure": ("Structure", "Which load path, which boundary with systems, and which inspection logic?", """\
- **Load path:** *from which node to which node, as a class; it ends at named nodes.*
- **Structural class:** *with the material family where it defines the class.*
- **Damage tolerance:** *the approach, without allowable values.*
- **Attachments:** *the system side of each, and the node that holds it.*
- **Inspection access:** *by zone, a zone being effectivity (`006-200`); no stations.*"""),
    "function": ("Function", "What must be achieved, independently of the means?", """\
- **Statement:** *a verb and an object, with no hardware and no energy carrier.*
- **Inputs and outputs:** *functional and observable.*
- **Modes:** *in which the function applies.*
- **Failure conditions:** *named here, assessed downstream.*
- **Realizers:** *by code, with the allocation rule, or a declared gap.*"""),
    "interface": ("Interface", "What crosses between two homes, and who governs each side?", """\
- **Side A:** *the node, which points back here.*
- **Side B:** *the node, which points back here.*

| Item | Kind | Direction | Governing home | Condition |
|---|---|---|---|---|

*Kind: energy, fluid, data, load or signal. Each item has one governing home; neither side is described here.*"""),
    "activity": ("Activity", "Which tasks are performed on the product, and which instructions will they need?", """\
| Task | Trigger and conditions | Instruction, sources and recipient | Equipment and hazard classes | Nodes acted upon |
|---|---|---|---|---|

- **Provisions required of other nodes:** *access, attachment points, data.*

*No procedure step appears here; each limit points to its home.*"""),
    "information": ("Information", "Which data set must exist, who produces it and who uses it?", """\
- **Data set:** *and its information-set class.*
- **Producer:** *the role that produces it.*
- **Consumers:** *the roles that use it, and for which decision.*
- **Authority:** *the role that approves it.*
- **Update trigger:** *what makes a new revision.*

*Values stay downstream.*"""),
    "governance": ("Rules", "Which rule holds for the schema, and how is it checked?", """\
| Rule | Statement | Rationale | Check, lint or manual |
|---|---|---|---|

- **Authority and change process:** *who approves a change, and how.*

*Every rule is testable, has one home and agrees with the band README.*"""),
    "architecture-class": ("Architecture class",
                           "What defines the class, what does it change elsewhere, and how does it compare?", """\
| Criterion of `090-600` | This class |
|---|---|
| Geometry family | |
| Energy-carrier class, where it defines the class | |

*`090-600` defines the criteria once, for every class; while it is a stub, use these two, named by PRP-002 §7.*

- **Definition and variants:** NNN-100.
- **Integration constraints:** NNN-300 structural, NNN-400 propulsion, NNN-500 systems; each constraint points at the node it affects.
- **Certification basis considerations:** NNN-800.
- **Plausibility evidence:** NNN-960.

*The criteria are those of every class of `091`–`097`; no programme value appears.*"""),
}
NO_RELATION = {"governance", "information"}  # PRP-002 §6: a pointer is enough, the profile has no product relation

Q_SCOPE = "*What does this node cover, and at which level of product or process?*"
Q_BOUNDARIES = ("*If a topic is not here, where is it, and what decides? Which exclusions and implications follow, "
                "and when?*\n\n| Neighbour | What it holds | Condition that decides |\n|---|---|---|\n\n"
                "| Exclusion or implication | Condition that makes it true |\n|---|---|")
Q_RELATIONS = "*What is it part of, what does it realize, and what does it touch?*\n\n| Relation | Node | Note |\n|---|---|---|"
P_NO_RELATION = "*A pointer is enough: this profile has no product relation.*"
Q_DATA = "*What must the programme supply, and where?*\n\n| Data | The programme supplies it in | Needed for |\n|---|---|---|"
Q_SUSTAINABILITY = ("*Through which mechanism can this node move consumption, emissions, maintenance, life or end of "
                    "life?*\n\n| Mechanism | Metric | Boundary of analysis | Comparison base | Declared in |\n"
                    "|---|---|---|---|---|")
P_SUSTAINABILITY = "*A pointer to `000-470` is enough.*"
Q_LIFECYCLE = ("*In which stage is the node used, for which decision, with which evidence, and where? One row per "
               "change of question, evidence or home; cite SToST references by ID.*\n\n"
               "| Stage | Reader or owner | Decision or activity | Information or evidence | Home |\n|---|---|---|---|---|")
P_CHILDREN = "*Keep the children table of the stub. A leaf has none.*"
LEAF = "None: this node is a leaf."
Q_EVIDENCE = ("*What supports this text? Tag each item with its plane. In the begin marker, set the node's code and "
              "the register and views paths, written from the repository root.*")
Q_EVIDENCE_NO_BLOCK = ("*What supports this text? Tag each item with its plane. Add the SToST markers once the node "
                       "has references in a register (AGENTS.md, step 8).*")
P_DOCTRINE = "- Doctrine, plane 2: *the Q-plus-A text of the node, at its pinned commit.*"
MARKERS = "<!-- SToST:begin node={code} register={register} views={views} -->\n<!-- SToST:end -->"

CLOSURE = """\
### 4.1 Classes of evidence

*Which classes of evidence close the chapter, which group states each need, and where does the programme keep the instances?*

| Class | Need stated in | The programme keeps it in |
|---|---|---|

### 4.2 Glossary

*Which terms does the chapter use? Define each once, from the doctrine; a band term links to its home in `000-010` or `000-050`.*

| Term | Definition | Source |
|---|---|---|

### 4.3 Register

*Which nodes does the chapter hold? The register follows the folders.*

| Node | Title | Home of | State |
|---|---|---|---|

### 4.4 Delta

*Which topics find no group? They go to the Delta NNN-980; a topic that needs its own address takes another subdivision of this group, tagged `[G]`.*"""

RECORD = """\
| Field | Purpose | Basis of a value | Verification |
|---|---|---|---|

- **Instance:** *where the programme keeps the filled record.*

*No field holds a value.*"""

# Template name: (role, profiles, level placeholder, title of section 4, question of section 4, body of section 4)
ROLE_TEMPLATES = {
    "closure": ("closure", None, "group", "Closure", None, CLOSURE),
    "record-template": ("template", ["PROFILE"], "chapter | group | subdivision", "Record",
                        "What must the programme fill, and how is each field checked?", RECORD),
    "index": ("index", None, "master range | chapter | group", None, None, None),
    "pointer": ("pointer", None, "chapter | group | subdivision", None, None, None),
}
TEMPLATE_NAMES = tuple(PROFILES) + tuple(ROLE_TEMPLATES)


def valid_date(value):
    """True for a real calendar date written YYYY-MM-DD, and nothing else."""
    try:
        return date.fromisoformat(value).isoformat() == value
    except (TypeError, ValueError):
        return False


def write_atomic(path, text):
    """Write TEXT, UTF-8 with LF line ends, through a temporary file renamed over PATH; keep the mode of PATH."""
    path = pathlib.Path(os.path.realpath(path))
    if path.exists():
        mode = stat.S_IMODE(path.stat().st_mode)
    else:
        mask = os.umask(0)
        os.umask(mask)
        mode = 0o666 & ~mask
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp, mode)
        os.replace(tmp, path)
    except BaseException:
        with contextlib.suppress(FileNotFoundError):
            os.unlink(tmp)
        raise


def write_if_unchanged(path, before, text):
    """Write TEXT over PATH only if PATH still holds BEFORE, the text that TEXT was built from."""
    now = path.read_text(encoding="utf-8") if path.is_file() else None
    if now != before:
        raise SystemExit(f"STOP: {path.name} changed after it was read; nothing written. Run the command again.")
    write_atomic(path, text)


def front_matter(code, title, level, role, profiles, day):
    lines = ["---", f"document_id: S-ATLAS-{code}", f'title: "{code} — {title}"', f'code: "{code}"', f"level: {level}",
             f"role: {role}"]
    if profiles:
        lines.append(f"profile: [{', '.join(profiles)}]")
    return "\n".join(lines + ["agnostic: true", "status: draft", 'version: "0.1.0"', f'date: "{day}"', "---"])


def header(prefix, role, profiles):
    profile = f" · **Profile:** {', '.join(profiles)}" if profiles else ""
    return f"{prefix} · **Role:** {role}{profile} · **Status:** draft"


def profile_section(keys):
    """Section 4 of a home or a template: the primary profile, then each secondary profile as a subsection."""
    label, question, body = PROFILES[keys[0]]
    parts = [f"## 4. {label}", "", f"*{question}*", "", body]
    for key in keys[1:]:
        label, question, body = PROFILES[key]
        parts += ["", f"### {label}, secondary profile", "", f"*{question}*", "", body]
    return "\n".join(parts)


def core(section4, relations, data, sustainability, children, evidence, day):
    """The common core of PRP-002 §6, from scope to change log."""
    return "\n\n".join(["## 1. Scope", Q_SCOPE, "## 2. Boundaries", Q_BOUNDARIES, "## 3. Relations", relations,
                        section4, "## 5. Programme data", data, "## 6. Sustainability", sustainability,
                        "## 7. Lifecycle and information needs", Q_LIFECYCLE, "## 8. Children", children,
                        "## Evidence and references", evidence, "## Change log",
                        f"| Version | Date | Change |\n|---|---|---|\n| 0.1.0 | {day} | First draft |"])


def body(role, keys, children, evidence, day, closure_level=False):
    """Everything after the header line, for a role and its profile keys."""
    if role in ("home", "template"):
        if role == "template":
            section4 = "\n".join(["## 4. Record", "", "*What must the programme fill, and how is each field checked?*",
                                  "", RECORD])
        else:
            section4 = profile_section(keys)
        primary = keys[0] if keys and keys[0] in PROFILES else None
        relations = P_NO_RELATION if primary in NO_RELATION else Q_RELATIONS
        data = "None: a governance node asks no programme data." if primary == "governance" else Q_DATA
        sustainability = P_SUSTAINABILITY if primary == "governance" else Q_SUSTAINABILITY
        return core(section4, relations, data, sustainability, children, evidence, day)
    if role == "closure":
        relations = "*A pointer is enough: a closure node has no product relation.*"
        return core("## 4. Closure\n\n" + CLOSURE, relations, "None: a closure node holds no programme data.",
                    P_SUSTAINABILITY, children, evidence, day)
    if role == "index":
        moments = "\n".join(f"| {m} | {s} | |" for m, s in MOMENTS)
        return "\n\n".join(["## 1. Scope", "*In one sentence: what does this node group, and which question sends a "
                            "reader here?*", "## 2. Children", children, "## 3. Children by moment",
                            "*Which child does a reader consult at each moment?*",
                            "| Moment | Stages | Child to consult |\n|---|---|---|\n" + moments, "## Change log",
                            f"| Version | Date | Change |\n|---|---|---|\n| 0.1.0 | {day} | First draft |"])
    return "\n\n".join(["## 1. Scope", "*In one sentence: which topic does a reader expect here?*",
                        "## 2. Home of the topic", "*Where does the topic live, and under which condition?*",
                        "| Topic | Home | Condition |\n|---|---|---|", "## Change log",
                        f"| Version | Date | Change |\n|---|---|---|\n| 0.1.0 | {day} | First draft |"])


def render_template(name):
    """The template NAME, with its placeholders."""
    if name in PROFILES:
        role, keys, level = "home", [name], "band | master range | chapter | group | subdivision"
        profiles = [name.replace("-", " ")]
    else:
        role, keys, level = ROLE_TEMPLATES[name][:3]
        profiles = keys
    children = ("*Keep the children table of the stub, and say which child answers which question.*"
                if role == "index" else P_CHILDREN)
    evidence = "\n\n".join([Q_EVIDENCE, P_DOCTRINE, MARKERS.format(code="CODE", register="REGISTER-PATH",
                                                                    views="VIEWS-PATH")])
    text = "\n\n".join([front_matter("CODE", "Title", level, role, profiles, "YYYY-MM-DD"), "# CODE — Title",
                        header("**Level** of its parent, linked as in the stub", role, profiles),
                        body(role, keys or [], children, evidence, "YYYY-MM-DD")])
    return text + "\n"


def prompts():
    """Every question in italics that a template or a skeleton asks: an answer must replace each."""
    texts = [render_template(n) for n in TEMPLATE_NAMES]
    texts += [Q_EVIDENCE_NO_BLOCK, "*Say which child answers which question.*"]
    found = set()
    for text in texts:
        for line in text.split("\n"):
            found.update(m.strip() for m in re.findall(r"(?<!\*)\*([^*\n]+)\*(?!\*)", re.sub(r"\*\*[^*\n]+\*\*", "", line)))
    return found


def coded_folders(root):
    """(relative path, depth) of every coded folder of the tree, in the order of the tree."""
    found = []

    def walk(folder, depth, rel):
        for name in build_stubs.children(folder, depth):
            found.append((rel / name, depth + 1))
            walk(folder / name, depth + 1, rel / name)
    walk(root, 0, pathlib.PurePosixPath())
    return found


def find_node(root, code):
    hits = [(rel, depth) for rel, depth in coded_folders(root) if build_stubs.code_of(rel.parts[-1]) == code]
    if len(hits) != 1:
        raise SystemExit(f"STOP: {code} is not the code of exactly one folder of the tree ({len(hits)} found)")
    return hits[0]


def parse_stub(text):
    """Header prefix, source line, children table and up line of a stub that tools/build_stubs.py wrote."""
    lines = text.split("\n")
    head = next(l for l in lines if l.startswith("**") and " · **Status:** stub" in l)
    source = next(l for l in lines if l.startswith("**Source"))
    up = next((l for l in lines if l.startswith("Up: ")), "")
    table, inside = [], False
    for line in lines:
        if line.startswith("## "):
            inside = True
            continue
        if inside and line.startswith("|"):
            table.append(line)
        elif inside and table:
            break
    return head.split(" · **Status:**")[0], source, table, up


def doctrine_line(source):
    """The stub's source line, as the first item of Evidence and references."""
    text = re.sub(r"^\*\*Sources? for the audit:?\*\*[:,]?\s*", "", source)
    return f"- Doctrine, plane 2: {text}"


def canonical(path):
    p = pathlib.PurePosixPath(path)
    return path == p.as_posix() and not p.is_absolute() and "\\" not in path and ".." not in p.parts and "." not in p.parts


def skeleton(root, code, role, profiles, register=None, views=None, day=None):
    """(path of the README, text of the skeleton) for node CODE, built from its stub."""
    readme, _, text = draft(root, code, role, profiles, register, views, day)
    return readme, text


def draft(root, code, role, profiles, register=None, views=None, day=None):
    """(path of the README, the stub as read, text of the skeleton) for node CODE."""
    day = day or date.today().isoformat()
    if not valid_date(day):
        raise SystemExit(f"STOP: the date {day} is not a real date written YYYY-MM-DD")
    rel, depth = find_node(root, code)
    readme = root / rel / "README.md"
    text = readme.read_text(encoding="utf-8")
    if not build_stubs.is_stub(text):
        raise SystemExit(f"STOP: {rel}/README.md is not a stub; a README written by hand is never replaced")
    if role not in ROLES:
        raise SystemExit(f"STOP: role {role} is none of {', '.join(ROLES)}")
    keys = [p.replace(" ", "-") for p in profiles or []]
    if role in ("home", "template"):
        if not keys or len(set(keys)) != len(keys) or any(k not in PROFILES for k in keys):
            raise SystemExit("STOP: a home or a template needs one or more distinct profiles, primary first: "
                             + ", ".join(k.replace("-", " ") for k in PROFILES))
    elif keys:
        raise SystemExit(f"STOP: a README with role {role} has no profile (PRP-002 §6)")
    if role == "closure" and not re.fullmatch(r"\d{3}-900", code):
        raise SystemExit("STOP: the closure role belongs to the group NNN-900 of a chapter")
    if (register is None) != (views is None) or not all(canonical(p) for p in (register, views) if p):
        raise SystemExit("STOP: give both --register and --views, written from the repository root")
    prefix, source, table, up = parse_stub(text)
    if role == "index" and not table:
        raise SystemExit("STOP: an index needs children")
    if len(keys) > 1 and table:
        raise SystemExit("STOP: a mixed node with children gives each profile to the child that is its home "
                         "(PRP-002 §6.1); draft it with its primary profile")
    children = "\n".join(table) if table else LEAF
    if role == "index":
        children = "*Say which child answers which question.*\n\n" + children
    evidence = [Q_EVIDENCE if register else Q_EVIDENCE_NO_BLOCK, doctrine_line(source)]
    if register:
        evidence.append(MARKERS.format(code=code, register=register, views=views))
    fm = build_stubs.front(text)
    title = fm["title"].split(" — ", 1)[1]
    names = [k.replace("-", " ") for k in keys]
    parts = [front_matter(code, title, fm["level"], role, names, day), f"# {code} — {title}",
             header(prefix, role, names), body(role, keys, children, "\n\n".join(evidence), day)]
    if up:
        parts.append(up)
    return readme, text, "\n\n".join(parts) + "\n"


def stale_templates(root):
    """Templates of studies/stost/templates that differ from what this script writes."""
    out = []
    for name in TEMPLATE_NAMES:
        path = root / TEMPLATE_DIR / f"{name}.md"
        if not path.is_file() or path.read_text(encoding="utf-8") != render_template(name):
            out.append(f"{TEMPLATE_DIR}/{name}.md: differs from its generated form; "
                       f"run python3 tools/draft_readme.py templates --apply")
    return out


def main(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    t = sub.add_parser("templates")
    t.add_argument("--root", type=pathlib.Path, default=pathlib.Path("."))
    t.add_argument("--apply", action="store_true")
    one = sub.add_parser("template")
    one.add_argument("name", choices=TEMPLATE_NAMES)
    d = sub.add_parser("draw")
    d.add_argument("seed")
    d.add_argument("--root", type=pathlib.Path, default=pathlib.Path("."))
    d.add_argument("--stubs", action="store_true", help="draw among the stubs only")
    s = sub.add_parser("skeleton")
    s.add_argument("code")
    s.add_argument("--role", required=True, choices=ROLES)
    s.add_argument("--profile", nargs="+", default=[])
    s.add_argument("--register")
    s.add_argument("--views")
    s.add_argument("--date")
    s.add_argument("--root", type=pathlib.Path, default=pathlib.Path("."))
    s.add_argument("--apply", action="store_true")
    a = p.parse_args(argv)
    if a.command == "template":
        sys.stdout.write(render_template(a.name))
    elif a.command == "templates":
        root = a.root.resolve()
        for name in TEMPLATE_NAMES:
            path = root / TEMPLATE_DIR / f"{name}.md"
            new = render_template(name)
            state = "current" if path.is_file() and path.read_text(encoding="utf-8") == new else \
                "to update" if path.is_file() else "new"
            if a.apply and state != "current":
                path.parent.mkdir(parents=True, exist_ok=True)
                write_atomic(path, new)
            print(f"{'APPLY' if a.apply else 'PLAN '} {TEMPLATE_DIR}/{name}.md: {state}")
    elif a.command == "draw":
        root = a.root.resolve()

        def readme_of(rel):
            path = root / rel / "README.md"
            return path.read_text(encoding="utf-8") if path.is_file() else ""
        nodes = [(rel, depth) for rel, depth in coded_folders(root) if not a.stubs or build_stubs.is_stub(readme_of(rel))]
        if not nodes:
            raise SystemExit(f"STOP: no coded folder{' with a stub' if a.stubs else ''} under {root} to draw from")
        rel, depth = nodes[int(hashlib.sha256(a.seed.encode()).hexdigest(), 16) % len(nodes)]
        status = build_stubs.status_of(readme_of(rel)) if (root / rel / "README.md").is_file() else "no README"
        print(f"{build_stubs.code_of(rel.parts[-1])}\t{build_stubs.LEVEL[depth]}\t{status}\t{rel.as_posix()}")
    else:
        readme, stub, text = draft(a.root.resolve(), a.code, a.role, a.profile, a.register, a.views, a.date)
        if a.apply:
            write_if_unchanged(readme, stub, text)
            print(f"APPLY {readme.relative_to(a.root.resolve())}: skeleton written. Answer every line in italics, then "
                  f"run tools/check_readme.py, tools/build_stubs.py . --index --apply and tools/satlas_lint.py .",
                  file=sys.stderr)
        else:
            sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
