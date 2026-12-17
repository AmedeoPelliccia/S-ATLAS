"""Independent X21 0.2.0 fixture audit, separate from XML Schema and BREX."""
from copy import deepcopy
from pathlib import Path
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET


ACT = "AMPEL360-A-00-00-0000-00A-00WA-D"
PCT = "AMPEL360-A-00-00-0000-00A-00PA-D"
COMMON = "AMPEL360-A-21-20-0000-00A-042A-A"
BREX = "S1000D-H-04-10-0301-00A-022A-D"
BRANCH = {
    "STD": ("AMPEL360-A-21-50-0100-00A-040A-A", "AMPEL360-A-21-90-0000-00A-042A-A"),
    "CUSTOM": ("AMPEL360-B-21-50-0100-00A-040A-A", "AMPEL360-B-21-90-0000-00A-042A-A"),
}
REVISED = {PCT, *(pair[0] for pair in BRANCH.values())}
# Retain a separate oracle for this specific simulation. Source of the eight
# baseline digests is the X21 0.1.0 applicability report. Five XMLs stay active.
BASELINE = {
    ("current", ACT): "9e3c093767803ca90b1cbd69daf0afa71bd1aa8b8e133ac60007649e7ffbf90a",
    ("current", PCT): "666ab5f9e0cf325b8ca959c265374e5e0b01375ebfd17bead8b891a1d0451bba",
    ("current", COMMON): "ddd0bccf9487bdbae20f2882835b4341f0d65eed3cbdbcd39055d50f378e3b98",
    ("current", BRANCH["STD"][1]): "e0ca0c33c89cbc7536eec36862ec22dfe67f9cf9e28bb6a7a4ad8b27740f59c5",
    ("current", BRANCH["CUSTOM"][1]): "bf2b6c09dd06f4f9bfca8fcf6109e935e55544a7691a8b1040a7ab4c8730d82b",
    ("history", PCT): "904934a97a820247f12da202a86b564664797fe003b20a79d1f4f62466bdac9e",
    ("history", BRANCH["STD"][0]): "6ef5d0554767bbc54283ec9548ad3dd8dbbeb92515c6be83da0ad5d696682157",
    ("history", BRANCH["CUSTOM"][0]): "42fbc2b6d0fe79b1a4e6ce6ce59506499970c9d40c6930d2adcb23f3eb5113bb",
}
OLD_LOAD = "The support transmits the pack loads to the supporting structure."
LOAD_WORDING = {
    "STD": [
        "The cooling pack mounting frame is the next higher assembly (NHA) of the support.",
        "The support transfers the cooling pack loads to the NHA.",
    ],
    "CUSTOM": ["The support transfers the cooling pack loads to the cabin floor crossbeam."],
}
RECEIVERS = {"STD": "cooling pack mounting frame", "CUSTOM": "cabin floor crossbeam"}
PART = {"STD": "SIM-2150-682", "CUSTOM": "SIM-2150-597"}
OPTION = {
    "STD": {"series": "STD", "mountCode": "SUP-I", "cabinConfig": "CAB-STD"},
    "CUSTOM": {"series": "CUSTOM", "mountCode": "SUP-L", "cabinConfig": "CAB-ISO"},
}
MSN = {"001": "STD", "002": "STD", "003": "STD", "004": "CUSTOM", "005": "CUSTOM"}
KEYS = {"SerialNo", "series", "mountCode", "cabinConfig"}
SCHEMAS = {ACT: "appliccrossreftable", PCT: "prdcrossreftable"}
SCHEMA_ATTR = "{http://www.w3.org/2001/XMLSchema-instance}noNamespaceSchemaLocation"
SCHEMA_DIR = "http://www.s1000d.org/S1000D_6/xml_schema_flat/"
STATUS = "./identAndStatusSection/dmStatus"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def one(node, path):
    found = node.findall(path)
    check(len(found) == 1, f"Expected exactly one {path} in {node.tag}")
    return found[0]


def code(parent):
    fields = one(parent, "dmCode").attrib
    return ("{modelIdentCode}-{systemDiffCode}-{systemCode}-{subSystemCode}"
            "{subSubSystemCode}-{assyCode}-{disassyCode}{disassyCodeVariant}-"
            "{infoCode}{infoCodeVariant}-{itemLocationCode}").format(**fields)


def reference(root, where, target):
    ident = one(root, where + "/dmRef/dmRefIdent")
    check([n.tag for n in ident] == ["dmCode"] and code(ident) == target,
          f"Expected a baseline-relative reference to {target} in {where}")


def read_dm(path, historical):
    raw = path.read_bytes()
    check(b"<!DOCTYPE" not in raw.upper(), "DTD outside fixture profile")
    root = ET.fromstring(raw)
    ident = one(root, "./identAndStatusSection/dmAddress/dmIdent")
    dmc = code(ident)
    work = "02" if dmc in REVISED and not historical else "01"
    check(path.name == f"DMC-{dmc}_000-{work}_EN-US.XML", f"Unexpected identifier or issue in {path.name}")
    check(one(ident, "issueInfo").attrib == {"issueNumber": "000", "inWork": work}, dmc + " issue")
    check(one(ident, "language").attrib == {"languageIsoCode": "en", "countryIsoCode": "US"}, dmc + " language")
    schema = SCHEMA_DIR + SCHEMAS.get(dmc, "descript") + ".xsd"
    check(root.tag == "dmodule" and root.get(SCHEMA_ATTR) == schema, dmc + " schema")
    state = one(root, STATUS)
    check(state.get("issueType") == "new" and one(state, "security").get("securityClassification") == "01",
          dmc + " status")
    check([n.tag for n in one(state, "qualityAssurance")] == ["unverified"], dmc + " quality")
    reference(state, "brexDmRef", BREX)
    if dmc != ACT:
        reference(state, "applicCrossRefTableRef", ACT)
    ref_count = 1 + int(dmc != ACT)
    if dmc == ACT:
        reference(root, "content/refs", PCT)
        reference(root, "content/applicCrossRefTable/productCrossRefTableRef", PCT)
        ref_count += 2
    for detail, system in BRANCH.values():
        if dmc == system:
            reference(root, "content/refs", detail)
            ref_count += 1
    check(len(root.findall(".//dmRef")) == ref_count, dmc + " extra reference")
    return dmc, root, hashlib.sha256(raw).hexdigest()


def clauses(root, dmc):
    ap = one(root, STATUS + "/applic")
    check(len(root.findall(".//applic")) == 1, dmc + " unexpected inline applicability")
    display = one(ap, "displayText/simplePara").text
    series = next((name for name, pair in BRANCH.items() if dmc in pair), None)
    if series is None:
        check([n.tag for n in ap] == ["displayText"] and display == "All", dmc + " common applicability")
        return {}
    check([n.tag for n in ap] == ["displayText", "evaluate"], dmc + " applicability shape")
    op = one(ap, "evaluate")
    check(op.get("andOr") == "and" and [n.tag for n in op] == ["assert"] * 3, dmc + " expected conjunction")
    check(all(n.get("applicPropertyType") == "prodattr" for n in op), dmc + " predicate type")
    terms = {n.get("applicPropertyIdent"): n.get("applicPropertyValues") for n in op}
    check(terms == OPTION[series] and display == " / ".join(OPTION[series].values()), dmc + " option mismatch")
    return terms


def rows(root, serials):
    products = {}
    for row in one(root, "content/productCrossRefTable"):
        check(row.tag == "product" and len(row) == len(KEYS), "Malformed PCT row")
        check(all(n.tag == "assign" and n.get("applicPropertyType") == "prodattr" for n in row), "PCT type")
        entry = {n.get("applicPropertyIdent"): n.get("applicPropertyValue") for n in row}
        check(set(entry) == KEYS, "PCT keys differ from ACT")
        serial = entry.pop("SerialNo")
        check(serial in serials and serial not in products, f"Unexpected or duplicate MSN {serial}")
        check(entry == OPTION[MSN[serial]], f"Incorrect configuration for MSN {serial}")
        products[serial] = entry
    check(set(products) == set(serials), "Incomplete PCT")
    return products


def tree(node):
    """XML equality in this controlled profile, ignoring indentation and attribute order."""
    return node.tag, node.attrib, (node.text or "").strip(), (node.tail or "").strip(), tuple(map(tree, node))


def audit_revision(series, previous, current):
    """Only the in-work number and the supported load-path text may change."""
    body = " ".join(" ".join(current.itertext()).split())
    check(not re.search(r"\b(?:primary|secondary)\s+structure\b", body, re.I),
          series + " unsupported structural classification")
    if series == "CUSTOM":
        check(not re.search(r"\b(?:NHA|next higher assembly)\b", body, re.I),
              "CUSTOM false NHA attribution")
    expected = deepcopy(previous)
    one(expected, "./identAndStatusSection/dmAddress/dmIdent/issueInfo").set("inWork", "02")
    path = "content/description/levelledPara[1]"
    block = one(expected, path)
    check(len(block) == 4 and block[-1].tag == "para" and block[-1].text == OLD_LOAD,
          series + " archived 21-50 content")
    block.remove(block[-1])
    for sentence in LOAD_WORDING[series]:
        ET.SubElement(block, "para").text = sentence
    check([n.text for n in one(current, path).findall("para")[2:]] == LOAD_WORDING[series],
          series + " incorrect load-path wording")
    check(tree(expected) == tree(current), series + " unexpected 21-50 revision delta")
    return {"dmc": BRANCH[series][0], "from": "000-01", "to": "000-02",
            "mode": "NHA" if series == "STD" else "NAMED_RECEIVER",
            "receiver": RECEIVERS[series], "sentences": LOAD_WORDING[series]}


def audit(folder):
    folder = Path(folder)
    current, history, hashes, observed = {}, {}, {}, {}
    for label, store in (("current", current), ("history", history)):
        for path in sorted((folder / label).rglob("*")):
            if path.suffix.lower() != ".xml":
                continue
            dmc, root, digest = read_dm(path, label == "history")
            check(dmc not in store, f"Duplicate {label} DMC {dmc}")
            store[dmc] = root
            observed[label, dmc] = digest
            hashes[path.relative_to(folder).as_posix()] = digest
    check(set(history) == REVISED, "Expected archived PCT and both 21-50 predecessors")
    check(set(current) == {ACT, PCT, COMMON, *BRANCH["STD"], *BRANCH["CUSTOM"]}, "Current DMC set mismatch")
    for (label, dmc), digest in BASELINE.items():
        check(observed[label, dmc] == digest, f"Baseline bytes changed in {label} {dmc}")
    changes = {series: audit_revision(series, history[detail], current[detail])
               for series, (detail, _) in BRANCH.items()}
    attrs = one(current[ACT], "content/applicCrossRefTable/productAttributeList")
    check(len(attrs) == 4 and {n.get("id") for n in attrs.findall("productAttribute")} == KEYS, "ACT attributes")
    check([n.get("id") for n in attrs if n.get("productIdentifier") == "primary"] == ["SerialNo"], "ACT primary")
    for dmc, root in history.items():
        clauses(root, dmc)
    expressions = {k: clauses(v, k) for k, v in current.items()}
    old = rows(history[PCT], {"001", "002", "003"})
    active = rows(current[PCT], MSN)
    check(all(active[k] == v for k, v in old.items()), "Prior serial changed")
    for dmc in set(current) - {ACT, PCT}:
        body = " ".join(one(current[dmc], "content/description").itertext())
        tokens = set(re.findall(r"\b(?:SIM-2150|SUP|CAB)-[A-Z0-9-]+\b", body, re.I))
        expected = set()
        if expressions[dmc]:
            series = expressions[dmc]["series"]
            expected = {OPTION[series]["mountCode"], OPTION[series]["cabinConfig"]}
            if dmc == BRANCH[series][0]:
                expected.add(PART[series])
                check(f"the {series} configuration" in body, dmc + " series label")
        check(tokens == expected, dmc + " missing or foreign component in text")
    matrix = {}
    for sn, product in sorted(active.items()):
        selected = {k for k, terms in expressions.items() if terms.items() <= product.items()}
        series = MSN[sn]
        check(selected == {ACT, PCT, COMMON, *BRANCH[series]}, f"Applicability mismatch for MSN {sn}")
        for dmc in selected:
            for ref in current[dmc].findall(".//dmRefIdent"):
                check(code(ref) in selected | {BREX}, f"Dangling reference for MSN {sn}")
        matrix[sn] = {**product, "part_number": PART[series], "descriptive_dmc": sorted(selected - {ACT, PCT}),
                      "load_path_mode": changes[series]["mode"], "load_receiver": RECEIVERS[series]}
    return {"result": "PASS", "profile": "X21 0.2.0 simulation, unverified drafts only",
            "baseline_xml_preserved": len(BASELINE), "revised_21_50": changes,
            "current_xml": len(current), "history_xml": len(history), "sha256": hashes,
            "external_brex_reference_only": BREX, "pct_000-01": sorted(old), "pct_000-02": sorted(active),
            "added_msn": sorted(active.keys() - old.keys()), "unchanged_msn": sorted(old),
            "cross_series_leaks": 0, "applicability_by_msn": matrix}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python audit_dm.py output/csdb")
    print(json.dumps(audit(Path(sys.argv[1])), indent=2, sort_keys=True))
