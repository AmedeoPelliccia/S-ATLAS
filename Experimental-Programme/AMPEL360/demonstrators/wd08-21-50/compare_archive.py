"""Reproduce the WD07 archive-to-repository digest change without running archived code.

Supply the original review ZIP. This optional comparison checks the relocation of the
WD06 inputs and the derived WD07 outputs. It does not replace the signed WD05 replay.
"""
import argparse
import hashlib
import io
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[4]
WD07 = "Experimental-Programme/AMPEL360/demonstrators/wd07-21-50/"
NESTED = "baseline/WD06/"
ARCHIVE = "8d16ecc3b0eea9d695561dad3370f7eb0462034dcc8237b37ce1115b18c7b532"
OLD_BASE = b'BASE = HERE.parents[3] / "baseline" / "WD06" / "Experimental-Programme" / "AMPEL360" / "demonstrators"'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def canonical(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode()


def require(condition, label):
    if not condition:
        raise ValueError(label)


def read_archive(path):
    # Hash and open the same bytes. No extraction, imports or subprocesses.
    raw = path.read_bytes()
    require(sha(raw) == ARCHIVE, "expected original WD07 review ZIP with SHA-256 " + ARCHIVE)
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        files = {name: archive.read(name) for name in archive.namelist()}
    for prefix in ("", NESTED):
        manifest = prefix + "SHA256SUMS"
        actual = {name: sha(data) for name, data in files.items()
                  if name.startswith(prefix) and name != manifest}
        lines = files[manifest].decode().splitlines()
        expected = {prefix + name: h for h, name in (line.split("  ", 1) for line in lines)}
        require(len(lines) == len(expected) and actual == expected, manifest)
    return files


def rebuild(files, source):
    """Recompute all dependent hashes. Keep every non-digest field unchanged."""
    report = json.loads(files[WD07 + "report07.json"])
    impact = json.loads(files[WD07 + "impact07.json"])
    updates = {}

    def replace(obj, field, value):
        updates[obj[field]] = value
        obj[field] = value

    def rehash(obj, field, *excluded):
        payload = {k: v for k, v in obj.items() if k != field and k not in excluded}
        replace(obj, field, sha(canonical(payload)))

    replace(report["implementation"], "source07.py", sha(source))
    groups = ("records", "scenarios", "engineering")
    rehash(report, "context_sha256", *groups, "report_sha256", "summary", "ages")
    for group in groups:
        for row in report[group]:
            row["context_sha256"] = report["context_sha256"]
            rehash(row, "evidence_sha256")
    for row in report["ages"]["candidates"]:
        row["evidence_sha256"] = updates[row["evidence_sha256"]]
    rehash(report, "report_sha256")
    impact["baseline_report"] = report["report_sha256"]
    for row in impact["comparison"]:
        row["source_evidence"] = updates[row["source_evidence"]]
    rehash(impact, "digest")

    output = {"report07.json": canonical(report) + b"\n", "impact07.json": canonical(impact) + b"\n"}
    for name in ("case_index.csv", "AMPEL360_21-50_LBREX_WD07.html"):
        data = files[WD07 + name]
        for old, new in updates.items():
            data = data.replace(old.encode(), new.encode())
        output[name] = data
    return output, report["report_sha256"]


def compare(path):
    files = read_archive(path)
    source = files[WD07 + "source07.py"]
    original, old_digest = rebuild(files, source)
    for name, data in original.items():
        require(files[WD07 + name] == data, "archive reconstruction failed for " + name)

    require(source.count(OLD_BASE) == 1, "unexpected WD06 location")
    moved = source.replace(OLD_BASE, b"BASE = HERE.parent")
    expected, new_digest = rebuild(files, moved)
    expected["source07.py"] = moved
    # Compare both generations of inputs, including the WD05 payloads. Exclude
    # narrative documentation and the archive's own packaging files.
    for entry, data in files.items():
        relative = entry.removeprefix(NESTED)
        if relative.endswith(".md") or relative in ("SHA256SUMS", "verify_bundle.py"):
            continue
        if entry.startswith(WD07):
            data = expected.get(entry.removeprefix(WD07), data)
        require((ROOT / relative).read_bytes() == data, "repository mismatch in " + relative)
    print("Archive report   ", old_digest)
    print("Repository report", new_digest)
    print("PASS  WD06 path relocation reproduces both reports, case index and viewer byte for byte.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="path to S-ATLAS_WD07_Review_21-50.zip")
    args = parser.parse_args()
    try:
        compare(args.archive)
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as exc:
        parser.exit(1, f"FAIL  {exc}\n")
