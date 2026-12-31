#!/usr/bin/env python3
"""ATLAS build tool: checks the source file of the atlas and generates its plates.

Standard library only. The source (atlas.json) is the single source of truth; the page
of every studied node, the page of every system, the list of systems, the catalogue and
the flat table of links are generated from it.

A plate may follow an archetype and then states only where it differs. A family may say
once what holds for every node that states nothing else. The tool writes every plate out
in full before it checks or generates anything.

    python atlas_build.py check  atlas.json [--info-codes FILE]
    python atlas_build.py plan   atlas.json [--codes REGISTER.csv]
    python atlas_build.py apply  atlas.json [--codes REGISTER.csv] --out DIR [--replace]
    python atlas_build.py verify atlas.json [--codes REGISTER.csv] --out DIR
    python atlas_build.py query  atlas.json node CODE | system CODE | artifact ID | family ID | archetype ID | order CODE | shared
    python atlas_build.py stats  atlas.json
    python atlas_build.py fmt    atlas.json [--write]

check   validates the source; with --info-codes it also checks every information code
        against a list (a text or CSV file whose first column holds the codes). When the
        list has the columns code and status, a code whose status is not "defined" is a
        finding too.
plan    lists the files that apply would write, with size and SHA-256. Writes nothing.
apply   writes those files into a directory that does not exist yet or is empty. With
        --replace it writes over the files that it generated before; it deletes nothing,
        a file that it does not generate is reported, and a file of another origin that
        stands where a page would go stops the run before anything is written.
verify  compares an existing directory with what apply would write.
query   answers the questions the atlas is built for.
stats   measures how much of each plate comes from the common rules, how much of the
        standard's list is studied, and who places the families: the plates, the
        archetypes or the families themselves.
fmt     prints the source in its canonical layout; --write replaces the file.
--codes names the register of artifact codes (ATLAS-ART-001). The generated files then
        show the code of each artifact type beside its identifier.

Exit status: 0 done and no finding; 1 a finding or a difference; 2 wrong call.
Run on Linux with Python 3.11, 3.12 and 3.13; not tried on Windows or macOS.
"""
import argparse
import copy
import csv
import hashlib
import io
import json
import os
import re
import sys

TOOL_VERSION = "0.6.0"
NATURES = ("structure", "system", "equipment", "product")
READ_LEVELS = ("content", "title", "indirect")
CODE = re.compile(r"^[0-9A-Z]{3}$")                       # three characters; the codes for software begin with a letter
TOKEN = re.compile(r"^[0-9A-Z]{3}$")                      # a code, or a pattern in which X and Y stand for any character
LITERAL = ("00X", "00Y")                                 # codes of the standard that end in a pattern letter: read as codes, never as patterns
OPEN_STATUS = "defined"                                  # status of an information code that new work may use


def named_by(code, tokens):
    """True when a chapter's tokens name the code: the code itself, or a pattern such as 2YY or 25Y."""
    return any(tok == code or (tok not in LITERAL and len(tok) == len(code) and all(t in "XY" or t == c for t, c in zip(tok, code)))
               for tok in tokens)
NODE = re.compile(r"^[0-9A-Z]?[0-9A-Z]{2}-[0-9A-Z]{2}$")     # system code of two characters, or three with a material item category code in front
SYSTEM = re.compile(r"^[0-9A-Z]?[0-9A-Z]{2}$")
TABLE_REF = re.compile(r"^Chap [0-9]+(\.[0-9]+)*, Table [0-9]+$")   # where the standard lists a system: the plates name their table in the same words
ARCHETYPE = re.compile(r"^ARC-[A-Z]{2,12}$")
PLACES = ("families", "not_applicable", "undecided")       # the three ways to place a family: applied, not applicable, undecided
SAID = {"families": "publishes", "not_applicable": "not applicable", "undecided": "undecided"}


# ------------------------------------------------------------------ source
def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def dumps(value, indent=0, width=260):
    """Canonical layout: a value that fits on one line stays on one line."""
    flat = json.dumps(value, ensure_ascii=False)
    if not isinstance(value, (dict, list)) or len(flat) + indent <= width or not value:
        return flat
    pad, inner = " " * indent, " " * (indent + 1)
    if isinstance(value, dict):
        rows = [f"{inner}{json.dumps(k, ensure_ascii=False)}: {dumps(v, indent + 1, width)}" for k, v in value.items()]
        return "{\n" + ",\n".join(rows) + "\n" + pad + "}"
    return "[\n" + ",\n".join(inner + dumps(v, indent + 1, width) for v in value) + "\n" + pad + "]"


def canonical(atlas):
    return dumps(atlas) + "\n"


def sha(data):
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------- resolving
class Resolved(dict):
    """A source in which every plate is written out in full."""


def placed(holder):
    """family -> (place, entry) for what a plate or an archetype states itself. The first statement about a family is the one used."""
    out = {}
    for place in PLACES:
        for entry in holder.get(place) or []:
            out.setdefault(entry.get("family"), (place, entry))
    return out


def family_default(family):
    """(place, entry) that a family states for every node that says nothing else, or None."""
    d = family.get("default")
    if isinstance(d, dict) and len(d) == 1:
        if d.get("not_applicable"):
            return "not_applicable", {"family": family["id"], "why": d["not_applicable"]}
        if d.get("undecided"):
            return "undecided", {"family": family["id"], "question": d["undecided"]}
    return None


def resolve(atlas):
    """The source with every plate written out in full. For each family the plate's own statement counts first, then that of its
    archetype, then that of the family. Every entry says where it comes from. A resolved source is returned as it is."""
    if isinstance(atlas, Resolved):
        return atlas
    out = Resolved(copy.deepcopy(atlas))
    archetypes = {}
    for x in out.get("archetypes") or []:
        archetypes.setdefault(x.get("id"), x)
    families = out.get("families") or []
    known = {f["id"] for f in families}
    for node in out.get("nodes") or []:
        own, below = placed(node), placed(archetypes.get(node.get("archetype"), {}))
        full = {place: [] for place in PLACES}
        for fam in families:
            for origin, found in (("plate", own.get(fam["id"])), ("archetype", below.get(fam["id"])), ("family", family_default(fam))):
                if found:
                    full[found[0]].append(dict(found[1], origin=origin))
                    break
        for fid, (place, entry) in own.items():               # a statement about a family that the source does not know stays, so that whoever reads the plates can name it
            if fid not in known:
                full[place].append(dict(entry, origin="plate"))
        node.update(full)
    return out


# ------------------------------------------------------------------- model
class Model:
    """The source with its look-up tables. Holds no judgement of its own."""

    def __init__(self, atlas):
        self.a = atlas
        self.types = {t["id"]: t for t in atlas.get("artifact_types", [])}
        self.families = {f["id"]: f for f in atlas.get("families", [])}
        self.nodes = {n["code"]: n for n in atlas.get("nodes", [])}
        self.archetypes = {}
        for x in atlas.get("archetypes") or []:
            self.archetypes.setdefault(x.get("id", ""), x)        # an archetype named twice is a finding; the first one is used
        self.patterns = atlas.get("evolution_patterns", {})
        self.systems = {}
        for s in atlas.get("sns", {}).get("systems") or []:
            self.systems.setdefault(s.get("code", ""), s)          # a system listed twice is a finding; the first entry is the one used
        self.read_only = {x.get("code", ""): x for x in atlas.get("without_plate") or []}   # sections that were read and have no plate, with the reason

    def followers(self, archetype):
        """The plates that follow an archetype."""
        return [c for c in sorted(self.nodes) if self.nodes[c].get("archetype") == archetype]

    def listed(self, code):
        """The tables of the standard's list that name this section."""
        system = self.systems.get(code.split("-")[0])
        return [t for t in system.get("tables") or [] if code in t.get("sections", [])] if system else []

    def studied(self, table):
        """The sections of a table that have a plate. A plate belongs to the table that it names."""
        return [c for c in table.get("sections", []) if c in self.nodes and self.nodes[c].get("sns") == table.get("ref")]

    def coverage(self):
        """(sections in the list, sections with a plate, systems with at least one plate)"""
        total, done, systems = 0, 0, []
        for sc in sorted(self.systems):
            tables = self.systems[sc].get("tables") or []
            studied = {c for t in tables for c in self.studied(t)}
            total += len({c for t in tables for c in t.get("sections", [])})
            done += len(studied)
            if studied:
                systems.append(sc)
        return total, done, systems

    def edges(self, ident, present=None):
        """What an artifact type needs: always, plus the optional needs that are present."""
        t = self.types[ident]
        optional = [x for x in t.get("needs_if_present", []) if present is None or x in present]
        return list(t.get("needs", [])) + optional

    def closure(self, start):
        """The start set with everything it needs; optional needs bring nothing new in."""
        seen, todo = set(), sorted(start)
        while todo:
            x = todo.pop()
            if x in seen or x not in self.types:
                continue
            seen.add(x)
            todo.extend(self.types[x].get("needs", []))
        return seen

    def order(self, present):
        """Order of creation: an artifact comes after everything it needs. Ties by identifier."""
        depth = {}

        def d(x, trail=()):
            if x in depth:
                return depth[x]
            if x in trail:
                raise ValueError("cycle: " + " > ".join(trail + (x,)))
            depth[x] = 1 + max([d(y, trail + (x,)) for y in self.edges(x, present) if y in present], default=0)
            return depth[x]
        for x in sorted(present):
            d(x)
        return sorted(present, key=lambda x: (depth[x], x))

    def plate(self, code):
        """Everything a plate shows, computed from the rules and the node's own entries."""
        node = self.nodes[code]
        links = []                                    # (family, artifact, role, state, origin, basis, ref, note)
        for row in node["families"]:
            fam = self.families[row["family"]]
            for n in fam["needs"]:
                links.append((fam["id"], n["artifact"], "need", "", "rule", n["basis"], n.get("ref", ""), n.get("note", "")))
            for g in fam["gates"]:
                links.append((fam["id"], g["artifact"], "gate", g["state"], "rule", g["basis"], g.get("ref", ""), g.get("note", "")))
        evidence = []
        for add in node.get("adds", []):
            if not add["for"]:
                evidence.append(add["artifact"])
            for fam in add["for"]:
                links.append((fam, add["artifact"], "need", "", "plate", add["basis"], add.get("ref", ""), add["why"]))
        from_rules = self.closure({l[1] for l in links if l[4] == "rule"})
        present = self.closure({l[1] for l in links} | set(evidence))
        return {"node": node, "links": links, "present": present, "order": self.order(present),
                "from_rules": from_rules, "evidence": evidence}

    def stats(self, code):
        p = self.plate(code)
        rule = sum(1 for l in p["links"] if l[4] == "rule")
        own = sum(1 for l in p["links"] if l[4] == "plate")
        return {"links_rule": rule, "links_plate": own, "evidence_only": len(p["evidence"]),
                "share_links": rule / (rule + own + len(p["evidence"])) if rule + own else 0.0,
                "artifacts": len(p["present"]), "artifacts_rule": len(p["present"] & p["from_rules"]),
                "share_artifacts": len(p["present"] & p["from_rules"]) / len(p["present"]) if p["present"] else 0.0}


# -------------------------------------------------------------- validation
def stated_findings(label, holder, m, locations, missing=()):
    """Findings on what a plate or an archetype states about the families. The families that nothing places come from the caller."""
    out = []
    stated = [e.get("family") for place in PLACES for e in holder.get(place) or []]
    for fam in sorted(set(stated), key=str):
        if fam not in m.families:
            out.append(f"V03 {label}: unknown family '{fam}'")
        if stated.count(fam) > 1:
            out.append(f"V07 {label}: family {fam} appears more than once")
    for fam in missing:
        out.append(f"V07 {label}: family {fam} is neither applied, nor not applicable, nor undecided")
    for r in holder.get("not_applicable") or []:
        if not r.get("why"):
            out.append(f"V07 {label}: {r['family']} is not applicable without a reason")
    for r in holder.get("undecided") or []:
        if not r.get("question"):
            out.append(f"V07 {label}: {r['family']} is undecided without a question")
    for r in holder.get("families") or []:
        fam = m.families.get(r["family"])
        if r.get("where") not in locations:
            out.append(f"V04 {label}: {r['family']} has no known item location")
        if not r.get("info_codes"):
            out.append(f"V04 {label}: {r['family']} is applied with no information code")
        for c in r.get("info_codes") or []:
            if fam and c not in fam["info_codes"]:
                out.append(f"V04 {label}: information code {c} is not a code of {r['family']}")
    return out


def validate(atlas, known_codes=None):
    """Findings as text, in a fixed order. An empty list means the source holds together. It reads the source as it is written."""
    out = []
    if isinstance(atlas, Resolved):
        raise ValueError("validate reads the source as it is written, not its resolved form")
    for key in ("atlas", "method_rules", "bases", "kinds", "evolution_patterns", "item_locations", "artifact_types", "families", "archetypes", "nodes", "profiles", "sns", "without_plate"):
        if key not in atlas:
            out.append(f"V01 source: section '{key}' is missing")
    if out:
        return out
    source, atlas = atlas, resolve(atlas)
    m = Model(atlas)
    for label, items, key in (("artifact type", atlas["artifact_types"], "id"), ("family", atlas["families"], "id"), ("archetype", atlas["archetypes"], "id"),
                              ("node", atlas["nodes"], "code"), ("rule", atlas["method_rules"], "id")):
        seen = set()
        for it in items:
            if it[key] in seen:
                out.append(f"V02 {label} {it[key]}: identifier used twice")
            seen.add(it[key])
    bases, kinds = atlas["bases"], atlas["kinds"]

    def state_ok(artifact, state):
        return artifact in m.types and state in m.patterns.get(m.types[artifact]["evolution"], [])

    for t in atlas["artifact_types"]:
        if t["kind"] not in kinds:
            out.append(f"V03 artifact type {t['id']}: unknown kind '{t['kind']}'")
        if t["evolution"] not in m.patterns:
            out.append(f"V03 artifact type {t['id']}: unknown evolution pattern '{t['evolution']}'")
        for x in t.get("needs", []) + t.get("needs_if_present", []):
            if x not in m.types:
                out.append(f"V03 artifact type {t['id']}: needs unknown '{x}'")
        if set(t.get("needs", [])) & set(t.get("needs_if_present", [])):
            out.append(f"V03 artifact type {t['id']}: the same need is listed as required and as optional")
        if not t.get("name") or not t.get("action"):
            out.append(f"V03 artifact type {t['id']}: name or action is empty")
    if not any(f.startswith("V03") for f in out):
        try:
            m.order(set(m.types))
        except ValueError as e:
            out.append(f"V05 artifact types: {e}")
    for f in atlas["families"]:
        fid = f["id"]
        if not f["needs"] or not f["gates"]:
            out.append(f"V10 family {fid}: no need or no gate")
        names = [n["artifact"] for n in f["needs"]]
        if len(names) != len(set(names)):
            out.append(f"V10 family {fid}: an artifact is listed twice among the needs")
        for n in f["needs"] + f["gates"]:
            if n["artifact"] not in m.types:
                out.append(f"V03 family {fid}: unknown artifact '{n['artifact']}'")
            if n["basis"] not in bases:
                out.append(f"V03 family {fid}: unknown basis '{n['basis']}' on {n['artifact']}")
            if n["basis"] != "PRACTICE" and not n.get("ref"):
                out.append(f"V03 family {fid}: basis {n['basis']} on {n['artifact']} has no reference")
        for g in f["gates"]:
            if g["artifact"] in m.types and not state_ok(g["artifact"], g["state"]):
                out.append(f"V03 family {fid}: gate state '{g['state']}' is not a state of {g['artifact']}")
        if len(f["info_codes"]) != len(set(f["info_codes"])) or not f["info_codes"]:
            out.append(f"V04 family {fid}: information codes empty or repeated")
        for c in f["info_codes"]:
            if not CODE.match(c):
                out.append(f"V04 family {fid}: '{c}' is not an information code")
            elif known_codes is not None and c not in known_codes:
                out.append(f"V04 family {fid}: information code {c} is not in the list given")
            elif isinstance(known_codes, dict) and known_codes[c] not in ("", OPEN_STATUS):
                out.append(f"V13 family {fid}: information code {c} has the status '{known_codes[c]}' in the list given")
        for tok in f["s1000d"]["codes_named_there"]:
            if not TOKEN.match(tok):
                out.append(f"V04 family {fid}: '{tok}' is neither an information code nor a pattern of one")
        safe = [n["artifact"] for n in f["needs"] + f["gates"] if m.types.get(n["artifact"], {}).get("safety")]
        if not safe and not f.get("safety_note"):
            out.append(f"V06 family {fid}: Safety First: no safety-relevant need or gate, and no note that says why")
    all_families = set(m.families)
    for f in atlas["families"]:
        if "default" in f and family_default(f) is None:
            out.append(f"V14 family {f['id']}: a default says in words either why the family is not applicable elsewhere, or which question is open")
    for x in atlas["archetypes"]:
        aid = x.get("id", "")
        if not ARCHETYPE.match(aid):
            out.append(f"V14 archetype '{aid}': not an identifier of the form ARC-NAME")
        if not x.get("name") or not x.get("what"):
            out.append(f"V14 archetype {aid}: name or description missing")
        if x.get("drawn_from") and x["drawn_from"] not in m.nodes:
            out.append(f"V14 archetype {aid}: drawn from {x['drawn_from']}, which has no plate")
        out += stated_findings(f"archetype {aid}", x, m, atlas["item_locations"])
        if not placed(x):
            out.append(f"V14 archetype {aid}: places no family")
        for fid, own in placed(x).items():
            if fid in m.families and own == family_default(m.families[fid]):
                out.append(f"V14 archetype {aid}: {fid} says what the family says for every node")
        if not m.followers(aid):
            out.append(f"V14 archetype {aid}: no plate follows it")
    for src, n in zip(source["nodes"], atlas["nodes"]):
        code = n["code"]
        if not NODE.match(code):
            out.append(f"V12 node {code}: not an SNS code of the form SS-UU or MSS-UU")
        if n.get("nature") not in NATURES or not n.get("label"):
            out.append(f"V12 node {code}: nature or label missing")
        applied = [r["family"] for r in n["families"]]
        listed = applied + [r["family"] for r in n["not_applicable"]] + [r["family"] for r in n["undecided"]]
        out += stated_findings(f"node {code}", src, m, atlas["item_locations"], sorted(all_families - set(listed)))
        aid = src.get("archetype")
        if aid is not None and aid not in m.archetypes:
            out.append(f"V14 node {code}: follows '{aid}', which is not an archetype")
        below = placed(m.archetypes.get(aid, {}))
        for fid, own in placed(src).items():
            other = below.get(fid) or (family_default(m.families[fid]) if fid in m.families else None)
            if own == other:
                out.append(f"V14 node {code}: {fid} is stated on the plate and says what the plate gets anyway from its {'archetype' if fid in below else 'family'}")
        for add in n.get("adds", []):
            art = add["artifact"]
            if art not in m.types:
                out.append(f"V03 node {code}: adds unknown artifact '{art}'")
                continue
            if not add.get("why"):
                out.append(f"V09 node {code}: {art} is added without a reason")
            if add["basis"] not in bases:
                out.append(f"V03 node {code}: unknown basis '{add['basis']}' on {art}")
            elif add["basis"] != "PRACTICE" and not add.get("ref"):
                out.append(f"V03 node {code}: basis {add['basis']} on {art} has no reference")
            for fam in add["for"]:
                if fam not in applied:
                    out.append(f"V09 node {code}: {art} is added for {fam}, which is not applied on this plate")
                elif art in [x["artifact"] for x in m.families[fam]["needs"]]:
                    out.append(f"V09 node {code}: {art} is added for {fam}, which already needs it by rule")
        if any(f.startswith(("V03", "V05")) for f in out):
            continue
        p = m.plate(code)
        for art in p["evidence"]:
            users = [x for x in p["present"] if art in m.edges(x, p["present"])]
            if not users:
                out.append(f"V09 node {code}: {art} is added as evidence but nothing on the plate uses it")
        for s in n.get("shared", []):
            if s["artifact"] not in p["present"]:
                out.append(f"V08 node {code}: shares {s['artifact']}, which is not on this plate")
            if not NODE.match(s["with"]) or s["with"] == code:
                out.append(f"V08 node {code}: shares {s['artifact']} with '{s['with']}', which is not another node")
            other = m.nodes.get(s["with"])
            if other and not any(o["artifact"] == s["artifact"] and o["with"] == code for o in other.get("shared", [])):
                out.append(f"V08 node {code}: shares {s['artifact']} with {s['with']}, but plate {s['with']} does not say the same")
    sns = atlas["sns"]
    for key in ("standard", "scope", "carried", "systems"):
        if not sns.get(key):
            out.append(f"V12 list of systems: '{key}' is missing or empty")
    listed_systems = set()
    for s in sns.get("systems") or []:
        sc = s.get("code", "")
        if not SYSTEM.match(sc):
            out.append(f"V12 system '{sc}': not a system code")
            continue
        if sc in listed_systems:
            out.append(f"V12 system {sc}: listed twice")
        listed_systems.add(sc)
        if not s.get("tables"):
            out.append(f"V12 system {sc}: no table")
        one = rf"{re.escape(sc)}-[0-9A-Z]{{2}}"
        span = re.compile(rf"^{one}( to {one})?( and {one}( to {one})?)*$")
        refs = set()
        for t in s.get("tables") or []:
            ref = t.get("ref", "")
            if not TABLE_REF.match(ref):
                out.append(f"V12 system {sc}: '{ref}' is not a chapter and a table")
            if ref in refs:
                out.append(f"V12 system {sc}: {ref} listed twice")
            refs.add(ref)
            if not t.get("name"):
                out.append(f"V12 system {sc}, {ref}: the name is empty")
            sections = t.get("sections", [])
            for c in sections:
                if not NODE.match(c) or c.split("-")[0] != sc:
                    out.append(f"V12 system {sc}, {ref}: '{c}' is not a section of this system")
            if sorted(set(sections)) != sections:
                out.append(f"V12 system {sc}, {ref}: the sections are not in order, or one is listed twice")
            for key in ("ranges", "project", "reserved"):
                for x in t.get(key, []):
                    if not span.match(x):
                        out.append(f"V12 system {sc}, {ref}: '{x}' under '{key}' is not a section or a range of this system")
                    elif x in sections:
                        out.append(f"V12 system {sc}, {ref}: {x} is a section and stands under '{key}' too")
    for n in atlas["nodes"]:
        code = n["code"]
        tables = m.listed(code)
        if not tables:
            out.append(f"V12 node {code}: not a section in the standard's list")
        elif n.get("sns") not in [t.get("ref") for t in tables]:
            out.append(f"V12 node {code}: names '{n.get('sns')}', and the list has it in {' and '.join(t.get('ref', '') for t in tables)}")
        for s in n.get("shared", []):
            if NODE.match(s["with"]) and s["with"] != code and not m.listed(s["with"]):
                out.append(f"V12 node {code}: shares {s['artifact']} with {s['with']}, which is not a section in the standard's list")
    seen = set()
    for x in atlas["without_plate"]:
        code = x.get("code", "")
        if code in seen:
            out.append(f"V13 section {code}: listed twice among the sections without a plate")
        seen.add(code)
        if not m.listed(code):
            out.append(f"V13 section '{code}': without a plate, and not a section in the standard's list")
        if code in m.nodes:
            out.append(f"V13 section {code}: has a plate and is listed among the sections without one")
        if not x.get("why"):
            out.append(f"V13 section {code}: without a plate, and no reason is given")
    profile_keys = set()
    for prof in atlas["profiles"]:
        for e in prof["entries"]:
            where = f"V11 profile {prof['id']}: {e.get('ref')}"
            if e["artifact"] not in m.types:
                out.append(f"{where}: unknown artifact '{e['artifact']}'")
            if SYSTEM.match(e["node"]):                      # an entry may hold for every plate of one system
                if e["node"] not in m.systems:
                    out.append(f"{where}: system {e['node']} is not in the standard's list")
            elif e["node"] != "*" and e["node"] not in m.nodes:
                out.append(f"{where}: node {e['node']} has no plate")
            if e["read"] not in READ_LEVELS:
                out.append(f"{where}: reading level '{e['read']}' unknown")
            if not e.get("ref") or not e.get("title"):
                out.append(f"{where}: reference or title missing")
            if e.get("family"):
                fam = m.families.get(e["family"])
                if fam is None:
                    out.append(f"{where}: unknown family '{e['family']}'")
                elif not any(x["artifact"] == e["artifact"] and x["basis"] == "PROFILE" for x in fam["needs"] + fam["gates"]):
                    out.append(f"{where}: family {e['family']} has no link to {e['artifact']} that rests on a profile")
            profile_keys.add((e["artifact"], e["node"]))
    if atlas["profiles"] and not any(f.startswith("V03") for f in out):
        for n in atlas["nodes"]:
            wanted = {(a["artifact"]) for a in n.get("adds", []) if a["basis"] == "PROFILE"}
            for r in n["families"]:
                fam = m.families[r["family"]]
                wanted |= {x["artifact"] for x in fam["needs"] + fam["gates"] if x["basis"] == "PROFILE"}
            for art in sorted(wanted):
                if not {(art, n["code"]), (art, system_of(n["code"])), (art, "*")} & profile_keys:
                    out.append(f"V11 node {n['code']}: {art} rests on a profile, and no profile has an entry for it")
    return out


def notes(atlas):
    """Remarks that are not findings."""
    atlas = resolve(atlas)
    m = Model(atlas)
    used = set()
    for code in m.nodes:
        used |= m.plate(code)["present"]
    unused = sorted(set(m.types) - used)
    return [f"artifact types on no plate of this issue: {', '.join(unused) or 'none'}"]


def read_codes(path):
    """Information codes of a list, each with its status. A plain list of codes gives no status."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = [row for row in csv.reader(f) if row]
    head = [h.strip().lower() for h in rows[0]] if rows else []
    if "code" in head and "status" in head:
        ci, si = head.index("code"), head.index("status")
        return {r[ci].strip(): r[si].strip() for r in rows[1:] if len(r) > max(ci, si) and CODE.match(r[ci].strip())}
    return {r[0].strip(): "" for r in rows if CODE.match(r[0].strip())}


def read_artifact_codes(path):
    """Artifact type -> code in use, from the register of artifact codes (ATLAS-ART-001)."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or not {"code", "type_id", "status"} <= set(reader.fieldnames):
            raise ValueError("a register of artifact codes has the columns code, type_id and status")
        return {r["type_id"].strip(): r["code"].strip() for r in reader if r["status"].strip() in ("proposed", "defined")}


def coded(codes, ident):
    """The identifier of an artifact type, with its code in front when a register of codes was given."""
    return f"{codes[ident]} {ident}" if codes else ident


# --------------------------------------------------------------- rendering
METHOD_FROM_PAGES = "../METHOD.md"   # the page of the method, seen from the folder of the pages; a node page stands one folder deeper


def system_of(code):
    """The system of a node: the part of its code before the hyphen."""
    return code.split("-")[0]


def page_of(code):
    """Path of the page of a node, counted from the folder of the pages."""
    return f"{system_of(code)}/{code}.md"


def system_page(system):
    return f"{system}/README.md"


def system_names(system):
    """The names that the standard gives to a system: one for each of its tables."""
    names = []
    for t in system["tables"]:
        if t["name"] not in names:
            names.append(t["name"])
    return " / ".join(names)


def refs_text(tables):
    """'Chap 8.2.5, Table 40', or 'Chap 8.2.5, Tables 54, 55, 56 and 57' when the tables stand in one chapter."""
    refs = [t["ref"] for t in tables]
    chapters = {r.split(", Table ")[0] for r in refs}
    if len(refs) == 1 or len(chapters) != 1:
        return "; ".join(refs)
    numbers = [r.split(", Table ")[1] for r in refs]
    return f"{chapters.pop()}, Tables {', '.join(numbers[:-1])} and {numbers[-1]}"


def scope_text(node):
    """For which nodes an entry of a profile holds: any node, every node of one system, or one node."""
    return "any" if node == "*" else f"system {node}" if SYSTEM.match(node) else node


def home_of(family, code):
    """Where the data modules of a family stand for a node: "node", or the generic system that they are published under.
    On a page of that system itself they stand at the node."""
    home = family.get("home", "node")
    return "node" if home == "node" or system_of(code) == home else home


def esc(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "| " + " | ".join("---" for _ in head) + " |"]
    out += ["| " + " | ".join(esc(c) for c in row) + " |" for row in rows]
    return "\n".join(out)


def heading(title, nav=""):
    """Title of a page and its line of links. The content follows at once."""
    return f"# {title}\n\n" + (nav + "\n" if nav else "")


def control(doc_id, atlas, source_sha, extra=(), codes_sha=""):
    """The table that identifies the list of systems and the catalogue. It closes the page, so that a reader meets the content first.
    These two pages name the issue of the atlas and change with every issue."""
    a = atlas["atlas"]
    register = f" Artifact codes from the register of ATLAS-ART-001 (SHA-256 {codes_sha[:16]}…)." if codes_sha else ""
    rows = [("Document ID", doc_id), ("Version", a["version"]), ("Date", a["date"]), ("Status", a["status"]),
            ("Generated", f"by atlas_build.py {TOOL_VERSION} from atlas.json (SHA-256 {source_sha[:16]}…).{register} Do not edit by hand: change the source and build again.")]
    return "## Document control\n\n" + table(("Field", "Value"), rows + list(extra)) + "\n"


def control_of_page(doc_id, body, extra=()):
    """The table that closes the page of a system or of a node. It names the page by a digest of the text above it, and names
    neither the issue of the atlas nor the version of the tool: such a page changes only when its content does."""
    rows = [("Document ID", doc_id),
            ("Version", f"content {sha(body)[:16]}: the first 16 characters of the SHA-256 of the text above this heading. "
                        "The issue of the atlas and its date stand in the list of systems."),
            ("Status", "Proposed. Not ratified, not audited."),
            ("Generated", "by atlas_build.py from atlas.json. Do not edit by hand: change the source and build again.")]
    return "## Document control\n\n" + table(("Field", "Value"), rows + list(extra)) + "\n"


def own_questions(node):
    """The questions that the plate itself asks. A question of its archetype or of a family is asked once, for all plates."""
    return [r for r in node["undecided"] if r["origin"] == "plate"]


def count(k, one, many):
    """A number with its noun: 1 family, 2 families."""
    return f"{k} {one if k == 1 else many}"


def basis_text(basis, ref):
    return basis + (f": {ref}" if ref else "")


def in_short(m, p, codes=None):
    """The first lines of a page: what the node publishes, what that needs, what it waits for and what is open."""
    n = p["node"]
    info = []
    for r in n["families"]:
        info += [c for c in r["info_codes"] if c not in info]
    gates = []
    for _fam, art, role, state, *_rest in p["links"]:
        if role == "gate" and (art, state) not in gates:
            gates.append((art, state))
    safety = sum(1 for x in p["present"] if m.types[x]["safety"])
    lines = ["## In short\n"]
    if info:
        lines.append(f"- **Publishes** {count(len(info), 'information code', 'information codes')} in {count(len(n['families']), 'family', 'families')}: {', '.join(info)}.")
        lines.append(f"- **Needs** {count(len(p['present']), 'artifact type', 'artifact types')}, {safety} of them safety-relevant (▲).")
        lines.append(f"- **Waits for** {count(len(gates), 'gate', 'gates')}, the states that must be reached before publication:")   # a family without a gate is a finding (V10)
        lines += [f"  - {'▲ ' if m.types[a]['safety'] else ''}{m.types[a]['name']} ({coded(codes, a)}): {s}" for a, s in gates]
    else:
        lines.append("- **Publishes** nothing in this issue: every family is not applicable or undecided here.")
    own = [r["family"] for place in PLACES for r in n[place] if r["origin"] == "plate"]
    total = sum(len(n[place]) for place in PLACES)
    arch = m.archetypes.get(n.get("archetype"))
    lines.append((f"- **Archetype**: [{arch['name']}](../catalogue.md#{arch['id'].lower()}) ({arch['id']})." if arch else "- **Archetype**: none.")
                 + f" The plate itself places {len(own)} of {count(total, 'family', 'families')}" + (f": {', '.join(own)}." if own and arch else "."))
    asked, more = len(own_questions(n)), len(n["undecided"]) - len(own_questions(n))
    lines.append(f"- **Open**: {count(len(n.get('open', [])), 'open point', 'open points')}, {count(asked, 'question of its own', 'questions of its own')}"
                 + (f"; {count(more, 'more question is', 'more questions are')} asked once for all plates, in the [catalogue](../catalogue.md)." if more else "."))
    lines.append("- **Status**: proposed. Not ratified, not audited.\n")
    return "\n".join(lines)


def render_plate(atlas, code, source_sha, codes=None, codes_sha=""):
    atlas = resolve(atlas)
    m = Model(atlas)
    p = m.plate(code)
    n, st = p["node"], m.stats(code)
    nav = f"[System {system_of(code)}](README.md) · [All systems](../README.md) · [Catalogue](../catalogue.md) · [Method](../{METHOD_FROM_PAGES})"
    doc = [heading(f"{code} · {n['label']}", nav), in_short(m, p, codes)]
    r0 = next(r for r in atlas["method_rules"] if r["id"] == "R0")
    doc.append(f"**{r0['name']}.** {r0['text']} Safety-relevant artifacts carry the mark ▲ on this plate.\n")
    doc.append("## 1. The node\n")
    doc.append(f"{n['scope_note']} Nature for this atlas: {n['nature']}.\n")
    if n.get("open"):
        doc.append("Open points:\n\n" + "\n".join(f"- {x}" for x in n["open"]) + "\n")
    doc.append("## 2. Publications of the node\n")
    rows = []
    for r in n["families"]:
        f = m.families[r["family"]]
        home = "the node" if home_of(f, code) == "node" else f"generic system {f['home']}"
        marked = [c + ("" if named_by(c, f["s1000d"]["codes_named_there"]) else "†") for c in r["info_codes"]]
        rows.append((f["id"], f["name"], ", ".join(marked), atlas["item_locations"][r["where"]], home, f["s1000d"]["information_set"], r["origin"]))
    doc.append(table(("Family", "What it publishes", "Information codes", "Where", "Published under", "S1000D information set", "Set by"), rows) + "\n")
    doc.append("The information codes are a selection made for this plate; which data modules a programme really produces is fixed by its own list of required data modules. "
               "† marks a code that the information-set chapter does not name; the code itself is in the standard's list of information codes.\n")
    for place, key, own_title, rest_title in (
            ("not_applicable", "why", "Not applicable, as this plate says:", "Not applicable by a rule written once, with the reason in the [catalogue](../catalogue.md):"),
            ("undecided", "question", "Undecided, asked by this plate:", "Undecided, and asked once for all plates in the [catalogue](../catalogue.md):")):
        own = [r for r in n[place] if r["origin"] == "plate"]
        if own:
            doc.append(own_title + "\n\n" + "\n".join(f"- {r['family']} ({m.families[r['family']]['name']}): {r[key]}" for r in own) + "\n")
        rest = [(word, [r["family"] for r in n[place] if r["origin"] == origin]) for origin, word in (("archetype", "by the archetype"), ("family", "by the family itself"))]
        if any(fams for _word, fams in rest):
            doc.append(rest_title + " " + "; ".join(f"{word} {', '.join(fams)}" for word, fams in rest if fams) + ".\n")
    doc.append("## 3. What each publication needs\n")
    doc.append("N: needed for the content. G: must have reached a state before publication. A lower-case letter marks a need or a gate that this plate adds to the common rules. "
               "The common rules, with the basis of each link, are in the [catalogue](../catalogue.md); every link of this plate is a row of [links.csv](../links.csv).\n")
    fams = [r["family"] for r in n["families"]]
    cell = {}
    for fam, art, role, _state, origin, _b, _r, _n in p["links"]:
        mark = ("N" if role == "need" else "G")
        mark = mark.lower() if origin == "plate" else mark
        cell.setdefault((art, fam), [])
        if mark not in cell[(art, fam)]:
            cell[(art, fam)].append(mark)
    direct = [x for x in p["order"] if any((x, f) in cell for f in fams)]
    rows = [[("▲ " if m.types[x]["safety"] else "") + coded(codes, x), m.types[x]["name"]] + ["".join(cell.get((x, f), [])) for f in fams] for x in direct]
    doc.append(table(["Artifact", "Name"] + [f.replace("F-", "") for f in fams], rows) + "\n")
    doc.append("## 4. Specific to this node\n")
    rows = [(("▲ " if m.types[x["artifact"]]["safety"] else "") + coded(codes, x["artifact"]), m.types[x["artifact"]]["name"],
             ", ".join(x["for"]) or "compliance evidence", x["why"], basis_text(x["basis"], x.get("ref", ""))) for x in n.get("adds", [])]
    doc.append(table(("Artifact", "Name", "Added for", "Why", "Basis"), rows) + "\n")
    doc.append("## 5. The artifacts, in order of creation\n")
    doc.append("An artifact comes after everything it needs for its first issue. The action is what has to be done to create it. "
               "A later state can wait for an artifact further down: a limit is released only after the tests that confirm it. "
               "The evolution column names the pattern of states; the patterns are listed under the table and are not yet tied to a life cycle scale.\n")
    shared = {}
    for s in n.get("shared", []):
        shared.setdefault(s["artifact"], []).append(s["with"])
    rows = []
    for i, x in enumerate(p["order"], 1):
        t = m.types[x]
        needs = [codes[y] if codes else y for y in m.edges(x, p["present"])]
        rows.append((i, ("▲ " if t["safety"] else "") + coded(codes, x), t["name"], t["kind"], t["action"], ", ".join(needs) or "—",
                     t["evolution"], ", ".join(shared.get(x, [])) or "—"))
    doc.append(table(("#", "Artifact", "Name", "Kind", "Action", "Needs", "Evolution", "Shared with"), rows) + "\n")
    used = sorted({m.types[x]["evolution"] for x in p["order"]})
    doc.append(table(("Pattern", "States, in order"), [(k, " → ".join(m.patterns[k])) for k in used]) + "\n")
    doc.append("## 6. Shared with other nodes\n")
    rows = [(coded(codes, s["artifact"]), f"[{s['with']}](../{page_of(s['with'])})" if s["with"] in m.nodes else s["with"],
             "yes" if s["with"] in m.nodes else "not yet", s["why"]) for s in n.get("shared", [])]
    doc.append((table(("Artifact", "Node", "Plate exists", "Why"), rows) if rows else "None recorded.") + "\n")
    doc.append("## 7. Certification profiles\n")
    doc.append("The plate itself names no paragraph of a certification basis. The entries below belong to example profiles; the basis is a parameter of the programme.\n")
    for prof in atlas["profiles"]:
        rows = [(coded(codes, e["artifact"]), scope_text(e["node"]), e.get("family") or "any", e["ref"], e["title"], e["read"], e.get("note", ""))
                for e in prof["entries"] if e["node"] in ("*", code, system_of(code)) and e["artifact"] in p["present"] and (not e.get("family") or e["family"] in fams)]
        doc.append(f"Profile {prof['id']} ({prof['name']}). {prof.get('reading_note', '')}\n")
        doc.append(table(("Artifact", "Node", "Family", "Reference", "Title", "Read", "Note"), rows) + "\n")
    doc.append("## 8. Measure\n")
    doc.append(table(("Quantity", "Value"), [
        ("Links from the common rules", st["links_rule"]), ("Links added by this plate", st["links_plate"]),
        ("Artifacts added as compliance evidence only", st["evidence_only"]),
        ("Share of the plate that comes from the common rules (links)", f"{st['share_links']:.0%}"),
        ("Artifact types on the plate", st["artifacts"]), ("of which reached through the common rules alone", st["artifacts_rule"])]) + "\n")
    doc.append("## 9. How the node's own artifacts connect\n")
    doc.append("It shows the artifacts that this plate adds (marked *), what they need and what needs them.\n")
    own = sorted({x["artifact"] for x in n.get("adds", [])})
    edges = sorted({(y, x) for x in p["present"] for y in m.edges(x, p["present"]) if x in own or y in own})
    shown = sorted({v for e in edges for v in e})
    lines = ["```mermaid", "flowchart LR"]
    lines += [f'  {v.replace("-", "_")}["{coded(codes, v)}{" *" if v in own else ""}"]' for v in shown]
    lines += [f'  {s.replace("-", "_")} --> {t.replace("-", "_")}' for s, t in edges]
    doc.append("\n".join(lines + ["```"]) + "\n")
    doc.append(control_of_page(f"ATLAS-PLT-{code}", "\n".join(doc) + "\n",
                               [("Node", f"{code}, as S1000D Issue 6 lists it ({n['sns']}). The nature in brackets is the atlas's own classing.")]))
    doc.append("Nothing on this plate is ratified.\n")
    return "\n".join(doc)


def node_row(m, code):
    """What the page of a system says about a studied section. The link is seen from the folder of the system."""
    n, present = m.nodes[code], m.plate(code)["present"]
    info = {c for r in n["families"] for c in r["info_codes"]}
    return (f"[{code}]({code}.md)", n["label"],
            f"{count(len(info), 'information code', 'information codes')} in {count(len(n['families']), 'family', 'families')}" if info else "nothing yet",
            f"{count(len(present), 'artifact type', 'artifact types')}, {sum(1 for x in present if m.types[x]['safety'])} ▲" if present else "—",
            f"{count(len(n.get('open', [])), 'open point', 'open points')}, {count(len(own_questions(n)), 'question of its own', 'questions of its own')}")


def render_systems(atlas, source_sha, codes=None, codes_sha=""):
    """Every system of the standard's list, with how much of each the atlas has studied."""
    atlas = resolve(atlas)
    m = Model(atlas)
    a, sns = atlas["atlas"], atlas["sns"]
    nav = f"[Catalogue](catalogue.md) · [Method]({METHOD_FROM_PAGES})"
    doc = [heading("Systems", nav)]
    doc.append(f"The systems of {sns['standard']} that the atlas covers: {sns['scope']}. The page of a system lists its sections. "
               "A section has a page of its own once the atlas has studied it. That page says which publications the node needs, "
               "which engineering artifacts each of them needs, and what must have been approved before release.\n")
    total, done, with_study = m.coverage()
    doc.append(f"**Studied so far**: {count(done, 'section', 'sections')} of {total}, in {count(len(with_study), 'system', 'systems')} of {len(m.systems)}"
               + (": " + ", ".join(f"[{sc}]({system_page(sc)})" for sc in with_study) if with_study else "") + ".\n")
    rows = []
    for sc in sorted(m.systems):
        s = m.systems[sc]
        rows.append((f"[{sc}]({system_page(sc)})", system_names(s), refs_text(s["tables"]), len({c for t in s["tables"] for c in t["sections"]}),
                     len({c for t in s["tables"] for c in m.studied(t)}) or "—"))
    doc.append(table(("System", "Name", "Listed in", "Sections", "Studied"), rows) + "\n")
    doc.append(sns["carried"] + "\n")
    sets = [m.plate(c)["present"] for c in sorted(m.nodes)]
    if sets:
        union, inter = set().union(*sets), set(sets[0]).intersection(*sets[1:])
        doc.append(f"Nodes with a page: {len(m.nodes)}. Artifact types on at least one page: {len(union)} of {len(m.types)}. On every page: {len(inter)}.\n")
    doc.append("Every link of every page is a row of [links.csv](links.csv).\n")
    doc.append(control("ATLAS-IDX", atlas, source_sha, [], codes_sha))
    doc.append(f"Generated for {a['id']} {a['version']}. Nothing here is ratified.\n")
    return "\n".join(doc)


def render_system(atlas, sc, source_sha, codes=None, codes_sha=""):
    """The page of one system: its sections as the standard lists them, and what the atlas has studied of them."""
    atlas = resolve(atlas)
    m = Model(atlas)
    sns, s = atlas["sns"], m.systems[sc]
    nav = f"[All systems](../README.md) · [Catalogue](../catalogue.md) · [Method](../{METHOD_FROM_PAGES})"
    doc = [heading(f"{sc} · {system_names(s)}", nav)]
    sections = sorted({c for t in s["tables"] for c in t["sections"]})
    studied = sorted({c for t in s["tables"] for c in m.studied(t)})
    doc.append("\n".join(["## In short\n",
                          f"- **Listed** in {refs_text(s['tables'])} of {sns['standard']}, with {count(len(sections), 'section', 'sections') if sections else 'no section'}.",
                          f"- **Studied**: {len(studied)} of {len(sections)}." if sections else "- **Studied**: nothing to study at the level of sections.",
                          "- **Status**: proposed. Not ratified, not audited.\n"]))
    waiting = False
    for t in s["tables"]:
        doc.append(f"## {t['ref'].split(', ')[1]} · {t['name']}\n" if len(s["tables"]) > 1 else "## Sections\n")
        here = m.studied(t)
        rows = [node_row(m, c) if c in here else (c, "*read, no page yet*", "—", "—", m.read_only[c]["why"]) if c in m.read_only
                else (c, "*not studied yet*", "—", "—", "—") for c in t["sections"]]
        waiting = waiting or any(c not in here and c not in m.read_only for c in t["sections"])
        if not rows:
            doc.append("This table of the standard names no section.\n")
        elif any(c in here or c in m.read_only for c in t["sections"]):
            doc.append(table(("Section", "Name", "Publishes", "Needs", "Still open"), rows) + "\n")
        else:                                                   # nothing to say about any section yet: one line, not a table of dashes
            doc.append(f"Not studied yet: {', '.join(t['sections'])}.\n")
        if t.get("ranges"):
            doc.append(f"One entry of the table covers each of these ranges: {'; '.join(t['ranges'])}.\n")
        if t.get("project"):
            doc.append(f"Left to projects by the standard: {'; '.join(t['project'])}.\n")
        if t.get("reserved"):
            doc.append(f"Kept unavailable by the standard: {'; '.join(t['reserved'])}.\n")
        if t.get("note"):
            doc.append(t["note"] + "\n")
    closing = (["The name of a section that is not studied yet is in the table of the standard."] if waiting else []) \
        + (["▲ marks a safety-relevant artifact type. A question that an archetype or a family asks once, for all plates, is not counted under Still open."] if studied else [])
    if closing:
        doc.append(" ".join(closing) + "\n")
    doc.append(control_of_page(f"ATLAS-SNS-{sc}", "\n".join(doc) + "\n"))
    doc.append("Nothing here is ratified.\n")
    return "\n".join(doc)


def render_catalogue(atlas, source_sha, codes=None, codes_sha=""):
    m = Model(atlas)
    a = atlas["atlas"]
    nav = f"[All systems](README.md) · [Method]({METHOD_FROM_PAGES})"
    doc = [heading("Catalogue: rules, families and artifact types", nav)]
    doc.append("## 1. Purpose\n")
    doc.append(f"{a['purpose']}\n")
    doc.append("## 2. Rules of the method (proposal)\n")
    doc.append(table(("Rule", "Name", "Text"), [(r["id"], r["name"], r["text"]) for r in atlas["method_rules"]]) + "\n")
    doc.append("Bases of a link:\n\n" + "\n".join(f"- **{k}**: {v}" for k, v in atlas["bases"].items()) + "\n")
    doc.append("## 3. Families of information codes\n")
    rows, total, hit = [], 0, 0
    for f in atlas["families"]:
        missing = [c for c in f["info_codes"] if not named_by(c, f["s1000d"]["codes_named_there"])]
        total, hit = total + len(f["info_codes"]), hit + len(f["info_codes"]) - len(missing)
        rows.append((f["id"], f["name"], ", ".join(f["info_codes"]), "the node" if f["home"] == "node" else f"generic system {f['home']}",
                     f["s1000d"]["information_set"], f"{len(f['info_codes']) - len(missing)} of {len(f['info_codes'])}", ", ".join(missing) or "—", f["s1000d"]["schema"]))
    doc.append(table(("Family", "What it publishes", "Information codes", "Published under", "S1000D information set", "Codes that chapter names", "Not named there", "Schema"), rows) + "\n")
    doc.append(f"A code counts as named when the chapter writes it, alone or as a pattern such as 2YY, in its text or inside a data module code. "
               f"Named: {hit} of {total} codes. The grouping into families is the atlas's own.\n")
    remarks = [f"- {f['id']}: {f['s1000d']['anchor_note']}" for f in atlas["families"] if f["s1000d"].get("anchor_note")]
    if remarks:
        doc.append("\n".join(remarks) + "\n")
    rows = [(f["id"], SAID[family_default(f)[0]], next(iter(f["default"].values()))) for f in atlas["families"] if f.get("default")]
    if rows:
        doc.append("What a family says for every node that states nothing else (rule R9):\n\n" + table(("Family", "Says", "Reason or question"), rows) + "\n")
    doc.append("## 4. Common rules: what each family needs\n")
    doc.append("▲ marks a safety-relevant artifact (rule R0).\n")
    for f in atlas["families"]:
        rows = [(("▲ " if m.types[x["artifact"]]["safety"] else "") + coded(codes, x["artifact"]), m.types[x["artifact"]]["name"], "need", basis_text(x["basis"], x.get("ref", "")), x.get("note", "")) for x in f["needs"]]
        rows += [(("▲ " if m.types[x["artifact"]]["safety"] else "") + coded(codes, x["artifact"]), m.types[x["artifact"]]["name"], f"gate: {x['state']}", basis_text(x["basis"], x.get("ref", "")), x.get("note", "")) for x in f["gates"]]
        doc.append(f"### {f['id']} · {f['name']}\n")
        if f.get("note"):
            doc.append(f"{f['note']}\n")
        doc.append(table(("Artifact", "Name", "Role", "Basis", "Note"), rows) + "\n")
    doc.append("## 5. Archetypes\n")
    doc.append("An archetype is a pattern written once: which families a kind of section publishes and with which information codes, which families it "
               "does not publish and why, and what is still to be decided. A plate that follows an archetype states only where it differs (rule R9).\n")
    if not atlas["archetypes"]:
        doc.append("None in this issue.\n")
    for x in atlas["archetypes"]:
        doc.append(f"### {x['id']}\n")
        doc.append(f"**{x['name']}.** {x['what']}" + (f" Drawn from the plate [{x['drawn_from']}]({page_of(x['drawn_from'])})." if x.get("drawn_from") else "") + "\n")
        doc.append("Followed by: " + (", ".join(f"[{c}]({page_of(c)})" for c in m.followers(x["id"])) or "no plate") + ".\n")
        rows = [(r["family"], SAID[place], f"{', '.join(r['info_codes'])} ({atlas['item_locations'][r['where']]})" if place == "families" else r.get("why") or r.get("question"))
                for place in PLACES for r in x.get(place) or []]
        doc.append(table(("Family", "Says", "Information codes, reason or question"), rows) + "\n")
        left = [f["id"] for f in atlas["families"] if f["id"] not in placed(x)]
        if left:
            doc.append(f"Left to the plate or to the family's own rule: {', '.join(left)}.\n")
    doc.append("## 6. Artifact types\n")
    doc.append(table(("Artifact", "Kind", "Name", "Action that creates it", "Needs", "Needs, if present", "Evolution", "Note"),
                     [(("▲ " if t["safety"] else "") + coded(codes, t["id"]), t["kind"], t["name"], t["action"],
                       ", ".join(codes[y] if codes else y for y in t["needs"]) or "—",
                       ", ".join(codes[y] if codes else y for y in t.get("needs_if_present", [])) or "—", t["evolution"], t.get("note", "")) for t in atlas["artifact_types"]]) + "\n")
    doc.append("The needs between artifact types carry no basis of their own in this issue: each one is a statement of the author, to be audited like a link marked PRACTICE.\n")
    doc.append("Kinds:\n\n" + "\n".join(f"- **{k}**: {v}" for k, v in atlas["kinds"].items()) + "\n")
    doc.append("## 7. Evolution patterns (proposal, not tied to a life cycle scale)\n")
    doc.append(table(("Pattern", "States, in order"), [(k, " → ".join(v)) for k, v in atlas["evolution_patterns"].items()]) + "\n")
    doc.append("## 8. On what the links rest\n")
    counts = {}
    for row in flat_rows(atlas):
        counts[(row["origin"], row["basis"])] = counts.get((row["origin"], row["basis"]), 0) + 1
    origins, bases = ("rule", "plate"), list(atlas["bases"])
    doc.append(table(["Links of the plates"] + bases + ["Total"],
                     [[o] + [counts.get((o, b), 0) for b in bases] + [sum(counts.get((o, b), 0) for b in bases)] for o in origins]
                     + [["all"] + [sum(counts.get((o, b), 0) for o in origins) for b in bases] + [sum(counts.values())]]) + "\n")
    doc.append("## 9. Certification profiles\n")
    for prof in atlas["profiles"]:
        doc.append(f"### {prof['id']} · {prof['name']}\n\n{prof['scope']}\n\nEditions read:\n\n" + "\n".join(f"- {e}" for e in prof["editions"]) + "\n")
        doc.append("Pages read:\n\n" + "\n".join(f"- <{u.replace(' ', '%20')}>" for u in prof["urls"]) + "\n")
        if prof.get("reading_note"):
            doc.append(prof["reading_note"] + "\n")
        doc.append(table(("Artifact", "Node", "Family", "Reference", "Title", "Read", "Note"),
                         [(coded(codes, e["artifact"]), scope_text(e["node"]), e.get("family") or "any", e["ref"], e["title"], e["read"], e.get("note", "")) for e in prof["entries"]]) + "\n")
    for line in notes(atlas):
        doc.append(f"Note: {line}.\n")
    doc.append(control("ATLAS-CAT", atlas, source_sha, [("Standard read", a["standard_read"])], codes_sha))
    return "\n".join(doc)


def flat_rows(atlas):
    atlas = resolve(atlas)
    m = Model(atlas)
    rows = []
    for code in sorted(m.nodes):
        p = m.plate(code)
        codes = {r["family"]: (r["info_codes"], r["where"]) for r in p["node"]["families"]}
        for fam, art, role, state, origin, basis, ref, note in p["links"]:
            t = m.types[art]
            rows.append({"node": code, "family": fam, "info_codes": " ".join(codes[fam][0]), "where": codes[fam][1], "artifact": art,
                         "artifact_name": t["name"], "kind": t["kind"], "safety": "yes" if t["safety"] else "no", "role": role, "gate_state": state,
                         "origin": origin, "basis": basis, "reference": ref, "note": note})
        for art in p["evidence"]:
            t = m.types[art]
            add = next(x for x in p["node"]["adds"] if x["artifact"] == art and not x["for"])
            rows.append({"node": code, "family": "", "info_codes": "", "where": "", "artifact": art, "artifact_name": t["name"], "kind": t["kind"],
                         "safety": "yes" if t["safety"] else "no", "role": "evidence", "gate_state": "", "origin": "plate", "basis": add["basis"],
                         "reference": add.get("ref", ""), "note": add["why"]})
    return rows


def render_csv(atlas, codes=None):
    rows = flat_rows(atlas)
    if codes:
        rows = [{k: v for key, val in r.items() for k, v in ([(key, val), ("artifact_code", codes[val])] if key == "artifact" else [(key, val)])} for r in rows]
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(rows[0]) if rows else ["node"], lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def outputs(atlas, source_sha, codes=None, codes_sha=""):
    """path -> text of every generated file; the page of a system and the pages of its studied nodes stand in the folder of the system."""
    atlas = resolve(atlas)
    m = Model(atlas)
    out = {"README.md": render_systems(atlas, source_sha, codes, codes_sha), "catalogue.md": render_catalogue(atlas, source_sha, codes, codes_sha),
           "links.csv": render_csv(atlas, codes)}
    for sc in sorted(m.systems):
        out[system_page(sc)] = render_system(atlas, sc, source_sha, codes, codes_sha)
    for code in sorted(m.nodes):
        out[page_of(code)] = render_plate(atlas, code, source_sha, codes, codes_sha)
    return dict(sorted(out.items()))


def existing(folder):
    """Every file under a folder, as a path with forward slashes counted from the folder."""
    found = []
    for base, _dirs, names in os.walk(folder):
        for name in names:
            found.append(os.path.relpath(os.path.join(base, name), folder).replace(os.sep, "/"))
    return sorted(found)


def written_by_this_tool(path, name):
    """True if an existing file looks like one that this tool wrote: a page carries the tool's line in its control table,
    the table of links starts with its header. apply --replace writes over nothing else."""
    try:
        with open(path, "rb") as f:
            text = f.read().decode("utf-8")
    except (OSError, UnicodeDecodeError):
        return False
    if name.endswith(".csv"):
        return text.startswith("node,family,info_codes,")
    return "| Generated | by atlas_build.py " in text


# ----------------------------------------------------------------- queries
def query(atlas, what, arg):
    atlas = resolve(atlas)
    m = Model(atlas)
    lines = []
    if what == "node":
        p = m.plate(arg)
        lines.append(f"{arg} {p['node']['label']}: {len(p['present'])} artifact types for {len(p['node']['families'])} families")
        for x in p["order"]:
            fams = sorted({l[0] for l in p["links"] if l[1] == x})
            lines.append(f"  {x:11s} {m.types[x]['name']}" + (f"  <- {', '.join(fams)}" if fams else ""))
    elif what == "system":
        for t in m.systems[arg]["tables"]:
            here = m.studied(t)
            lines.append(f"{arg} {t['name']} ({t['ref']}): {count(len(t['sections']), 'section', 'sections')}, {len(here)} studied")
            lines += [f"  {c}  {m.nodes[c]['label'] if c in here else 'read, no page yet' if c in m.read_only else 'not studied yet'}" for c in t["sections"]]
    elif what == "order":
        p = m.plate(arg)
        for i, x in enumerate(p["order"], 1):
            lines.append(f"  {i:2d}. {x:11s} {m.types[x]['action']}")
    elif what == "artifact":
        t = m.types[arg]
        lines.append(f"{arg} {t['name']} ({t['kind']}{', safety-relevant' if t['safety'] else ''})")
        lines.append(f"  action: {t['action']}")
        lines.append(f"  needs: {', '.join(t['needs']) or '-'}; if present: {', '.join(t.get('needs_if_present', [])) or '-'}")
        lines.append(f"  evolution: {' -> '.join(m.patterns[t['evolution']])}")
        lines.append(f"  families that need it by rule: {', '.join(f['id'] for f in atlas['families'] if arg in [x['artifact'] for x in f['needs'] + f['gates']]) or '-'}")
        lines.append(f"  plates: {', '.join(c for c in sorted(m.nodes) if arg in m.plate(c)['present']) or '-'}")
    elif what == "family":
        f = m.families[arg]
        lines.append(f"{arg} {f['name']}: codes {', '.join(f['info_codes'])}")
        lines += [f"  need {x['artifact']:11s} {x['basis']}" for x in f["needs"]] + [f"  gate {x['artifact']:11s} {x['state']} ({x['basis']})" for x in f["gates"]]
        for c in sorted(m.nodes):
            n = m.nodes[c]
            state = "applied" if arg in [r["family"] for r in n["families"]] else "not applicable" if arg in [r["family"] for r in n.get("not_applicable", [])] else "undecided"
            lines.append(f"  plate {c}: {state}")
    elif what == "archetype":
        x = m.archetypes[arg]
        lines.append(f"{arg} {x['name']}: followed by {', '.join(m.followers(arg)) or 'no plate'}")
        for fid, (place, r) in placed(x).items():
            lines.append(f"  {fid:11s} {SAID[place]}" + (f": {', '.join(r['info_codes'])}" if place == "families" else ""))
        for c in m.followers(arg):
            own = [r["family"] for place in PLACES for r in m.nodes[c][place] if r["origin"] == "plate"]
            lines.append(f"  plate {c} places itself: {', '.join(own) or 'nothing'}")
    elif what == "shared":
        for c in sorted(m.nodes):
            for s in m.nodes[c].get("shared", []):
                lines.append(f"  {c} shares {s['artifact']} with {s['with']}: {s['why']}")
    else:
        raise KeyError(what)
    return lines


# -------------------------------------------------------------------- main
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("command", choices=("check", "plan", "apply", "verify", "query", "stats", "fmt"))
    ap.add_argument("source")
    ap.add_argument("rest", nargs="*")
    ap.add_argument("--out")
    ap.add_argument("--info-codes")
    ap.add_argument("--codes")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--replace", action="store_true")
    try:
        a = ap.parse_args(argv)
    except SystemExit:
        return 2
    try:
        with open(a.source, "rb") as f:
            raw = f.read()
        atlas = json.loads(raw.decode("utf-8"))
    except (OSError, ValueError) as e:
        print(f"cannot read the source: {e}", file=sys.stderr)
        return 2
    source_sha = sha(raw)
    if a.command == "fmt":
        text = canonical(atlas)
        if a.write and text.encode("utf-8") != raw:
            tmp = a.source + ".tmp"
            with open(tmp, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            os.replace(tmp, a.source)
            print("source rewritten in canonical layout")
            return 0
        if a.write:
            print("source already in canonical layout")
            return 0
        sys.stdout.write(text)
        return 0
    try:
        known = read_codes(a.info_codes) if a.info_codes else None
    except OSError as e:
        print(f"cannot read the list of codes: {e}", file=sys.stderr)
        return 2
    findings = validate(atlas, known)
    atlas = resolve(atlas)
    if a.command == "check" or findings:
        for f in findings:
            print(f)
        if not findings:
            m = Model(atlas)
            print(f"check: no finding ({len(m.types)} artifact types, {len(m.families)} families, {count(len(m.archetypes), 'archetype', 'archetypes')}, {len(m.nodes)} plates"
                  + (f", information codes checked against {len(known)} codes" if known is not None else "") + ")")
            for line in notes(atlas):
                print("note: " + line)
        return 1 if findings else 0
    m = Model(atlas)
    if a.command == "stats":
        for code in sorted(m.nodes):
            s = m.stats(code)
            print(f"{code}: links from rules {s['links_rule']}, added by the plate {s['links_plate']}, evidence only {s['evidence_only']}, "
                  f"share from rules {s['share_links']:.1%}; artifact types {s['artifacts']}, through the rules alone {s['artifacts_rule']}")
        total, done, with_study = m.coverage()
        print(f"coverage: {count(done, 'section', 'sections')} of {total} studied, in {count(len(with_study), 'system', 'systems')} of {len(m.systems)}; "
              f"read without a page: {len(m.read_only)}")
        by = {origin: sum(1 for n in m.nodes.values() for place in PLACES for r in n[place] if r["origin"] == origin) for origin in ("plate", "archetype", "family")}
        print(f"families placed on the plates: {sum(by.values())}; by the plates themselves {by['plate']}, by archetypes {by['archetype']}, by the families {by['family']}")
        return 0
    if a.command == "query":
        if not a.rest or (a.rest[0] != "shared" and len(a.rest) != 2):
            print("query needs: node CODE | system CODE | artifact ID | family ID | archetype ID | order CODE | shared", file=sys.stderr)
            return 2
        try:
            lines = query(atlas, a.rest[0], a.rest[1] if len(a.rest) > 1 else None)
        except KeyError as e:
            print(f"unknown: {e}", file=sys.stderr)
            return 2
        print("\n".join(lines))
        return 0
    codes, codes_sha = None, ""
    if a.codes:
        try:
            with open(a.codes, "rb") as f:
                codes_sha = sha(f.read())
            codes = read_artifact_codes(a.codes)
        except (OSError, ValueError) as e:
            print(f"cannot read the register of artifact codes: {e}", file=sys.stderr)
            return 2
        missing = [t for t in m.types if t not in codes]
        if missing:
            print(f"artifact types without a code in the register given: {', '.join(missing)}")
            return 1
    files = outputs(atlas, source_sha, codes, codes_sha)
    if a.command == "plan":
        print(f"plan for {atlas['atlas']['id']} {atlas['atlas']['version']} (source SHA-256 {source_sha[:16]}…): {len(files)} files, nothing written")
        for name, text in files.items():
            data = text.encode("utf-8")
            print(f"  {name:28s} {len(data):7d} bytes  {sha(data)[:16]}…")
        return 0
    if not a.out:
        print("--out is required", file=sys.stderr)
        return 2
    if a.command == "apply":
        if os.path.isdir(a.out) and os.listdir(a.out) and not a.replace:
            print(f"{a.out} is not empty: nothing written (--replace writes over the generated files)", file=sys.stderr)
            return 2
        foreign = [name for name in files
                   if os.path.exists(os.path.join(a.out, *name.split("/"))) and not written_by_this_tool(os.path.join(a.out, *name.split("/")), name)]
        if foreign:
            print(f"{', '.join(foreign)}: in the way and not written by this tool: nothing written", file=sys.stderr)
            return 2
        for name, text in files.items():
            path = os.path.join(a.out, *name.split("/"))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
        print(f"applied: {len(files)} files written to {a.out}")
        for name in sorted(set(existing(a.out)) - set(files)):
            print(name + ": not generated by this source, left in place")
        return 0
    different = []
    for name, text in files.items():
        path = os.path.join(a.out, *name.split("/"))
        if not os.path.isfile(path):
            different.append(name + ": missing")
        else:
            with open(path, "rb") as f:
                if f.read() != text.encode("utf-8"):
                    different.append(name + ": differs")
    extra = sorted(set(existing(a.out)) - set(files)) if os.path.isdir(a.out) else []
    for line in different + [x + ": not generated by this source" for x in extra]:
        print(line)
    if not different and not extra:
        print(f"verify: {len(files)} files equal to what the source generates")
    return 1 if different or extra else 0


if __name__ == "__main__":
    sys.exit(main())
