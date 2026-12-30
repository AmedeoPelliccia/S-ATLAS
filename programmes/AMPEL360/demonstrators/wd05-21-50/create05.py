"""Generate NEW test evidence in a new directory. No key is written to disk."""
import argparse
import json
import sqlite3
from pathlib import Path

import payloads05
import pki05
from journal05 import (BASE, START, anchor, canon, check, legacy, permissions, proof_set,
                       replay, seal, sha)
from verify05 import audit


def create(folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=False)
    data = legacy.data
    legacy.validate(data)
    assets = {a["kamc"]:a for a in data["assets"]}
    for p in data["packages"]:
        for row in p["rows"]:
            dest = folder / "payloads" / row["tcn"]
            dest.mkdir(parents=True)
            for name, raw in payloads05.files_for(assets[row["kamc"]], row).items():
                check(name==Path(name).name, "fixture filename")
                (dest / name).write_bytes(raw)

    def put(name, obj):
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as f:
            f.write(canon(obj))
        return obj

    trust, keys = pki05.issue(permissions(data), START)
    put("trust.json", trust)
    def issue(name, expected):
        return put(name, seal(expected, trust, keys))
    db, leaves, first, final, _ = replay(folder, trust, issue)
    keys.clear()
    put("proofs.json", proof_set(leaves))
    target = sqlite3.connect(folder / "register05.sqlite")
    try:
        db.backup(target)
    finally:
        target.close()
        db.close()
    ref = put("anchor.json", anchor(trust, final))
    pin = sha(canon(ref))
    return audit(folder, pin)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("new_directory", type=Path)
    args = parser.parse_args()
    result = create(args.new_directory)
    print("New, independent synthetic run. Preserve this pin outside the evidence directory.")
    print("SHA-256", result["anchor"])
