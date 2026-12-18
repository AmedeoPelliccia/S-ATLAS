"""Read the signed 21-50 example into L-BREX facts. No executable payload is loaded."""
from contextlib import closing
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
import shutil
import sqlite3
import stat
import sys
import tempfile


WD05 = Path(__file__).resolve().parent.parent / "wd05-21-50"
# Import trusted sibling code only. The optional evidence directory is never on sys.path.
sys.path.insert(0, str(WD05))
try:
    import verify05
    for _module in ("verify05", "journal05", "merkle05", "pki05", "verify04"):
        if Path(sys.modules[_module].__file__).resolve() != WD05 / (_module + ".py"):
            raise ImportError("Unexpected WD05 module origin: " + _module)
finally:
    sys.path.pop(0)


def _require(condition, label):
    if not condition:
        raise ValueError("WD06 evidence projection: " + label)


def _snapshot(source, target):
    """Copy regular files only. Reject symlinks, Windows junctions and special files."""
    info = source.lstat()
    _require(stat.S_ISDIR(info.st_mode) and not _link(info), "unsafe directory")
    target.mkdir()
    for path in source.iterdir():
        info = path.lstat()
        _require(not _link(info), "link in evidence")
        if stat.S_ISDIR(info.st_mode):
            _snapshot(path, target / path.name)
        else:
            _require(stat.S_ISREG(info.st_mode), "special file in evidence")
            shutil.copyfile(path, target / path.name, follow_symlinks=False)


def _link(info):
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)
    )


def _manifests(folder):
    uri = (folder / "register05.sqlite").as_uri() + "?mode=ro&immutable=1"
    with closing(sqlite3.connect(uri, uri=True)) as db:
        db.execute("PRAGMA trusted_schema=OFF")
        db.execute("PRAGMA query_only=ON")
        return {key: json.loads(raw) for key, raw in
                db.execute("SELECT cepc, manifest FROM ssot_dispatch ORDER BY seq")}


def _one(values, name):
    distinct = set(values)
    _require(len(distinct) == 1 and all(distinct), "missing or ambiguous " + name)
    return distinct.pop()


def _decode(name, raw, facts):
    if name in ("PB0001.csv", "PB0002.csv"):
        rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline="")))
        if name == "PB0001.csv":
            facts.update(bom_interfaces=[row["interface"] for row in rows],
                         bom_support=_one((r["part"] for r in rows if r["kind"] == "support"), "support"))
        else:
            # This fixture has a serialised bracket and an unserialised support.
            _require(len(rows) == 2, "as-built pair")
            facts.update(asbuilt_serial=_one((r["serial"] for r in rows if r["serial"]), "bracket serial"),
                         asbuilt_part=_one((r["part"] for r in rows if not r["serial"]), "as-built support"))
            for key in ("msn", "station", "interface"):
                facts["asbuilt_" + key] = _one((r[key] for r in rows), "as-built " + key)
        return
    if name not in ("MB0001.json", "BH0002.json", "WT0003.json", "QC0002.json"):
        return
    data = json.loads(raw)
    if name == "MB0001.json":
        facts.update(interface=data["interface"], interface_part=data["subject"],
                     occurrence=data["occurrence"], load_receiver=data["load_receiver"],
                     nha=data["next_higher_assembly"], substantiation=data["installation_substantiation"],
                     stress_record=data["stress_record"], product_record=data["product_record"],
                     station=data["station"], series=data["series"])
    elif name == "BH0002.json":
        facts.update(decision=data["decision"], authority_msn=data["msn"],
                     authority_serial=data["bracket_serial"], authority_support=data["support"],
                     authority_request=data["request"], authority_layout=data["layout"],
                     authority_station=data["station"], authority_part=data["support_part"],
                     authority_series=data["series"],
                     authority_manufacturing=data["manufacturing_release"],
                     authority_publication=data["publication_release"])
    elif name == "WT0003.json":
        facts.update(install_msn=data["msn"], install_serial=data["bracket_serial"],
                     install_support=data["support"], install_part=data["support_part"],
                     install_layout=data["layout"], install_request=data["request"],
                     install_occurrence=data["occurrence"], install_station=data["station"],
                     install_series=data["series"])
    else:
        facts.update(compliance_closed=data["compliance_closed"], finding=data["finding"])


def _read_sources(folder, manifest, facts):
    sources = {}
    for entry in manifest["files"]:
        code = entry["kamc"].rsplit("-", 1)[-1]
        name = Path(entry["path"]).name
        _require(entry["path"] == f"payloads/{entry['tcn']}/{name}", "payload path")
        raw = (folder / entry["path"]).read_bytes()
        digest = sha256(raw).hexdigest()
        _require(digest == entry["sha256"], "payload hash")
        binding = {k: entry[k] for k in ("kamc", "rev", "tcn")}
        source = sources.setdefault(code, dict(**binding, files={}))
        _require(all(source[k] == v for k, v in binding.items()) and name not in source["files"],
                 "ambiguous source " + code)
        source["files"][name] = digest
        _decode(name, raw, facts)
        if name == "BH0002.json":
            signed = (folder / "disposition/BH0002.json").read_bytes()
            facts["disposition_sha256"] = sha256(signed).hexdigest()
            _require(facts["disposition_sha256"] == manifest["disposition_sha256"]
                     and json.loads(signed)["body"]["record_sha256"] == digest, "disposition binding")
    facts["sources"] = sources


def _correction(previous, current):
    older = {row["kamc"]: row["tcn"] for row in previous["rows"]}
    newer = current["rows"]
    return (previous["cepc"] != current["cepc"]
            and previous["serial"] == current["corrects"]
            and len(older) == len(newer) == len({row["tcn"] for row in newer})
            and older == {row["kamc"]: row["prior"] for row in newer}
            and set(older.values()).isdisjoint(row["tcn"] for row in newer))


def _project(folder, report):
    manifests = _manifests(folder)
    seen, issued, events = {}, {}, []
    for receipt in report["receipts"]:
        cepc = receipt["cepc"]
        package = manifests[cepc]
        _require(receipt["seq"] == len(events) + 1 and receipt["event"] not in seen, "event order")
        facts = {k: receipt[k] for k in ("event", "seq", "cepc", "contract", "contract_revision",
                                         "purpose", "tcns", "retry_of", "duplicate_effect")}
        facts.update(src=package["src"], dst=package["dst"], scope=package["scope"],
                     receipt_sha256=receipt["entry_hash"], receipt_verdict=receipt["verdict"],
                     receipt_release=receipt["publication_release"], corrects=None)
        if receipt["retry_of"] is not None:
            previous = seen[receipt["retry_of"]]
            facts["retry_same"] = all(receipt[k] == previous[k] for k in (
                "cepc", "dispatch_hash", "manifest_sha256", "payload_root", "tcns", "contract",
                "contract_revision", "purpose", "target", "applicability"))
        if package["corrects"] is not None:
            old = issued[package["corrects"]]
            facts.update(corrects=old["cepc"], correction_valid=_correction(old, package))
        _read_sources(folder, package, facts)
        seen[receipt["event"]] = receipt
        issued[package["serial"]] = package
        events.append(facts)
    _require(len(issued) == 15 and len(events) == 16, "fixture population")
    return events


def load_verified(pin: str, root=None) -> list[dict]:
    """Audit the private copy and project that exact copy in signed append order."""
    source = WD05 / "evidence" if root is None else Path(root)
    with tempfile.TemporaryDirectory(prefix="satlas-wd06-") as tmp:
        folder = Path(tmp).absolute() / "evidence"
        _snapshot(source, folder)
        report = verify05.audit(folder, pin)
        _require(report["status"] == "VERIFIED_SYNTHETIC_REPLAY" and report["anchor"] == pin,
                 "unverified snapshot")
        return _project(folder, report)
