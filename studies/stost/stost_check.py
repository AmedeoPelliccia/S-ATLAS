#!/usr/bin/env python3
"""Validate a SToST 0.2 register, inspect source impacts, render decision views and the generated blocks of READMEs."""
import argparse
from collections import defaultdict
from datetime import date
import difflib
import hashlib
import os
from pathlib import Path
import re
import sys
import tempfile
from urllib.parse import urlsplit

import yaml


class RegisterError(ValueError):
    pass


class StrictLoader(yaml.SafeLoader):
    """Keep scalar semantics of SafeLoader, with unique textual mapping keys."""

    def construct_mapping(self, node, deep=False):
        names = set()
        for key, _ in node.value:
            if key.tag != "tag:yaml.org,2002:str":
                raise RegisterError(f"line {key.start_mark.line + 1}: quote textual mapping keys")
            if key.value in names:
                raise RegisterError(f"line {key.start_mark.line + 1}: duplicate key {key.value!r}")
            names.add(key.value)
        return super().construct_mapping(node, deep=deep)


def require(condition, message):
    if not condition:
        raise RegisterError(message)


def mapping(value, where):
    require(isinstance(value, dict), f"{where}: expected mapping")
    return value


def fields(obj, required, optional="", where="register"):
    mapping(obj, where)
    needed = set(required.split())
    missing = needed - obj.keys()
    extra = obj.keys() - needed - set(optional.split())
    require(not missing and not extra,
            f"{where}: missing {sorted(missing)}, unexpected {sorted(extra)}")


def words(value, where):
    require(isinstance(value, str) and value.strip(), f"{where}: expected non-empty text")
    return value


def texts(obj, keys, where):
    for key in keys.split():
        words(obj[key], f"{where}.{key}")


def items(value, where, *, empty=False):
    require(isinstance(value, list) and (empty or value), f"{where}: expected list")
    for item in value:
        words(item, where)
    require(len(value) == len(set(value)), f"{where}: duplicate member")
    return set(value)


def choice(value, options, where):
    words(value, where)
    require(value in options, f"{where}: unknown {value!r}")


def subset(value, options, where, *, empty=False):
    result = items(value, where, empty=empty)
    require(result <= set(options), f"{where}: invalid members {sorted(result-set(options))}")
    return result


def day(value, where, last=None):
    words(value, where)
    try:
        parsed = date.fromisoformat(value)
    except ValueError as exc:
        raise RegisterError(f"{where}: invalid ISO date") from exc
    require(parsed.isoformat() == value and (last is None or value <= last),
            f"{where}: date outside snapshot or non-canonical")
    return value


def url(value, where):
    words(value, where)
    p = urlsplit(value)
    require(p.scheme == "https" and p.netloc, f"{where}: expected absolute https URL")


def lineage(nodes, node):
    result = []
    while node is not None:
        require(node in nodes and node not in result, f"unknown or cyclic parent at {node}")
        result.append(node)
        node = nodes[node]["parent"]
    return list(reversed(result))


def check_acknowledgements(entry, source, events, where):
    for event_id in subset(entry["seen"], events, where, empty=True):
        event = events[event_id]
        require(event["source"] == source and event["date"] <= entry["checked_on"],
                f"{where}: invalid event acknowledgement {event_id}")


def validate(d):
    fields(d, "format method snapshot reviewer binding sources events questions links overrides gaps")
    require(d["format"] == "0.2.0", "unsupported register format (expected 0.2.0)")
    fields(d["method"], "id version", where="method")
    texts(d["method"], "id version", "method")
    snapshot = day(d["snapshot"], "snapshot")
    words(d["reviewer"], "reviewer")
    b = d["binding"]
    fields(b, "document_id version taxonomy revision index lifecycle lifecycle_revision lifecycle_source "
              "root stages profiles trial nodes roles node_pattern",
           where="binding")
    texts(b, "document_id version taxonomy revision lifecycle lifecycle_revision root node_pattern", "binding")
    require(d["method"]["id"] != b["document_id"], "method and binding need distinct document IDs")
    for metadata, identity_key in ((d["method"], "id"), (b, "document_id")):
        require(re.fullmatch(r"[A-Z][A-Z0-9-]+", metadata[identity_key]), "invalid controlled document ID")
        require(re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", metadata["version"]), "invalid document version")
    try:
        code_pattern = re.compile(b["node_pattern"])
    except re.error as exc:
        raise RegisterError("invalid binding node pattern") from exc
    url(b["index"], "index")
    url(b["lifecycle_source"], "lifecycle_source")
    stages = items(b["stages"], "stages")
    profiles = items(b["profiles"], "profiles")
    roles = mapping(b["roles"], "roles")
    for role, title in roles.items():
        require(re.fullmatch("[a-z][a-z0-9]*(?:-[a-z0-9]+)*", role), f"invalid role ID: {role}")
        words(title, role)
    for key in ("sources", "questions", "events", "links", "gaps"):
        mapping(d[key], key)
    nodes = mapping(b["nodes"], "nodes")
    for node, entry in nodes.items():
        require(code_pattern.fullmatch(node), f"{node}: invalid node address for binding")
        fields(entry, "title path parent profiles", where=node)
        texts(entry, "title path", node)
        if entry["parent"] is not None:
            choice(entry["parent"], nodes, node)
        subset(entry["profiles"], profiles, node)
    require({n for n, x in nodes.items() if x["parent"] is None} == {b["root"]}, "one root required")
    for node in nodes:
        lineage(nodes, node)
    subset(b["trial"], nodes, "trial")
    for key, question in d["questions"].items():
        fields(question, "text reader", where=key)
        words(question["text"], key)
        choice(question["reader"], roles, key)
    catalogue = set()
    for key, s in d["sources"].items():
        fields(s, "identifiers title publisher jurisdiction type edition access url locator checked_on scopes",
               "excerpt", key)
        items(s["identifiers"], key)
        texts(s, "title publisher jurisdiction type edition locator", key)
        for identifier in s["identifiers"]:
            entry = (identifier, s["edition"])
            require(entry not in catalogue, f"{key}: identifier and edition already catalogued: {entry}")
            catalogue.add(entry)
        choice(s["access"], {"publisher_scope", "public_excerpt", "official_text"}, key)
        url(s["url"], key)
        if "excerpt" in s:
            url(s["excerpt"], key)
        day(s["checked_on"], key, snapshot)
        require(mapping(s["scopes"], key), f"{key}: empty scope")
        for token, meaning in s["scopes"].items():
            words(token, key)
            words(meaning, key)
    for key, e in d["events"].items():
        fields(e, "source date type fact url", "successor", key)
        choice(e["source"], d["sources"], key)
        day(e["date"], key, snapshot)
        choice(e["type"], {"adoption", "publication", "effective", "application", "recognition",
                           "replacement", "withdrawal", "judgment", "appeal", "notice", "related_act",
                           "schedule_review"}, key)
        words(e["fact"], key)
        url(e["url"], key)
        if "successor" in e:
            choice(e["successor"], d["sources"], key)
            require(e["successor"] != e["source"], f"{key}: identical source and successor")
    gap_types = {"regulatory-question", "standard-in-development", "technical-evidence",
                 "search-limit", "interoperability", "edition-recognition",
                 "legal-status-change"}
    for key, g in d["gaps"].items():
        fields(g, "type state since nodes sources question exit home", "resolution", key)
        choice(g["type"], gap_types, key)
        choice(g["state"], {"open", "refuted", "closed-at-source"}, key)
        day(g["since"], key, snapshot)
        subset(g["nodes"], nodes, key)
        subset(g["sources"], d["sources"], key)
        texts(g, "question exit home", key)
        require(("resolution" in g) == (g["state"] != "open"), f"{key}: closure needs a dated finding")
        if "resolution" in g:
            answer = g["resolution"]
            fields(answer, "date source finding", where=key)
            choice(answer["source"], g["sources"], key)
            day(answer["date"], key, snapshot)
            require(answer["date"] >= g["since"], f"{key}: resolution predates question")
            words(answer["finding"], key)
    asserted = set()
    for key, l in d["links"].items():
        fields(l, "node stage decision source kind scope owner covers stops_at evidence home check checked_on seen gaps",
               "descendants profiles reviewer related", key)
        for field, pool in (("node", nodes), ("stage", stages), ("decision", d["questions"]),
                            ("source", d["sources"]), ("kind", {"process", "product-class", "frame"})):
            choice(l[field], pool, key)
        claim = tuple(l[x] for x in ("node", "stage", "decision", "source"))
        require(claim not in asserted, f"{key}: duplicate decision/source assertion")
        asserted.add(claim)
        s = d["sources"][l["source"]]
        subset(l["scope"], s["scopes"], key)
        day(l["checked_on"], key, snapshot)
        subset(l["owner"], roles, key)
        texts(l, "covers stops_at evidence home check", key)
        for target, reason in mapping(l.get("related", {}), f"{key}.related").items():
            choice(target, d["links"], key)
            require(target != key, f"{key}: related link points to itself")
            words(reason, f"{key}.related.{target}")
        if "reviewer" in l:
            words(l["reviewer"], key)
        check_acknowledgements(l, l["source"], d["events"], key)
        subset(l["gaps"], d["gaps"], key, empty=True)
        require(type(l.get("descendants", False)) is bool, f"{key}: descendants is Boolean")
        if "profiles" in l:
            require(l.get("descendants"), f"{key}: profiles require inheritance")
            subset(l["profiles"], profiles, key)
    require(isinstance(d["overrides"], list), "overrides must be a list")
    overrides = {}
    for o in d["overrides"]:
        fields(o, "node link scope reason checked_on seen", where="override")
        choice(o["node"], nodes, "override.node")
        choice(o["link"], d["links"], "override.link")
        words(o["reason"], "override.reason")
        day(o["checked_on"], "override.checked_on", snapshot)
        l = d["links"][o["link"]]
        check_acknowledgements(o, l["source"], d["events"], "override")
        require(l.get("descendants") and l["node"] in lineage(nodes, o["node"])[:-1],
                f"override outside inherited branch: {o['link']}, {o['node']}")
        subset(o["scope"], l["scope"], "override.scope", empty=True)
        k = (o["link"], o["node"])
        require(k not in overrides, f"duplicate override {k}")
        overrides[k] = o
    projected = {}
    for node in nodes:
        path = lineage(nodes, node)
        resolved = {}
        claimed = set()
        for key, l in d["links"].items():
            if l["node"] not in path:
                continue
            inherited = l["node"] != node
            if inherited and not l.get("descendants"):
                continue
            scope = set(l["scope"])
            for ancestor in path[path.index(l["node"]) + 1:]:
                o = overrides.get((key, ancestor))
                if o:
                    narrowed = set(o["scope"])
                    require(narrowed <= scope, f"{key}: {ancestor} widens its inherited scope")
                    scope = narrowed
            matched_profiles = set(nodes[node]["profiles"]).intersection(l.get("profiles", profiles))
            if inherited and not matched_profiles:
                continue
            claim = (l["stage"], l["decision"], l["source"])
            require(claim not in claimed, f"{node}: shadowed assertion {claim}; use the existing assertion")
            claimed.add(claim)
            if not scope:
                continue
            origin = "direct"
            if inherited:
                origin = "inherited, reviewed" if (key, node) in overrides else "inherited, candidate"
            resolved[claim] = (key, sorted(scope), origin)
        projected[node] = resolved
    return projected


def cell(value):
    return " ".join(str(value).splitlines()).replace("|", r"\|")


def pending(d, link, key=None, node=None):
    seen = set(link["seen"])
    if node is not None:
        path = lineage(d["binding"]["nodes"], node)
        for override in d["overrides"]:
            if override["link"] == key and override["node"] in path:
                seen.intersection_update(override["seen"])
    return sorted(e for e, event in d["events"].items()
                  if event["source"] == link["source"] and e not in seen)


def view_marker(binding):
    return f"<!-- SToST generated decision views | {binding['document_id']} -->"


def view(d, projected, register_name, digest):
    b = d["binding"]
    roles = b["roles"]
    lines = [view_marker(b), "# SToST decision views", "",
             f"Document ID `{b['document_id']}` · Version `{b['version']}` · Generated views · Draft",
             f"Method `{d['method']['id']}` v{d['method']['version']} · Snapshot {d['snapshot']}",
             f"Registry [{register_name}](<{register_name}>) · SHA-256 `{digest}`",
             f"Taxonomy {b['taxonomy']} at `{b['revision']}`", "",
             "Use the reference in the last column to find the source edition, its scope, "
             "the limit of the evidence and any open finding.", ""]
    cards = {}
    process = defaultdict(set)
    for n in b["trial"]:
        lines += [f"## {n} · {b['nodes'][n]['title']}", "",
                  "| Stage | Reader | Decision | Evidence needed | Home and reference |",
                  "|---|---|---|---|---|"]
        rows = sorted(projected[n].items(), key=lambda row: (b["stages"].index(row[0][0]), row[0][1:]))
        for (stage, decision, source), (key, tags, origin) in rows:
            link = d["links"][key]
            q = d["questions"][decision]
            source_label = " / ".join(d["sources"][source]["identifiers"])
            pointer = f"{link['home']} · [{key} · {source_label}](#{key.lower()})"
            row = (stage, roles[q["reader"]], q["text"], link["evidence"], pointer)
            lines.append("| " + " | ".join(cell(v) for v in row) + " |")
            review = pending(d, link, key, n)
            cards.setdefault(key, []).append((n, stage, tags, origin, review))
            if link["kind"] == "process":
                process[(stage, source)].add(n)
        lines.append("")
    lines += ["## Decision references", ""]
    for key, uses in sorted(cards.items()):
        link = d["links"][key]
        s = d["sources"][link["source"]]
        ids = " / ".join(s["identifiers"])
        lines += [f"### {key}", "",
                  f"- **Source** [{ids}](<{s['url']}>) · {s['edition']}.",
                  f"- **Owner** {', '.join(roles[r] for r in link['owner'])}.",
                  f"- **Coverage** {link['covers']}", f"- **Limit** {link['stops_at']}",
                  f"- **Evidence needed** {link['evidence']}", f"- **Source locator** {s['locator']}",
                  f"- **Repeat the check** {link['check']}"]
        if "excerpt" in s:
            lines.append(f"- [Supporting text or excerpt](<{s['excerpt']}>)")
        for n, stage, scopes, origin, review in uses:
            scope_text = ", ".join(s["scopes"][token] for token in scopes)
            lines.append(f"- **Use at {n}, {stage}** {origin}. {scope_text}.")
            for event_id in review:
                event = d["events"][event_id]
                lines.append(f"- **Review open** `{event_id}` · {event['fact']} [Event source](<{event['url']}>)")
        for target, reason in sorted(link.get("related", {}).items()):
            ref = f"[{target}](#{target.lower()})" if target in cards else f"{target} in the registry"
            lines.append(f"- **Related decision** {ref}. {reason}")
        for gap_id in link["gaps"]:
            gap = d["gaps"][gap_id]
            finding = gap["resolution"]["finding"] if "resolution" in gap else gap["exit"]
            lines.append(f"- **{gap_id} · {gap['state']}** {finding}")
        lines.append("")
    lines += ["## Process sources by stage", "", "| Stage | Source | Pilot nodes |", "|---|---|---|"]
    for (stage, src), hits in sorted(process.items(), key=lambda item: (b["stages"].index(item[0][0]), item[0][1])):
        ids = ", ".join(d["sources"][src]["identifiers"])
        lines.append(f"| {stage} | {cell(ids)} | {', '.join(sorted(hits))} |")
    return "\n".join(lines) + "\n"


# README projection (added 2026-12-09 for S-ATLAS wave W1, Claude Opus 5.5). A README opts in with one pair of
# markers; the lines between them are generated from the register and never edited by hand.
README_BEGIN = re.compile(r"<!-- SToST:begin node=(\S+) register=(\S+) views=(\S+) -->")
README_END = "<!-- SToST:end -->"
README_NOTE = "<!-- Generated by stost_check.py --project-apply. Edit the register, not this block. -->"


def find_blocks(repo):
    """Return (readme, node, register, views) for every README of the repository that opts in."""
    blocks = []
    for readme in sorted(repo.rglob("README.md")):
        if ".git" in readme.relative_to(repo).parts:
            continue
        text = readme.read_text(encoding="utf-8")
        if "<!-- SToST:" not in text:
            continue
        lines = text.split("\n")
        where = readme.relative_to(repo).as_posix()
        begins = [i for i, line in enumerate(lines) if line.startswith("<!-- SToST:begin")]
        ends = [i for i, line in enumerate(lines) if line == README_END]
        require(len(begins) == 1 and len(ends) == 1 and begins[0] < ends[0],
                f"{where}: one begin marker followed by one end marker required")
        require(sum("<!-- SToST:" in line for line in lines) == 2, f"{where}: unexpected SToST marker")
        m = README_BEGIN.fullmatch(lines[begins[0]])
        require(m is not None, f"{where}: malformed begin marker")
        blocks.append((readme, *m.groups()))
    return blocks


def readme_block(d, projected, node, readme, register, views, repo):
    b = d["binding"]
    roles = b["roles"]
    here = (repo / readme).parent

    def rel(target):
        return Path(os.path.relpath(repo / target, here)).as_posix()

    rows = sorted(projected[node].items(), key=lambda row: (b["stages"].index(row[0][0]), row[0][1:]))
    direct = [row for row in rows if row[1][2] == "direct"]
    lines = [README_NOTE, ""]
    if direct:
        lines += ["| Stage | Reader | Decision | Evidence needed | Home and reference |", "|---|---|---|---|---|"]
        for (stage, decision, source), (key, _, _) in direct:
            link = d["links"][key]
            q = d["questions"][decision]
            label = " / ".join(d["sources"][source]["identifiers"])
            pointer = f"{link['home']} · [{key} · {label}]({rel(views)}#{key.lower()})"
            lines.append("| " + " | ".join(cell(v) for v in (stage, roles[q["reader"]], q["text"],
                                                                 link["evidence"], pointer)) + " |")
        lines.append("")
    anchors = defaultdict(list)
    for _, (key, _, origin) in rows:
        if origin != "direct":
            anchors[d["links"][key]["node"]].append(origin)
    for anchor in sorted(anchors, key=lambda a: len(lineage(b["nodes"], a))):
        count, reviewed = len(anchors[anchor]), anchors[anchor].count("inherited, reviewed")
        title = b["nodes"][anchor]["title"]
        label = anchor if title == anchor else f"{anchor} · {title}"
        lines.append(f"Inherited from [{label}]({rel(b['nodes'][anchor]['path'])}): "
                     f"{count} reference{'' if count == 1 else 's'}, {reviewed} reviewed at this node.")
    if anchors:
        lines.append("")
    for o in sorted((o for o in d["overrides"] if o["node"] == node), key=lambda o: o["link"]):
        scope = d["links"][o["link"]]["scope"]
        state = "suppressed" if not o["scope"] else "kept" if set(o["scope"]) == set(scope) else \
            "narrowed to " + ", ".join(o["scope"])
        lines.append(f"- `{o['link']}` {state}: {cell(o['reason'])}")
    if any(o["node"] == node for o in d["overrides"]):
        lines.append("")
    notes = []
    for _, (key, _, _) in direct:
        link = d["links"][key]
        items_open = [f"review open: `{e}`" for e in pending(d, link, key, node)]
        items_open += [f"{g} open" for g in link["gaps"] if d["gaps"][g]["state"] == "open"]
        if items_open:
            notes.append(f"- `{key}` · " + " · ".join(items_open))
    if notes:
        lines += ["**Open**", ""] + notes + [""]
    lines.append(f"Register [{Path(register).name}]({rel(register)}) · Views [{Path(views).name}]({rel(views)})")
    return lines


def project(register, repo):
    """Return (problems, changes) for the README blocks that name this register; changes are (path, old, new)."""
    repo = repo.resolve()
    raw = register.read_bytes()
    d = yaml.load(raw.decode("utf-8"), Loader=StrictLoader)
    projected = validate(d)
    name = register.resolve().relative_to(repo).as_posix()
    expected_view = view(d, projected, register.name, hashlib.sha256(raw).hexdigest()).encode()
    nodes, trial = d["binding"]["nodes"], d["binding"]["trial"]
    problems, changes = [], []
    for readme, node, reg, views in find_blocks(repo):
        if reg != name:
            continue
        where = readme.relative_to(repo).as_posix()
        if node not in nodes or nodes[node]["path"] != where:
            problems.append(f"{where}: node {node} does not have this README in the binding")
            continue
        if node not in trial:
            problems.append(f"{where}: node {node} is not a trial node, so its views carry no cards")
            continue
        target = repo / views
        if not target.is_file() or target.read_bytes() != expected_view:
            problems.append(f"{where}: {views} differs from the generated views; run --apply on it first")
            continue
        text = readme.read_text(encoding="utf-8")
        lines = text.split("\n")
        start = next(i for i, line in enumerate(lines) if line.startswith("<!-- SToST:begin"))
        end = lines.index(README_END)
        new = "\n".join(lines[:start + 1] + readme_block(d, projected, node, where, reg, views, repo) + lines[end:])
        if new != text:
            changes.append((readme, text, new))
    return problems, changes


def write_atomic(dest, text):
    with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as tmp:
        name = tmp.name
        try:
            tmp.write(text.encode())
            tmp.close()
            os.replace(name, dest)
        finally:
            Path(name).unlink(missing_ok=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("register", type=Path)
    group = p.add_mutually_exclusive_group()
    group.add_argument("--view", action="store_true", help="print the generated projection")
    group.add_argument("--plan", type=Path, help="preview a projection update")
    group.add_argument("--apply", type=Path, help="write the generated projection")
    group.add_argument("--check-view", type=Path, help="compare projection bytes")
    group.add_argument("--impact", metavar="EVENT", help="list direct and inherited uses of an event's source")
    group.add_argument("--project-plan", type=Path, metavar="REPO", help="preview the README blocks of this register")
    group.add_argument("--project-apply", type=Path, metavar="REPO", help="write the README blocks of this register")
    group.add_argument("--check-project", type=Path, metavar="REPO", help="compare the README blocks of this register")
    a = p.parse_args()
    try:
        repo = a.project_plan or a.project_apply or a.check_project
        if repo is not None:
            problems, changes = project(a.register, repo)
            for change in changes:
                if a.project_plan:
                    sys.stdout.writelines(difflib.unified_diff(change[1].splitlines(True), change[2].splitlines(True),
                                                              fromfile=str(change[0]), tofile="generated"))
                elif a.project_apply and not problems:
                    write_atomic(change[0], change[2])
            if a.check_project:
                problems += [f"{c[0].relative_to(repo.resolve()).as_posix()}: generated block differs" for c in changes]
            require(not problems, "; ".join(problems))
            verb = "updated" if a.project_apply else "to update" if a.project_plan else "differ"
            print(f"OK README blocks: {len(changes)} {verb}")
            return 0
        raw = a.register.read_bytes()
        d = yaml.load(raw.decode("utf-8"), Loader=StrictLoader)
        resolved = validate(d)
        result = view(d, resolved, a.register.name, hashlib.sha256(raw).hexdigest())
        if a.impact is not None:
            choice(a.impact, d["events"], "--impact")
            source = d["events"][a.impact]["source"]
            for n in sorted(resolved):
                for (stage, q, src), (key, _, origin) in sorted(resolved[n].items()):
                    if src == source:
                        status = "REVIEW" if a.impact in pending(d, d["links"][key], key, n) else "SEEN"
                        print(n, stage, q, key, status, origin, sep="\t")
        elif a.view:
            sys.stdout.write(result)
        elif a.check_view:
            require(a.check_view.read_bytes() == result.encode(), "generated projection differs")
            print("OK projection")
        elif a.plan or a.apply:
            dest = a.plan or a.apply
            require(dest.resolve() != a.register.resolve(), "use a distinct projection path")
            data = dest.read_bytes() if dest.exists() else b""
            if a.plan:
                sys.stdout.writelines(difflib.unified_diff(data.decode().splitlines(True), result.splitlines(True),
                                                          fromfile=str(dest), tofile="generated"))
            elif data != result.encode():
                require(not dest.exists() or data.startswith((view_marker(d["binding"]) + "\n").encode()),
                        "target is not a generated view")
                with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as tmp:
                    name = tmp.name
                    try:
                        tmp.write(result.encode())
                        tmp.close()
                        os.replace(name, dest)
                    finally:
                        Path(name).unlink(missing_ok=True)
                print("OK updated")
            else:
                print("OK current")
        else:
            print(f"OK {len(d['sources'])} sources, {len(d['links'])} links, "
                  f"{len(d['gaps'])} gaps, {len(d['events'])} events, {len(d['binding']['trial'])} trial nodes")
        return 0
    except (OSError, UnicodeError, yaml.YAMLError, RegisterError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
