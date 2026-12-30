"""Verify the sealed WD05 example. Never reads private keys or executes payloads."""
import argparse
import json
import sqlite3
import sys
from pathlib import Path

from journal05 import (BASE, SOURCE, PROFILE, D, J, anchor, audit_proofs, authenticate,
                       canon, check, parse, replay, sha)


def compare_register(path, expected):
    # Compare every row of each named relation to a reconstruction without
    # consuming CLDB data as input. A logically equivalent SQLite backup is OK.
    db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro&immutable=1", uri=True)
    try:
        db.execute("PRAGMA trusted_schema=OFF")
        db.execute("PRAGMA query_only=ON")
        check(db.execute("PRAGMA integrity_check").fetchall() == [("ok",)], "SQLite integrity")
        check(not db.execute("PRAGMA foreign_key_check").fetchall(), "SQLite foreign keys")
        catalog = "SELECT type,name,sql FROM sqlite_master ORDER BY type,name"
        check(db.execute(catalog).fetchall()==expected.execute(catalog).fetchall(), "register schema")
        for (name,) in expected.execute("SELECT name FROM sqlite_master WHERE type IN ('table','view') ORDER BY name"):
            query = 'SELECT * FROM "' + name + '" ORDER BY 1'
            check(expected.execute(query).fetchall()==db.execute(query).fetchall(), "register mismatch " + name)
    finally:
        db.close()


def audit(folder, pin):
    folder = Path(folder)
    seen = set()
    def load(name):
        seen.add(name)
        return parse((folder / name).read_bytes())

    check(not folder.is_symlink() and not any(p.is_symlink() for p in folder.rglob("*")), "symlink in evidence")
    ref = load("anchor.json")
    check(sha(canon(ref)) == pin, "external anchor mismatch")
    check(ref["profile"] == PROFILE and ref["reference_sha256"] == sha(SOURCE.read_bytes()), "fixture changed")
    trust = load("trust.json")
    check(sha(canon(trust)) == ref["trust_sha256"], "trust substitution")
    latest = load("checkpoints/latest.json")
    check(sha(canon(latest)) == ref["checkpoint_sha256"], "checkpoint rollback or substitution")

    def read_signed(name, expected):
        item = load(name)
        authenticate(item, expected, trust, ref["root_pin"])
        return item

    db, leaves, prefix, final, report = replay(folder, trust, read_signed)
    try:
        check(canon(anchor(trust, final)) == canon(ref), "anchor fields")
        audit_proofs(leaves, prefix, final, load("proofs.json"))
        seen.add("register05.sqlite")
        compare_register(folder / "register05.sqlite", db)
        entries = {p.relative_to(folder).as_posix() for p in folder.rglob("*")
                   if p.is_file() and p.relative_to(folder).parts[0] != "payloads"}
        check(seen == entries, "unexpected file in sealed evidence")
        report.update(anchor=pin, status="VERIFIED_SYNTHETIC_REPLAY",
                      inclusion_proofs=len(leaves[D])+len(leaves[J]), consistency_proofs=2)
        return report
    finally:
        db.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--anchor-sha256", required=True, help="independently retained SHA-256 of anchor.json")
    parser.add_argument("--evidence", type=Path, default=BASE / "evidence")
    parser.add_argument("--json", action="store_true", help="print the verified data used by the static reader")
    args = parser.parse_args()
    try:
        r = audit(args.evidence, args.anchor_sha256)
    except Exception as exc:
        print(f"NOT VERIFIED | {type(exc).__name__} | {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(r, indent=2, ensure_ascii=False))
    else:
        print(r["status"], "| historical test clock | no release")
        print(r["files"], "payload instances |", r["bytes"], "bytes |", r["unique_files"], "unique digests")
        for log, head in r["checkpoints"].items():
            print(log, head["size"], "entries | root", head["root"])
        for verdict in ("ACCEPTED", "HELD"):
            print(sum(b["verdict"]==verdict for b in r["receipts"]), verdict)
        print("BH0002", r["disposition"]["decision"], "| 31 inclusion proofs | 2 consistency proofs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
