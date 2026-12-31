#!/usr/bin/env python3
"""Codes for the types of engineering artifacts of the ATLAS (ATLAS-ART-001).

The atlas source lists types of engineering artifacts. This tool gives each type a code and keeps the
register of codes. A type keeps its code. A type without a code receives the next free code of its
class, in the order in which the atlas lists the types. No code is changed, used again or deleted.

  python atlas_codes.py plan  --atlas atlas.json [--register OLD.csv] [--rename OLD_ID=NEW_ID ...] [--info-codes CODES.csv]
  python atlas_codes.py apply --atlas atlas.json [--register OLD.csv] [--rename OLD_ID=NEW_ID ...] [--info-codes CODES.csv]
                              --date YYYY-MM-DD --out NEW.csv [--xlsx VIEW.xlsx --issue 0.1.0]
  python atlas_codes.py check REGISTER.csv

plan prints what apply would do and writes nothing. apply never writes over a file.
--info-codes names a register of information codes with the columns code and status; the information codes
that the atlas uses and that this register does not give as "defined" are then reported.
Exit status: 0 done, 1 something to look at, 2 wrong call or input not accepted.
Standard library only; --xlsx needs openpyxl. The plates are read as atlas_build.py writes them out in full
(a plate may follow an archetype), so atlas_build.py has to stand in the same folder.
"""
import argparse
import csv
import datetime
import hashlib
import importlib.util
import io
import json
import os
import re
import sys

TOOL_VERSION = "0.1.2"
BUILD_TOOL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "atlas_build.py")
DOC_ID = "ATLAS-ART-001"
# Class of the code and the kind of artifact it stands for in the atlas. The order is the order of the register.
CLASSES = (("RQ", "requirement"), ("DF", "definition"), ("AN", "analysis"), ("TS", "test"),
           ("PR", "production"), ("SP", "support"), ("AP", "approval"))
CLASS_OF = {kind: cls for cls, kind in CLASSES}
RANK = {cls: i for i, (cls, _) in enumerate(CLASSES)}
CODE = re.compile(r"^([A-HJ-NP-Z]{2})([0-9]{3})$")           # two letters without I and O, then three digits
LAST = 999                                                   # highest number of a class
ACTIVE, RETIRED = ("proposed", "defined"), ("superseded", "withdrawn")
OWNED = ("code", "class", "type_id", "status", "superseded_by", "assigned_on", "atlas_issue", "traced_at")
DERIVED = ("title", "kind", "action", "needs", "needs_if_present", "source_for", "gate_for", "n_info_codes",
           "plates", "safety", "evolution")
FIELDS = list(OWNED) + list(DERIVED) + ["note"]              # columns of the register, in this order
OPEN = "defined"                                             # status of an information code that new work may use
UNKNOWN = "not in the register"


def order(code):
    """Sort key of a code: by class as the register lists the classes, then by number."""
    return (RANK.get(code[:2], len(RANK)), code)


def is_date(text):
    try:
        return datetime.date.fromisoformat(text).isoformat() == text
    except (TypeError, ValueError):
        return False


# ------------------------------------------------------------------ atlas source
def written_out(data):
    """The source with every plate written out in full, as atlas_build.py does it: what a plate takes from its archetype
    or from a family counts like what it states itself."""
    if not os.path.isfile(BUILD_TOOL):
        raise ValueError("atlas_build.py has to stand beside this tool: it writes out the plates that follow an archetype")
    spec = importlib.util.spec_from_file_location("atlas_build", BUILD_TOOL)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.resolve(data)


class Atlas:
    """The atlas source with its look-up tables. Read only; holds no judgement of its own."""

    def __init__(self, data):
        if isinstance(data, dict):
            data = written_out(data)
        try:
            self.version = str(data["atlas"]["version"])
            self.types, self.families, self.nodes = data["artifact_types"], data["families"], data["nodes"]
            self.kinds = data.get("kinds", {})
            self.by_id, self.family = {}, {f["id"]: f for f in self.families}
            for t in self.types:
                if t["id"] in self.by_id:
                    raise ValueError(f"the atlas lists artifact type {t['id']} twice")
                if t["kind"] not in CLASS_OF:
                    raise ValueError(f"artifact type {t['id']}: kind {t['kind']!r} has no class of codes")
                self.by_id[t["id"]] = t
            named = [(t["id"], x) for t in self.types for x in t["needs"] + t["needs_if_present"]]
            named += [(f["id"], x["artifact"]) for f in self.families for x in f["needs"] + f["gates"]]
            named += [("node " + n["code"], a["artifact"]) for n in self.nodes for a in n.get("adds", [])]
            for owner, ident in named:
                if ident not in self.by_id:
                    raise ValueError(f"{owner} names artifact type {ident}, which the atlas does not list")
            for n in self.nodes:
                for name in [r["family"] for r in n["families"]] + [f for a in n.get("adds", []) for f in a["for"]]:
                    if name not in self.family:
                        raise ValueError(f"node {n['code']} names family {name}, which the atlas does not list")
        except (KeyError, TypeError) as err:
            raise ValueError(f"the atlas source lacks an expected entry: {err!r}") from None

    def closure(self, start):
        """The start set with everything it needs. Needs that hold only if present bring nothing in."""
        seen, todo = set(), sorted(start)
        while todo:
            x = todo.pop()
            if x not in seen:
                seen.add(x)
                todo.extend(self.by_id[x]["needs"])
        return seen

    def links(self, node):
        """The direct links of a plate, one per family and artifact type, then the evidence the plate adds."""
        out, rows = [], {r["family"]: r for r in node["families"]}

        def link(family, artifact, role, state, origin, entry, note):
            row = rows.get(family, {})
            out.append({"node": node["code"], "family": family, "info_codes": list(row.get("info_codes", [])),
                        "where": row.get("where", ""), "artifact": artifact, "role": role, "state": state,
                        "origin": origin, "basis": entry["basis"], "ref": entry.get("ref", ""), "note": note})
        for r in node["families"]:
            fam = self.family[r["family"]]
            for n in fam["needs"]:
                link(fam["id"], n["artifact"], "need", "", "rule", n, n.get("note", ""))
            for g in fam["gates"]:
                link(fam["id"], g["artifact"], "gate", g["state"], "rule", g, g.get("note", ""))
        for add in node.get("adds", []):
            for family in add["for"]:
                link(family, add["artifact"], "need", "", "plate", add, add.get("why", ""))
            if not add["for"]:
                link("", add["artifact"], "evidence", "", "plate", add, add.get("why", ""))
        return out

    def present(self, node):
        """Every artifact type a plate shows: the linked ones with everything they need."""
        return self.closure({l["artifact"] for l in self.links(node)})


def load_atlas(path):
    with open(path, encoding="utf-8") as fh:
        try:
            return Atlas(json.load(fh))
        except json.JSONDecodeError as err:
            raise ValueError(f"{path} is not JSON: {err}") from None


def sha(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


# ------------------------------------------------------------------ register
def read_register(path):
    """The rows of a register file. The first line must name the columns, in their order."""
    with open(path, encoding="utf-8-sig", newline="") as fh:
        reader = csv.reader(fh)
        head = next(reader, None)
        if head != FIELDS:
            raise ValueError(f"{path}: the first line must name the columns of the register: {','.join(FIELDS)}")
        rows = []
        for line in reader:
            if len(line) != len(FIELDS):
                raise ValueError(f"{path}: line {reader.line_num} has {len(line)} values, not {len(FIELDS)}")
            rows.append({k: v.strip() for k, v in zip(FIELDS, line)})
    return rows


def csv_text(rows):
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(FIELDS)
    for r in rows:
        writer.writerow([r[k] for k in FIELDS])
    return out.getvalue()


def check_rows(rows):
    """What is wrong in a register, as a list of sentences. An empty list means: accepted."""
    bad, seen, numbers, in_use = [], {}, {}, {}
    for line, r in enumerate(rows, start=2):                  # line 1 holds the column names
        m = CODE.match(r["code"])
        if not m or m.group(1) not in RANK or not 1 <= int(m.group(2)) <= LAST:
            bad.append(f"line {line}: {r['code']!r} is not a code")
            continue
        if r["code"] in seen:
            bad.append(f"line {line}: code {r['code']} stands twice")
        seen[r["code"]] = r
        numbers.setdefault(m.group(1), set()).add(int(m.group(2)))
        if r["class"] != m.group(1):
            bad.append(f"line {line}: code {r['code']} stands under class {r['class']!r}")
        if r["status"] not in ACTIVE + RETIRED:
            bad.append(f"line {line}: code {r['code']} has the status {r['status']!r}; "
                       f"the statuses are {', '.join(ACTIVE + RETIRED)}")
        if not r["type_id"]:
            bad.append(f"line {line}: code {r['code']} names no artifact type")
        if not is_date(r["assigned_on"]):
            bad.append(f"line {line}: code {r['code']} has no date of assignment written as YYYY-MM-DD")
    for cls, have in sorted(numbers.items(), key=lambda kv: RANK[kv[0]]):
        gaps = sorted(set(range(1, max(have) + 1)) - have)
        if gaps:
            bad.append(f"class {cls}: code {cls}{gaps[0]:03d} is missing; a row of the register is never deleted")
    for r in seen.values():
        if r["status"] in ACTIVE:
            if r["superseded_by"]:
                bad.append(f"code {r['code']} is {r['status']} and names a successor")
            if r["type_id"] and r["type_id"] in in_use:
                bad.append(f"artifact type {r['type_id']} has two codes in use: {in_use[r['type_id']]} and {r['code']}")
            in_use.setdefault(r["type_id"], r["code"])
        elif r["status"] == "superseded":
            nxt, steps = r, 0
            while nxt is not None and nxt["status"] == "superseded" and steps <= len(seen):
                nxt, steps = seen.get(nxt["superseded_by"]), steps + 1
            if nxt is None or steps > len(seen):
                bad.append(f"code {r['code']} is superseded by {r['superseded_by']!r}: "
                           f"the chain of successors must end at a code of the register that is not superseded")
        elif r["status"] == "withdrawn" and r["superseded_by"]:
            bad.append(f"code {r['code']} is withdrawn and names a successor; with a successor the status is superseded")
    return bad


def look_alikes(atlas, code_of):
    """Groups of artifact types that play the same role: same kind, same needs, same uses."""
    uses = {}

    def use(ident, what):
        uses.setdefault(ident, set()).add(what)
    for t in atlas.types:
        for x in t["needs"]:
            use(x, ("needed by", t["id"]))
        for x in t["needs_if_present"]:
            use(x, ("needed if present by", t["id"]))
    for f in atlas.families:
        for x in f["needs"]:
            use(x["artifact"], ("source for", f["id"]))
        for x in f["gates"]:
            use(x["artifact"], ("gate for", f["id"], x["state"]))
    for n in atlas.nodes:
        for a in n.get("adds", []):
            for family in a["for"] or ["(evidence)"]:
                use(a["artifact"], ("added for", family))
    groups = {}
    for t in atlas.types:
        role = (t["kind"], frozenset(t["needs"]), frozenset(t["needs_if_present"]), frozenset(uses.get(t["id"], ())))
        groups.setdefault(role, []).append(code_of[t["id"]])
    return sorted(sorted(g, key=order) for g in groups.values() if len(g) > 1)


def describe(atlas, ident, code_of):
    """What the register repeats from the atlas about one artifact type."""
    t = atlas.by_id[ident]

    def codes(idents):
        return " ".join(sorted((code_of[x] for x in idents), key=order))
    source = [f for f in atlas.families if any(n["artifact"] == ident for n in f["needs"])]
    gate = [f for f in atlas.families if any(g["artifact"] == ident for g in f["gates"])]
    return {"title": t["name"], "kind": t["kind"], "action": t.get("action", ""),
            "needs": codes(t["needs"]), "needs_if_present": codes(t["needs_if_present"]),
            "source_for": " ".join(f["id"] for f in source), "gate_for": " ".join(f["id"] for f in gate),
            "n_info_codes": str(len({c for f in source for c in f["info_codes"]})),
            "plates": " ".join(n["code"] for n in atlas.nodes if ident in atlas.present(n)),
            "safety": "yes" if t.get("safety") else "no", "evolution": t.get("evolution", "")}


def build(atlas, old, date, renames=()):
    """The new register from the atlas and the previous register. Returns the rows and what happened."""
    problems = check_rows(old)
    if problems:
        more = f" (and {len(problems) - 5} more)" if len(problems) > 5 else ""
        raise ValueError("the register is not accepted: " + "; ".join(problems[:5]) + more)
    if not is_date(date):
        raise ValueError(f"{date!r} is not a date written as YYYY-MM-DD")
    rows = [dict(r) for r in old]
    report = {"kept": [], "new": [], "reclassified": [], "retired": [], "renamed": []}
    for old_id, new_id in renames:
        mine = [r for r in rows if r["type_id"] == old_id and r["status"] in ACTIVE]
        if not mine:
            raise ValueError(f"rename {old_id}={new_id}: no code in use belongs to {old_id}")
        if new_id not in atlas.by_id:
            raise ValueError(f"rename {old_id}={new_id}: the atlas does not list {new_id}")
        if any(r["type_id"] == new_id and r["status"] in ACTIVE for r in rows):
            raise ValueError(f"rename {old_id}={new_id}: {new_id} has a code already")
        mine[0]["type_id"] = new_id
        report["renamed"].append((mine[0]["code"], old_id, new_id))
    top = {cls: 0 for cls, _ in CLASSES}
    for r in rows:
        top[r["class"]] = max(top[r["class"]], int(r["code"][2:]))
    code_of, moved = {}, []
    for r in rows:
        if r["status"] not in ACTIVE:
            continue
        t = atlas.by_id.get(r["type_id"])
        if t is None:                                         # the atlas no longer lists the type
            r["status"] = "withdrawn"
            report["retired"].append((r["code"], r["type_id"]))
        elif CLASS_OF[t["kind"]] != r["class"]:               # the type changed kind: its code names the wrong class
            r["status"] = "superseded"
            moved.append(r)
        else:
            code_of[r["type_id"]] = r["code"]
            report["kept"].append(r["code"])
    for t in atlas.types:                                     # the order of the atlas is the order of tracing
        if t["id"] in code_of:
            continue
        cls = CLASS_OF[t["kind"]]
        top[cls] += 1
        if top[cls] > LAST:
            raise ValueError(f"class {cls} is full: it holds {LAST} codes")
        code = f"{cls}{top[cls]:03d}"
        code_of[t["id"]] = code
        row = dict.fromkeys(FIELDS, "")
        row.update({"code": code, "class": cls, "type_id": t["id"], "status": "proposed", "assigned_on": date,
                    "atlas_issue": atlas.version,
                    "traced_at": " ".join(n["code"] for n in atlas.nodes if t["id"] in atlas.present(n))})
        rows.append(row)
        report["new"].append((code, t["id"]))
    for r in moved:
        r["superseded_by"] = code_of[r["type_id"]]
        report["reclassified"].append((r["code"], r["superseded_by"], r["type_id"]))
    for r in rows:
        if r["status"] in ACTIVE:
            r.update(describe(atlas, r["type_id"], code_of))
    rows.sort(key=lambda r: order(r["code"]))
    report["alike"] = look_alikes(atlas, code_of)
    report["top"] = top
    report["code_of"] = code_of
    return rows, report


def read_statuses(path):
    """The status of each information code, from a register with the columns code and status."""
    with open(path, encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        if not reader.fieldnames or not {"code", "status"} <= set(reader.fieldnames):
            raise ValueError(f"{path}: a register of information codes has the columns code and status")
        return {r["code"].strip(): (r["status"] or "").strip() for r in reader}


def closed_codes(atlas, statuses):
    """Information codes the atlas uses that the register does not give as defined: (code, status, family, plates)."""
    pairs = [(f["id"], c) for f in atlas.families for c in f["info_codes"]]
    pairs += [(r["family"], c) for n in atlas.nodes for r in n["families"] for c in r["info_codes"]]
    out = []
    for family, code in dict.fromkeys(pairs):
        status = statuses.get(code, UNKNOWN)
        if status != OPEN:
            plates = [n["code"] for n in atlas.nodes for r in n["families"] if r["family"] == family and code in r["info_codes"]]
            out.append((code, status, family, " ".join(plates)))
    return out


def story(atlas, code_of, statuses=None):
    """For each node and information code of a plate: the artifact types it draws on and those that gate it."""
    out = []
    for node in atlas.nodes:
        links = atlas.links(node)
        for row in node["families"]:
            fam = atlas.family[row["family"]]
            mine = [l for l in links if l["family"] == fam["id"]]
            parts = {role: " ".join(sorted({code_of[l["artifact"]] for l in mine if l["role"] == role}, key=order))
                     for role in ("need", "gate")}
            for info_code in row["info_codes"]:
                out.append({"node": node["code"], "label": node.get("label", ""), "where": row.get("where", ""),
                            "info_code": info_code, "family": fam["id"], "home": fam.get("home", ""),
                            "sources": parts["need"], "gates": parts["gate"],
                            "ic_status": "" if statuses is None else statuses.get(info_code, UNKNOWN)})
    return sorted(out, key=lambda r: (r["node"], r["info_code"], r["where"], r["family"]))


def tell(report, rows, atlas):
    """The lines of the report of a plan or of an application."""
    title = {r["code"]: r["title"] for r in rows}
    lines = [f"atlas {atlas.version}: {len(atlas.types)} artifact types. Register: {len(rows)} codes, "
             f"{sum(1 for r in rows if r['status'] in ACTIVE)} in use.",
             f"kept {len(report['kept'])}, new {len(report['new'])}, renamed {len(report['renamed'])}, "
             f"superseded by a change of class {len(report['reclassified'])}, withdrawn {len(report['retired'])}"]
    for code, ident in report["new"]:
        lines.append(f"  new         {code}  {ident}  {title[code]}")
    for code, old_id, new_id in report["renamed"]:
        lines.append(f"  renamed     {code}  {old_id} is now {new_id}")
    for code, successor, ident in report["reclassified"]:
        lines.append(f"  LOOK superseded  {code} by {successor}: {ident} changed kind, so its code names the wrong class")
    for code, ident in report["retired"]:
        lines.append(f"  LOOK withdrawn   {code}  the atlas no longer lists {ident}; the code is not used again")
    for group in report["alike"]:
        lines.append(f"  LOOK same role   {' '.join(group)}: same kind, same needs, same uses. One type or several?")
    for code, status, family, plates in report.get("closed") or []:
        lines.append(f"  LOOK information code {code}  family {family}, plates {plates or 'none'}: {status}")
    lines.append("highest number by class: " + ", ".join(f"{cls} {report['top'][cls]}" for cls, _ in CLASSES)
                 + f" (of {LAST} each)")
    return lines


def to_look_at(report):
    return bool(report["reclassified"] or report["retired"] or report["alike"] or report.get("closed"))


# ------------------------------------------------------------------ workbook view
def spreadsheet_library():
    try:
        import openpyxl
        return openpyxl
    except ImportError:
        raise ValueError("--xlsx needs the package openpyxl") from None


def write_xlsx(path, rows, atlas, report, date, issue, source, statuses=None):
    """A view of the register for reading in a spreadsheet. The CSV file stays the register."""
    spreadsheet_library()
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
    plain, bold, big = Font(name="Arial", size=10), Font(name="Arial", size=10, bold=True), Font(name="Arial", size=14, bold=True)
    fill, top = PatternFill("solid", fgColor="D9E1F2"), Alignment(vertical="top", wrap_text=True)
    wb = Workbook()
    wb.properties.creator = f"atlas_codes.py {TOOL_VERSION}"
    wb.properties.created = wb.properties.modified = datetime.datetime.fromisoformat(date)

    def table(name, head, body, widths):
        ws = wb.create_sheet(name)
        ws.append(head)
        for line in body:
            ws.append(line)
        for col, width in enumerate(widths, start=1):
            ws.column_dimensions[get_column_letter(col)].width = width
        for row in ws.iter_rows():
            for cell in row:
                cell.font, cell.alignment = (bold if cell.row == 1 else plain), top
                if cell.row == 1:
                    cell.fill = fill
        ws.freeze_panes = "B2"
        ws.auto_filter.ref = f"A1:{get_column_letter(len(head))}{max(len(body) + 1, 2)}"
        return ws

    n = max(len(rows) + 1, 2)
    table("Register",
          ["Code", "Class", "Title", "Kind", "How it is made", "Needs (codes)", "Needs if present (codes)",
           "Source for (families)", "Gate for (families)", "Information codes of those families (count, from the atlas)",
           "On plates (nodes)", "Safety-relevant", "Evolution", "Status", "Superseded by", "Assigned on",
           "Atlas issue", "Traced at (nodes)", "Atlas identifier", "Note"],
          [[r["code"], r["class"], r["title"], r["kind"], r["action"], r["needs"], r["needs_if_present"],
            r["source_for"], r["gate_for"], int(r["n_info_codes"]) if r["n_info_codes"] else None, r["plates"],
            r["safety"], r["evolution"], r["status"], r["superseded_by"], r["assigned_on"], r["atlas_issue"],
            r["traced_at"], r["type_id"], r["note"]] for r in rows],
          [9, 7, 44, 13, 60, 26, 30, 30, 30, 16, 18, 9, 10, 11, 11, 12, 8, 18, 14, 30])
    reg = f"Register!$B$2:$B${n}"
    st = f"Register!$N$2:$N${n}"
    table("Classes", ["Class", "Kind of artifact", "What belongs to it", "Codes", "In use", "Free numbers"],
          [[cls, kind, atlas.kinds.get(kind, ""), f"=COUNTIF({reg},A{i})",
            f'=COUNTIFS({reg},A{i},{st},"proposed")+COUNTIFS({reg},A{i},{st},"defined")', f"={LAST}-D{i}"]
           for i, (cls, kind) in enumerate(CLASSES, start=2)],
          [8, 18, 70, 9, 9, 13])
    closed = {} if statuses is None else {(family, code): status for code, status, family, _ in closed_codes(atlas, statuses)}
    table("Families", ["Family", "Name", "Information codes", "Count", "Published under", "S1000D information set",
                       "Information codes that the register does not give as defined"],
          [[f["id"], f.get("name", ""), " ".join(f["info_codes"]),
            f'=IF(C{i}="",0,LEN(C{i})-LEN(SUBSTITUTE(C{i}," ",""))+1)', f.get("home", ""),
            f.get("s1000d", {}).get("information_set", ""),
            "not checked" if statuses is None else
            "; ".join(f"{c}: {closed[(f['id'], c)]}" for c in f["info_codes"] if (f["id"], c) in closed)]
           for i, f in enumerate(atlas.families, start=2)],
          [12, 62, 60, 8, 15, 22, 46])
    tale = story(atlas, report["code_of"], statuses)
    table("Story", ["Node", "Node label", "Where", "Information code", "Family", "Published under",
                    "Sources (artifact codes)", "Gates (artifact codes)", "Sources (count)", "Gates (count)",
                    "Transformation (not assessed in this issue)", "Status of the information code in the register"],
          [[t["node"], t["label"], t["where"], t["info_code"], t["family"], t["home"], t["sources"], t["gates"],
            f'=IF(G{i}="",0,LEN(G{i})-LEN(SUBSTITUTE(G{i}," ",""))+1)',
            f'=IF(H{i}="",0,LEN(H{i})-LEN(SUBSTITUTE(H{i}," ",""))+1)', None,
            "not checked" if statuses is None else t["ic_status"]] for i, t in enumerate(tale, start=2)],
          [8, 34, 7, 12, 12, 11, 62, 30, 9, 9, 30, 30])
    links = [l for node in sorted(atlas.nodes, key=lambda x: x["code"]) for l in atlas.links(node)]
    title = {r["code"]: r["title"] for r in rows}
    table("Links", ["Node", "Family", "Information codes", "Where", "Role", "Gate state", "Origin", "Basis",
                    "Reference", "Artifact code", "Artifact title", "Note"],
          [[l["node"], l["family"], " ".join(l["info_codes"]), l["where"], l["role"], l["state"], l["origin"],
            l["basis"], l["ref"], report["code_of"][l["artifact"]], title[report["code_of"][l["artifact"]]], l["note"]]
           for l in links],
          [8, 12, 40, 7, 9, 22, 8, 10, 44, 9, 44, 60])

    ws = wb["Sheet"]
    ws.title = "README"
    m, k = max(len(tale) + 1, 2), max(len(links) + 1, 2)
    lines = [
        ("ATLAS — codes of the types of engineering artifacts", None),
        (None, None),
        ("Document", f"{DOC_ID}, register view"),
        ("Issue", issue),
        ("Date", date),
        ("Status", "A proposal: not ratified, not audited."),
        ("Purpose, in the owner's words", "«assegnare dei codici ai tipi di artefatti di ingegneria che costruiscono la storia "
         "del nodo e ne sono la sorgente dell'informazione e ne suggeriscono il metodo di trasformazione»"),
        ("What a code is", "Two letters for the class and three digits in the order of tracing, for example AN006. A code names a "
         "type of artifact, never the artifact of one aircraft. Node and code together name the artifact of a node, as node "
         "and information code together name a data module."),
        ("A view, not the register", "The register is the CSV file. The tool writes this workbook from it. Nothing typed here is read back."),
        (None, None),
        ("Sheets", None),
        ("Register", "One row for each code: what the type is, how it is made, what it needs, what it feeds, its status."),
        ("Classes", "The classes of the code and how many numbers each has used."),
        ("Families", "The families of information codes of the atlas, to read the columns that name them."),
        ("Story", "One row for each node and information code of a plate: the artifact types it draws on (sources) and those "
         "that must reach a state before it is released (gates)."),
        ("Links", "Every direct link of the plates, with its basis: S1000D, PROFILE or PRACTICE."),
        (None, None),
        ("Figures (by formula)", None),
        ("Codes in the register", f"=COUNTA(Register!A2:A{n})"),
        ("Codes with the status proposed", f'=COUNTIF({st},"proposed")'),
        ("Codes with the status defined", f'=COUNTIF({st},"defined")'),
        ("Codes with the status superseded", f'=COUNTIF({st},"superseded")'),
        ("Codes with the status withdrawn", f'=COUNTIF({st},"withdrawn")'),
        ("Safety-relevant types", f'=COUNTIF(Register!$L$2:$L${n},"yes")'),
        ("Node and information code pairs with a story", f"=COUNTA(Story!D2:D{m})"),
        ("Direct links", f"=COUNTA(Links!A2:A{k})"),
        ("Pairs whose information code the register does not give as defined",
         "not checked: no register of information codes was given" if statuses is None else
         f'=COUNTA(Story!L2:L{m})-COUNTIF(Story!L2:L{m},"{OPEN}")'),
        (None, None),
        ("Statuses", None),
        ("proposed", "Traced and coded by the author of the issue. Waits for the owner."),
        ("defined", "Accepted by the owner."),
        ("superseded", "Replaced by the code named in the column Superseded by. Kept for the record."),
        ("withdrawn", "No longer a type of the atlas. The code is not used again."),
        (None, None),
        ("Planes", "Plane 1, the standard: the information codes, the node codes and the references to S1000D. "
         "Plane 2, the owner's rules: the letters I and O are not used in a code. "
         "Plane 3, proposals to be ratified: the form of the code, the classes, the types, their needs and their links."),
        ("Limits", "The types, their needs and their links come from the atlas source and are proposals of its author; a link "
         "with the basis PRACTICE has no source yet. The column Transformation is empty on purpose: how what an "
         "artifact holds becomes what a data module says is studied node by node and is not assessed in this issue. "
         "The information codes are those the atlas names; the last column of the sheet Story gives the status that the "
         "owner's register of information codes records for each, where that register was given to the tool. "
         "Of S1000D this workbook carries codes, chapter references, element names and the short names of nodes."),
        ("Source", f"atlas source, version {atlas.version}, SHA-256 {source}"),
        ("Tool", f"atlas_codes.py {TOOL_VERSION}"),
    ]
    for i, (a, b) in enumerate(lines, start=1):
        ws.cell(row=i, column=1, value=a).font = big if i == 1 else bold
        cell = ws.cell(row=i, column=2, value=b)
        cell.font, cell.alignment = plain, Alignment(vertical="top", wrap_text=True, horizontal="left")
        ws.cell(row=i, column=1).alignment = top
    ws.column_dimensions["A"].width, ws.column_dimensions["B"].width = 44, 100
    wb.active = 0
    wb.save(path)


# ------------------------------------------------------------------ command line
def main(argv=None):
    parser = argparse.ArgumentParser(description="Codes for the artifact types of the ATLAS.")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("plan", "apply"):
        p = sub.add_parser(name)
        p.add_argument("--atlas", required=True)
        p.add_argument("--register")
        p.add_argument("--rename", action="append", default=[], metavar="OLD_ID=NEW_ID")
        p.add_argument("--info-codes", dest="info_codes", metavar="CODES.csv")
        p.add_argument("--date", required=name == "apply")
        if name == "apply":
            p.add_argument("--out", required=True)
            p.add_argument("--xlsx")
            p.add_argument("--issue")
    sub.add_parser("check").add_argument("register")
    args = parser.parse_args(argv)
    try:
        if args.command == "check":
            problems = check_rows(read_register(args.register))
            print("\n".join(problems) if problems else f"{args.register}: accepted")
            return 1 if problems else 0
        atlas = load_atlas(args.atlas)
        old = read_register(args.register) if args.register else []
        renames = []
        for pair in args.rename:
            if pair.count("=") != 1 or not all(pair.split("=")):
                raise ValueError(f"--rename takes OLD_ID=NEW_ID, not {pair!r}")
            renames.append(tuple(pair.split("=")))
        statuses = read_statuses(args.info_codes) if args.info_codes else None
        rows, report = build(atlas, old, args.date or datetime.date.today().isoformat(), renames)
        report["closed"] = None if statuses is None else closed_codes(atlas, statuses)
        print("\n".join(tell(report, rows, atlas)))
        if args.command == "plan":
            print("plan only: nothing written")
            return 1 if to_look_at(report) else 0
        if args.xlsx and not args.issue:
            raise ValueError("--xlsx needs --issue, the issue of the register that the view shows")
        for target in (args.out, args.xlsx):
            if target and os.path.exists(target):
                raise ValueError(f"{target} exists; apply never writes over a file")
        if args.xlsx:
            spreadsheet_library()                             # before anything is written
        with open(args.out, "x", encoding="utf-8", newline="") as fh:
            fh.write(csv_text(rows))
        if args.xlsx:
            write_xlsx(args.xlsx, rows, atlas, report, args.date, args.issue, sha(args.atlas), statuses)
        print(f"written: {args.out}" + (f" and {args.xlsx}" if args.xlsx else ""))
        return 1 if to_look_at(report) else 0
    except (ValueError, OSError) as err:
        print(f"not done: {err}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
