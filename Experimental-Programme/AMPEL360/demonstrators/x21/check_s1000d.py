"""Offline S1000D Issue 6 XML Schema and partial Default BREX screen.

Requires lxml and a local licensed copy of the Issue 6 resources.
This implementation is for synthetic exchange checks only. Human review
and the project's full applicability and business rules remain separate.
"""
import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from lxml import etree as ET

BASE = "http://www.s1000d.org/S1000D_6/xml_schema_flat/"
NS = "{http://www.w3.org/2001/XMLSchema-instance}noNamespaceSchemaLocation"
BREX = "DMC-S1000D-H-04-10-0301-00A-022A-D_001-00_EN-US.XML"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Offline(ET.Resolver):
    """Resolve the W3C reference only to the copy in the flat package."""
    def __init__(self, base):
        self.base = base
        self.used = {}

    def resolve(self, url, public_id, context):
        if url in ("http://www.w3.org/2001/xml.xsd", "https://www.w3.org/2001/xml.xsd"):
            dest = self.base / "xml.xsd"
        else:
            name = url.replace(chr(92), "/").split("/")[-1]
            if not re.fullmatch(r"[a-z0-9_-]+\.xsd", name):
                raise OSError("Unrecognised XSD import")
            dest = self.base / name
        if not dest.is_file() or dest.resolve().parent != self.base:
            raise OSError("Missing or external XSD import")
        self.used[dest.name] = digest(dest)
        return self.resolve_filename(str(dest), context)


def read(path):
    # No DTD retrieval, network access, XInclude or entity expansion.
    parser = ET.XMLParser(no_network=True, load_dtd=False, resolve_entities=False)
    return ET.fromstring(path.read_bytes(), parser=parser).getroottree()


def allowed(form, spec, value):
    if form == "single":
        return spec == value
    if form == "pattern":
        return re.fullmatch(spec, value) is not None
    if form == "range":
        m = re.fullmatch(r"([a-zA-Z]*)([0-9]+)~\1([0-9]+)", spec)
        if m:
            prefix, low, high = m.groups()
            if len(low) == len(high):
                fmt = re.escape(prefix) + r"[0-9]{" + str(len(low)) + "}"
                return bool(re.fullmatch(fmt, value)) and int(low) <= int(value[len(prefix):]) <= int(high)
    raise ValueError("Unsupported value form")


def check_rules(doc, schema_url, rules):
    failures, skips = [], []
    counters = Counter()
    for context in rules.findall(".//contextRules"):
        applies = context.get("rulesContext") in (None, "", schema_url)
        for rule in context.findall(".//structureObjectRule"):
            counters["total"] += 1
            if not applies:
                counters["out_of_context"] += 1
                continue
            ref = rule.find("brDecisionRef")
            key = ref.get("brDecisionIdentNumber") if ref is not None else "index-" + str(counters["total"])
            obj = rule.find("objectPath")
            permitted = [(n.get("valueForm"), n.get("valueAllowed")) for n in rule.findall("objectValue")]
            flag = obj.get("allowedObjectFlag") if obj is not None else None
            if flag == "2" and not permitted:
                skips.append(dict(rule=key, reason="advisory_text"))
                continue
            if flag not in ("0", "1", "2") or not obj.text:
                skips.append(dict(rule=key, reason="unsupported_structure"))
                continue
            try:
                selected = doc.xpath(obj.text, namespaces={k: v for k,v in obj.nsmap.items() if k}, regexp=False)
                violation = None
                if flag == "0" and bool(selected):
                    violation = "forbidden_path_matches"
                elif flag == "1" and not bool(selected):
                    violation = "required_path_absent"
                elif permitted and flag in ("1", "2"):
                    if not isinstance(selected, list):
                        raise ValueError("Non-node result")
                    values = ["".join(n.itertext()) if isinstance(n, ET._Element) else str(n) for n in selected]
                    if any(not any(allowed(form, spec, val) for form,spec in permitted) for val in values):
                        violation = "value_out_of_set"
                    counters["values_checked"] += len(values)
                if selected:
                    counters["matched_paths"] += 1
                counters["applied"] += 1
                if violation:
                    failures.append(dict(rule=key, reason=violation))
            except (ET.XPathError, TypeError, ValueError, re.error):
                skips.append(dict(rule=key, reason="unsupported_expression_or_value"))
    return dict(total=counters["total"], out_of_context=counters["out_of_context"],
                applied=counters["applied"], matched_paths=counters["matched_paths"],
                values_checked=counters["values_checked"], failed=len(failures), skipped=len(skips),
                failures=failures, skipped_rules=skips)


def validate(folder, resources, brex=BREX):
    resources = Path(resources).resolve()
    folder = Path(folder).resolve()
    if not folder.is_dir():
        raise ValueError("Input directory required")
    files = sorted((p for p in folder.rglob("*") if p.is_file() and p.suffix.lower() == ".xml"),
                   key=lambda p:p.relative_to(folder).as_posix())
    if not files:
        raise ValueError("No XML inputs")
    path = resources / brex
    if path.resolve().parent != resources or not path.is_file():
        raise ValueError("Supply the local Default BREX")
    rules = read(path)
    if not rules.findall(".//structureObjectRule"):
        raise ValueError("Missing Default BREX rules")
    flat = (resources / "xml_schema_flat").resolve()
    resolver = Offline(flat)
    parser = ET.XMLParser(no_network=True, resolve_entities=False, load_dtd=False)
    parser.resolvers.add(resolver)
    schemas = {}

    def get_schema(name):
        if not re.fullmatch(r"[a-z0-9_-]+\.xsd", name):
            raise ValueError("Invalid schema name")
        if name not in schemas:
            schemas[name] = ET.XMLSchema(ET.parse(str(flat/name), parser))
        return schemas[name]

    if not get_schema("brex.xsd").validate(rules):
        raise ValueError("Default BREX failed its own XML Schema")
    results = []
    for f in files:
        rec = dict(file=f.relative_to(folder).as_posix(),sha256=digest(f),xsd_valid=False)
        results.append(rec)
        if not f.resolve().is_relative_to(folder):
            raise ValueError("External XML path")
        try:
            doc = read(f)
        except ET.XMLSyntaxError as exc:
            rec["xsd_errors"] = [dict(line=exc.lineno, code="ILL_FORMED_XML")]
            continue
        root = doc.getroot()
        location = root.get(NS, "")
        if not location.startswith(BASE) or not re.fullmatch(r"[a-z0-9_-]+\.xsd", location[len(BASE):]):
            rec["xsd_errors"] = [dict(line=root.sourceline,code="UNSUPPORTED_ISSUE_OR_SCHEMA_URI")]
            continue
        name = location[len(BASE):]
        rec["schema"] = name
        schema = get_schema(name)
        rec["xsd_valid"] = schema.validate(doc)
        rec["xsd_errors"] = [dict(line=e.line, code=e.type_name) for e in schema.error_log]
        rec["brex"] = check_rules(doc, location, rules)
    totals = {k:sum(item.get("brex",{}).get(k,0) for item in results)
              for k in ("total","out_of_context","applied","matched_paths","values_checked","failed","skipped")}
    totals.update(xml_files=len(files), xsd_valid=sum(r["xsd_valid"] for r in results))
    if totals["applied"] + totals["out_of_context"] + totals["skipped"] != totals["total"]:
        raise RuntimeError("Rule count inconsistency")
    passed = totals["xsd_valid"]==len(files) and totals["failed"]==0 and totals["applied"]>0
    return dict(issue="6", screen="PASS" if passed else "FAIL", default_brex=path.name,
        resource_sha256={path.name:digest(path),**dict(sorted(resolver.used.items()))},
        scope="XSD plus a subset of structural Default BREX checks. No full BREX or release approval.",
        rules="XPath 1.0, flags 0/1/2, single, fixed-width ranges, Python full-match patterns. Applied counts include empty selections.",
        exclusions="Advisory text, project rules, editorial meaning, downstream applicability resolution and non-structural rules require separate checks.",
        counts=totals,documents=results)


if __name__ == "__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("folder", type=Path)
    cli.add_argument("--resources",required=True,type=Path,help="Folder containing xml_schema_flat/ and the Default BREX XML")
    cli.add_argument("--brex",default=BREX,help="Default BREX filename in the resources folder")
    cli.add_argument("--out",required=True,type=Path)
    args=cli.parse_args()
    if args.out.suffix.lower() != ".json":
        cli.error("--out must identify a JSON file")
    try:
        report=validate(args.folder,args.resources,args.brex)
    except (OSError,ValueError,RuntimeError,ET.Error) as exc:
        cli.error("Input or resource validation failed ("+type(exc).__name__+"). Check local Issue 6 resources.")
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(report,indent=2,ensure_ascii=True)+"\n",encoding="utf-8")
    print(json.dumps({"screen":report["screen"],**report["counts"]}))
    for r in report["documents"]:
        faults=r.get("xsd_errors",[])+r.get("brex",{}).get("failures",[])
        if faults:
            print(r["file"],json.dumps(faults))
    raise SystemExit(0 if report["screen"]=="PASS" else 1)

