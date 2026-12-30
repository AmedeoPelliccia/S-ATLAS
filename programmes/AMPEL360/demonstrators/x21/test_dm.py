"""Mutation tests for the X21 0.2.0 XML fixture. Requires only the standard library.

The optional export is deliberately false evidence for a separate XSD check.
It must stay outside the CSDB. All changes used by the tests are temporary.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET

from audit_dm import audit, BRANCH, PCT


def filename(dmc, work="02"):
    return f"DMC-{dmc}_000-{work}_EN-US.XML"


def run(folder, export_false_nha=None):
    source = Path(folder).resolve()
    initial = audit(source)
    if export_false_nha is not None:
        export_false_nha = Path(export_false_nha).resolve()
        if export_false_nha.is_relative_to(source) or export_false_nha.exists():
            raise ValueError("Provide a new export directory outside the CSDB")
    std = filename(BRANCH["STD"][0])
    custom = filename(BRANCH["CUSTOM"][0])
    receiver = "The support transfers the cooling pack loads to the cabin floor crossbeam."
    shorthand = "The support transfers the cooling pack loads to the NHA."
    false_text = "The support transfers the cooling pack loads to the next higher assembly (NHA)."
    # Each control makes one targeted edit in a fresh copy. The expected
    # rejection must come from the intended gate, not a malformed XML file.
    cases = [
        ("CUSTOM false NHA attribution", "current", custom, receiver, false_text, "false NHA attribution"),
        ("CUSTOM unexplained acronym", "current", custom, receiver, shorthand, "false NHA attribution"),
        ("CUSTOM incorrect receiver", "current", custom, "cabin floor crossbeam",
         "cooling pack mounting frame", "incorrect load-path wording"),
        ("CUSTOM unsupported classification", "current", custom, "cabin floor crossbeam",
         "primary structure", "unsupported structural classification"),
        ("STD receiver imported from CUSTOM", "current", std, shorthand, receiver, "incorrect load-path wording"),
        ("STD wrong parent assembly", "current", std, "cooling pack mounting frame",
         "cabin floor crossbeam", "incorrect load-path wording"),
        ("STD unsupported classification", "current", std, "the NHA.", "the primary structure.",
         "unsupported structural classification"),
        ("STD stale generic wording", "current", std, shorthand,
         "The support transmits the pack loads to the supporting structure.", "incorrect load-path wording"),
        ("Out-of-scope change to bracket", "current", custom, "5 diagonal ribs", "6 diagonal ribs",
         "unexpected 21-50 revision delta"),
        ("Effectivity broadened", "current", std, 'andOr="and"', 'andOr="or"', "unexpected 21-50 revision delta"),
        ("Unexpected QA status", "current", custom, "<unverified />", "<firstVerification />", "quality"),
        ("Stale work version", "current", custom, 'inWork="02"', 'inWork="01"', " issue"),
        ("Archived support altered", "history", filename(BRANCH["STD"][0], "01"),
         "supporting structure.", "NHA.", "Baseline bytes changed"),
        ("Archived PCT altered", "history", filename(PCT, "01"), 'applicPropertyValue="003"',
         'applicPropertyValue="004"', "Baseline bytes changed"),
        ("Wrong 21-90 reference", "current", filename(BRANCH["CUSTOM"][1], "01"),
         'systemDiffCode="B" systemCode="21" subSystemCode="5"',
         'systemDiffCode="A" systemCode="21" subSystemCode="5"', "baseline-relative reference"),
    ]
    blocked = []
    for label, region, name, original, replacement, expected in cases:
        with TemporaryDirectory() as temp:
            copy = Path(temp) / "csdb"
            shutil.copytree(source, copy)
            path = copy / region / name
            data = path.read_bytes()
            if data.count(original.encode("utf-8")) != 1:
                raise AssertionError(f"Mutation target missing or ambiguous in {label}")
            changed = data.replace(original.encode("utf-8"), replacement.encode("utf-8"))
            ET.fromstring(changed)
            path.write_bytes(changed)
            try:
                audit(copy)
            except ValueError as exc:
                if expected not in str(exc):
                    raise AssertionError(f"Unexpected rejection in {label}") from exc
                blocked.append({"test": label, "rejected_by": str(exc)})
                if label == "CUSTOM false NHA attribution":
                    false_bytes = changed
            else:
                raise AssertionError(f"False acceptance in {label}")
    if initial != audit(source):
        raise AssertionError("Original CSDB changed during mutation testing")
    if export_false_nha is not None:
        export_false_nha.mkdir(parents=True, exist_ok=False)
        (export_false_nha / custom).write_bytes(false_bytes)
    return {"result": "PASS", "profile": "X21 0.2.0 XML mutations",
            "tests_passed": len(blocked), "mutations_blocked": blocked,
            "false_nha": {"file": custom, "sentence": false_text,
                          "sha256": hashlib.sha256(false_bytes).hexdigest(),
                          "semantic_audit": "REJECTED",
                          "scope": "Well-formed XML. XSD and BREX checks run separately."}}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("folder", type=Path)
    cli.add_argument("--export-false-nha", type=Path,
                     help="New directory for the deliberately false CUSTOM example")
    options = cli.parse_args()
    print(json.dumps(run(options.folder, options.export_false_nha), indent=2))
