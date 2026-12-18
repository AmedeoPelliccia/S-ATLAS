"""WD07 declarative extraction from an isolated, authenticated WD05 snapshot."""
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import sys
import tempfile


HERE = Path(__file__).resolve().parent
BASE = HERE.parent
WD06 = BASE / "wd06-21-50"
WD05 = BASE / "wd05-21-50"
SELECTORS_SHA256 = "565455bb36f43e3cd44190dfc7df2dc9feb76db7cd8b36284c05b5b2ce476579"
sys.path.insert(0, str(WD06))
try:
    import source06 as historical
    if Path(historical.__file__).resolve() != WD06 / "source06.py" or historical.WD05 != WD05:
        raise ImportError("Unexpected WD06 adapter origin")
finally:
    sys.path.pop(0)


def require(ok, label):
    if not ok:
        raise ValueError("WD07 projection stopped: " + label)


def _unique(items):
    result = {}
    for key, value in items:
        require(key not in result, "duplicate JSON key " + key)
        result[key] = value
    return result


def _invalid(token):
    raise ValueError("Unsupported numeric token " + token)


def decode(raw):
    return json.loads(raw.decode("utf8"), object_pairs_hook=_unique,
                      parse_float=_invalid, parse_constant=_invalid)


def _shape(obj, required, optional=""):
    keys = set(required.split())
    require(type(obj) is dict and keys <= obj.keys() <= keys.union(optional.split()), "unexpected schema")


def _path(path):
    require(type(path) is str and re.fullmatch(r"/[A-Za-z][A-Za-z_0-9]*", path), "ambiguous path")
    return path[1:]


def _field(obj, path):
    key = _path(path)
    require(type(obj) is dict and key in obj and obj[key] is not None, "missing " + path)
    return obj[key]


def _text(x):
    return type(x) is str and x.strip() != "" and x.strip() == x


def _scalar(node, spec, code, rev):
    kind = spec["type"]
    value = _field(node, spec["path"])
    if kind == "text":
        _shape(spec, "path type", "remove_prefix")
        if "remove_prefix" in spec:
            prefix = spec["remove_prefix"]
            require(_text(value) and type(prefix) is str and prefix and value.startswith(prefix),
                    "unrecognised prefix")
            value = value.removeprefix(prefix)
        require(_text(value), "invalid text")
    elif kind == "binding_ref":
        _shape(spec, "path type")
        require(spec["path"] == "/kamc" and value.endswith("-" + code), "invalid binding source")
        return code + "@" + rev
    elif kind == "boolean":
        _shape(spec, "path type")
        require(type(value) is bool, "invalid boolean")
    elif kind in ("integer", "integers"):
        if kind == "integers" or "unit" in spec:
            _shape(spec, "path type unit dimension" + (" count" if kind == "integers" else ""))
            require((spec["unit"], spec["dimension"]) == ("Hz", "frequency"), "frequency unit")
        else:
            _shape(spec, "path type")
        if kind == "integer":
            require(type(value) is int, "invalid integer")
        else:
            require(type(value) is list and type(spec["count"]) is int and len(value) == spec["count"]
                    and all(type(v) is int for v in value) and len(set(value)) == len(value),
                    "invalid integer series")
    elif kind == "quantity":
        _shape(spec, "path type unit dimension")
        require((spec["unit"], spec["dimension"]) == ("m/s2", "acceleration")
                and spec["path"] in ("/upper_m_s2", "/upper_limit_m_s2"), "acceleration unit")
        require(_text(value) and re.fullmatch(r"(?:0|[1-9][0-9]{0,8})(?:\.[0-9]{1,9})?", value),
                "invalid decimal string")
        return {"value": value, "unit": spec["unit"]}
    else:
        raise ValueError("Unsupported selector type " + str(kind))
    return value


def _table(node, spec, code, rev):
    _shape(spec, "path type header_path header rows key columns")
    columns = _field(node, spec["header_path"])
    raw = _field(node, spec["path"])
    require(type(columns) is list and columns == spec["header"] and all(map(_text, columns))
            and len(columns) == len(set(columns)), "ambiguous heading")
    require(type(raw) is list and len(raw) == spec["rows"] > 0, "record count")
    result, seen = [], set()
    for item in raw:
        require(type(item) is list and len(item) == len(columns), "record width")
        row = dict(zip(columns, item, strict=True))
        converted = {k: _scalar(row, s, code, rev) for k, s in spec["columns"].items()}
        key = tuple(converted[k] for k in spec["key"])
        require(key and key not in seen, "duplicate logical observation")
        seen.add(key)
        result.append(converted)
    return result


def _csv(raw, layout):
    _shape(layout, "header rows")
    reader = csv.reader(io.StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
    header = next(reader, None)
    require(header and header == layout["header"] and len(header) == len(set(header)), "CSV header")
    rows = []
    for row in reader:
        require(len(row) == len(header), "CSV width")
        rows.append(dict(zip(header, row, strict=True)))
    require(len(rows) == layout["rows"] > 0, "CSV row count")
    return rows


def _column(rows, spec):
    mode = spec["select"]
    _shape(spec, "path type select" + (" where" if mode == "one" else ""))
    require(spec["type"] == "text", "invalid column type")
    if mode == "one":
        require(type(spec["where"]) is dict and len(spec["where"]) == 1, "ambiguous filter")
        key, expected = next(iter(spec["where"].items()))
        require(all(key in row for row in rows), "missing filter source")
        rows = [r for r in rows if (_text(r[key]) if expected == "$nonempty" else r[key] == expected)]
        require(len(rows) == 1, "ambiguous CSV selection")
    values = [_field(row, spec["path"]) for row in rows]
    require(values and all(map(_text, values)), "invalid CSV field")
    if mode == "column":
        return values
    require(mode in ("one", "uniform") and len(set(values)) == 1, "conflicting CSV values")
    return values[0]


def catalogue():
    raw = (HERE / "selectors.json").read_bytes()
    require(sha256(raw).hexdigest() == SELECTORS_SHA256, "selector digest")
    result = decode(raw)
    _shape(result, "format revision namespace on_error contracts selectors")
    require((result["format"], result["revision"], result["on_error"]) ==
            ("S-ATLAS-Selectors/0.7", "01", "STOP"), "catalogue revision")
    return result


def _bound(folder, manifest):
    sources, files = {}, {}
    for entry in manifest["files"]:
        code = entry["kamc"].rsplit("-", 1)[-1]
        name = Path(entry["path"]).name
        require(entry["path"] == f"payloads/{entry['tcn']}/{name}", "unexpected payload path")
        raw = (folder / entry["path"]).read_bytes()
        digest = sha256(raw).hexdigest()
        require(digest == entry["sha256"], "payload hash")
        binding = {k: entry[k] for k in ("kamc", "rev", "tcn")}
        source = sources.setdefault(code, dict(**binding, files={}))
        require(all(source[k] == v for k,v in binding.items()) and name not in files,
                "ambiguous source " + code)
        source["files"][name] = digest
        files[name] = raw
    return sources, files


def _extract(raw, mapping, kamc):
    code, rev = mapping["source"], mapping["revision"]
    if "csv" in mapping:
        node = _csv(raw, mapping["csv"])
        documents = node
    else:
        node = decode(raw)
        documents = [node]
    for doc in documents:
        require(_field(doc, "/kamc") == kamc and _field(doc, "/rev") == rev, "payload revision")
    for fact, spec in mapping["fields"].items():
        if "csv" in mapping:
            value = _column(node, spec)
        elif spec["type"] == "records":
            value = _table(node, spec, code, rev)
        else:
            value = _scalar(node, spec, code, rev)
        yield fact, value


def _map(catalog, ids, context, facts, folder):
    receipt, manifest, sources, files = context
    for alias in ids:
        mapping = catalog["selectors"][alias]
        _shape(mapping, "source revision role file fields", "csv envelope")
        code, name = mapping["source"], mapping["file"]
        kamc = catalog["namespace"] + code
        src = sources.get(code)
        rows = [r for r in manifest["rows"] if r["kamc"] == kamc]
        require(src and src["kamc"] == kamc and src["rev"] == mapping["revision"]
                and len(rows) == 1 and rows[0]["tcn"] == src["tcn"] and rows[0]["rev"] == src["rev"]
                and rows[0]["role"] == mapping["role"] and name in src["files"],
                "unresolved role or revision " + alias)
        evidence = dict(selector=alias, event=receipt["event"], cepc=receipt["cepc"], kamc=kamc,
                        rev=src["rev"], tcn=src["tcn"], file=name, sha256=src["files"][name])
        for fact, value in _extract(files[name], mapping, kamc):
            require(fact not in facts, "duplicate target " + fact)
            facts[fact] = value
            facts["provenance"][fact] = dict(**evidence, path=mapping["fields"][fact]["path"])
        if "envelope" in mapping:
            require(mapping["envelope"] == "disposition/BH0002.json", "unknown envelope")
            signed = (folder / mapping["envelope"]).read_bytes()
            digest = sha256(signed).hexdigest()
            require(digest == manifest["disposition_sha256"]
                    and decode(signed)["body"]["record_sha256"] == src["files"][name],
                    "disposition binding")
            facts["disposition_sha256"] = digest
            facts["provenance"]["disposition_sha256"] = dict(**evidence, path=mapping["envelope"])


def _key(receipt):
    return receipt["contract"] + "@" + receipt["contract_revision"]


def _project(folder, report, catalog):
    manifests = historical._manifests(folder)
    seen, issued, events, used, routes = {}, {}, [], set(), set()
    for receipt in report["receipts"]:
        package = manifests[receipt["cepc"]]
        key = _key(receipt)
        require(receipt["seq"] == len(events) + 1 and receipt["event"] not in seen, "event order")
        require(key == _key(package) and key in catalog["contracts"], "unmapped contract revision")
        route = catalog["contracts"][key]
        _shape(route, "current", "prior membership")
        routes.add(key)
        facts = {k: receipt[k] for k in ("event", "seq", "cepc", "contract", "contract_revision",
                                         "purpose", "tcns", "retry_of", "duplicate_effect")}
        facts.update(src=package["src"], dst=package["dst"], scope=package["scope"], provenance={},
                     receipt_sha256=receipt["entry_hash"], receipt_verdict=receipt["verdict"],
                     receipt_release=receipt["publication_release"], corrects=None)
        if receipt["retry_of"] is not None:
            previous = seen[receipt["retry_of"]][0]
            facts["retry_same"] = all(receipt[k] == previous[k] for k in (
                "cepc", "dispatch_hash", "manifest_sha256", "payload_root", "tcns", "contract",
                "contract_revision", "purpose", "target", "applicability"))
        if package["corrects"] is not None:
            old = issued[package["corrects"]]
            facts.update(corrects=old["cepc"], correction_valid=historical._correction(old, package))
        sources, files = _bound(folder, package)
        facts["sources"] = sources
        current = receipt, package, sources, files
        _map(catalog, route["current"], current, facts, folder)
        used.update(route["current"])
        if "prior" in route:
            prior = route["prior"]
            _shape(prior, "event contract same_payload selectors")
            earlier = seen.get(prior["event"])
            require(earlier and _key(earlier[0]) == prior["contract"], "missing earlier plan")
            common = prior["same_payload"]
            require(common in files and earlier[3].get(common) == files[common], "different plan drawing")
            _map(catalog, prior["selectors"], earlier, facts, folder)
            used.update(prior["selectors"])
        if "membership" in route:
            check_membership(route["membership"], facts)
        seen[receipt["event"]] = current
        issued[package["serial"]] = package
        events.append(facts)
    require(len(issued) == 15 and len(events) == 16 and used == catalog["selectors"].keys()
            and routes == catalog["contracts"].keys(), "catalogue coverage")
    return events


def check_membership(check, facts):
    _shape(check, "table column allowed")
    require(all(row[check["column"]] in facts[check["allowed"]] for row in facts[check["table"]]),
            "observation outside permitted tones")


def load_verified(pin: str, root=None) -> list[dict]:
    """Verify every file before projecting the fixed selector catalogue against that copy."""
    source = WD05 / "evidence" if root is None else Path(root)
    with tempfile.TemporaryDirectory(prefix="satlas-wd07-") as tmp:
        folder = Path(tmp).absolute() / "evidence"
        historical._snapshot(source, folder)
        report = historical.verify05.audit(folder, pin)
        require(report["status"] == "VERIFIED_SYNTHETIC_REPLAY" and report["anchor"] == pin,
                "unverified snapshot")
        return _project(folder, report, catalogue())
