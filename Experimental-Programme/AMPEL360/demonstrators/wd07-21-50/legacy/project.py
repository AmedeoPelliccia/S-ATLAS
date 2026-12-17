"""Replay static tip screening from a pinned, unsigned CLDB 0.1.0 extract."""
import argparse
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
EXCERPT_SHA256 = "b26f4ef8439c8288a3bfd2ef273d9d4d08941408a092a8c0748825c4a95faa26"


def check(ok, reason):
    if not ok:
        raise ValueError("Static study: " + reason)


def digest(raw):
    return sha256(raw).hexdigest()


def read_archive(source_root=None):
    raw = (HERE / "excerpts.json").read_bytes()
    check(digest(raw) == EXCERPT_SHA256, "extract hash mismatch")
    files = json.loads(raw)["files"]
    for path, data in files.items():
        if "whole" in data:
            check(digest(data["whole"].encode()) == data["sha256"], "rule hash")
        if source_root is not None:
            original = (Path(source_root) / path).read_bytes()
            check(digest(original) == data["sha256"], "source hash " + path)
            for line, row in data.get("lines", {}).items():
                check(original.splitlines(keepends=True)[int(line)-1] == row.encode(),
                      "original line " + path + " #" + line)
    return files


def project(source_root=None):
    files = read_archive(source_root)
    entries = []
    for scenario in ("A", "C"):
        rule_file = files[f"events/{scenario}.json"]
        rule = json.loads(rule_file["whole"], parse_float=Decimal)["change"]
        check(rule["new_revision"] == "G1-" + scenario and rule["scenario"] == scenario
              and rule["scope"] == "21-50/G1" and rule["applicability"] == "G1-family-only"
              and rule["units"]["tip"] == "mm" and rule["tip_mm"] == Decimal("0.550"),
              "study or threshold mismatch")
        verdict_file = files[f"evidence/results/verdict_{scenario}.jsonl"]
        for layout in (597, 682):
            number = str(layout + 1)
            verdict_row = verdict_file["lines"][number]
            verdict = json.loads(verdict_row)
            path = "evidence/results/response_" + verdict["response"][:10] + ".jsonl"
            response_file = files[path]
            response_row = response_file["lines"][number]
            response = json.loads(response_row, parse_float=Decimal)
            check(response["idx"] == verdict["idx"] == layout
                  and verdict["scenario"] == scenario
                  and response["bits"] == verdict["bits"] == f"{layout:010b}"[::-1]
                  and response["key"] == verdict["response"], "broken study join")
            tip = response["values"]["tip"]
            expected = "FAIL" if "displacement" in verdict["reasons"] else "PASS"
            check((tip > rule["tip_mm"]) == (expected == "FAIL"), "archived displacement verdict")
            entries.append(dict(
                id=f"STATIC-{scenario}-{layout}", layout=layout, revision=rule["new_revision"],
                scenario=scenario, scope=rule["scope"], load_factor=str(rule["load_factor"]),
                tip_qty={"value": format(tip, "f"), "unit": "mm"},
                tip_limit={"value": format(rule["tip_mm"], ".3f"), "unit": "mm"},
                expected=expected, source_path=path, line=int(number),
                source_sha256=response_file["sha256"], row_sha256=digest(response_row.encode()),
                verdict_row_sha256=digest(verdict_row.encode()), rule_sha256=rule_file["sha256"]))
    return entries


def load_verified(source_root=None):
    rows = project(source_root)
    expected = (json.dumps(rows, indent=2, sort_keys=True) + "\n").encode()
    check((HERE / "deflection.json").read_bytes() == expected, "derived inputs differ")
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, help="optional original cldb directory")
    args = parser.parse_args()
    for entry in load_verified(args.source_root):
        print(entry["id"], entry["tip_qty"]["value"], "mm", entry["expected"])
