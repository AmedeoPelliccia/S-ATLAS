"""Check the common lifecycle model, generated cards and offline readers for local phase codes.

Run from the repository root with Python 3.10+ and -B. The optional --core-only
checks the common directory and standalone reader. No profile code is executed.
This is a lexical and projection check. Review the intended use of activities separately.
"""
import argparse
import base64
import binascii
import gzip
import html
import json
from pathlib import Path
import re
import unicodedata
from urllib.parse import unquote
import zlib


ROOT = Path(__file__).resolve().parents[2]
CORE = "System-of-Systems"
DATA = "const data="
CODE = re.compile(
    r"(?<![a-z0-9])l\.?c(?:[\s._/\-\u2010-\u2015\u2212]*[a-z]|[\s._/\-]*\d{1,2})(?![a-z0-9])"
    r"|\b(?:17|seventeen)[\s-]+(?:life[\s-]*cycle[\s-]+)?(?:phases|stages)\b"
    r"|\b(?:phase|stage)s?\s+(?:[a-z]\s*(?:to|through|[-–—])\s*[a-z])\b"
    r"|\b(?:stage\s+register|lifecycle\s+letters)\b", re.I)
SVG = re.compile(r"data:image/svg\+xml;base64,([A-Za-z0-9+/=]+)", re.I)


def scan(label, text, errors):
    """Scan original text and common encodings of labels, including embedded diagrams."""
    for data in SVG.findall(text):
        scan(label + " (SVG)", base64.b64decode(data, validate=True).decode("utf-8"), errors)
    normal = unicodedata.normalize("NFKC", html.unescape(unquote(text)))
    normal = re.sub(r"[\u00ad\u200b-\u200f\ufeff]", "", normal)
    normal = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m[1], 16)), normal)
    normal = re.sub(r"</?(?:span|em|strong|b|i|code|a)\b[^>]*>", "", normal, flags=re.I)
    for match in CODE.finditer(normal):
        line = normal.count("\n", 0, match.start()) + 1
        errors.append(f"{label}:{line} contains {match.group()!r}")


def reader(path, combined, files, errors):
    before, tail = path.read_text(encoding="utf-8-sig").split(DATA, 1)
    data, end = json.JSONDecoder().raw_decode(tail)
    scan(path.name + " shell", before + tail[end:], errors)
    nodes = [n for n in data["nodes"] if not combined or n["space"] == "core"]
    ids = {n["id"] for n in nodes}
    edges = [e for e in data["edges"] if not combined or {e["from"], e["to"]} <= ids]
    routes = [r for r in data["routes"] if not combined or r["space"] == "core"]
    for item in nodes + edges + routes:
        scan(path.name + "/" + item.get("id", "graph"), json.dumps(item, ensure_ascii=False), errors)
    seen = set()
    for name, encoded in data["files"].items():
        if combined and not name.startswith(CORE + "/"):
            continue
        seen.add(name)
        raw = gzip.decompress(base64.b64decode(encoded, validate=True))
        if raw != files.get(name):
            errors.append(f"{path.name}: unknown or stale source {name}")
        scan(path.name + "/" + name, raw.decode("utf-8-sig"), errors)
    for name in sorted(files.keys() - seen):
        errors.append(f"{path.name}: missing source {name}")
    return nodes, edges, routes, len(seen)


def inspect(root, core_only=False):
    errors, files, counts = [], {}, {}
    source = root / CORE
    counts["source_files"] = 0
    for path in sorted(source.rglob("*")):
        if "__pycache__" in path.parts or not path.is_file():
            continue
        name = path.relative_to(root).as_posix()
        if not path.resolve().is_relative_to(source):
            errors.append(f"external source {name}")
            continue
        counts["source_files"] += 1
        raw = path.read_bytes()
        scan("path", name, errors)
        scan(name, raw.decode("utf-8-sig"), errors)
        # All files in the core are UTF-8. Navigation tools and node cards stay
        # on disk, while these four navigation sources travel with the reader.
        local = path.relative_to(source)
        if local.parts[0] != "navigation" or local.as_posix() in (
                "navigation/core.json", "navigation/graph.json",
                "navigation/README.md", "navigation/CONTRACT.md"):
            files[name] = raw
    standalone = reader(root / (CORE + ".html"), False, files, errors)
    if not files or not standalone[0]:
        errors.append("empty common model")
    counts["core_nodes"] = len(standalone[0])
    counts["standalone_sources"] = standalone[-1]
    merged = root / "S-ATLAS_Navigator.html"
    if not core_only and (merged.exists() or (root / "Experimental-Programme").exists()):
        combined = reader(merged, True, files, errors)
        counts["combined_core_sources"] = combined[-1]
        if standalone != combined:
            errors.append("combined reader changes the common graph or rendered nodes")
    return {"result": "FAIL" if errors else "PASS", **counts, "errors": errors}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--root", type=Path, default=ROOT)
    cli.add_argument("--core-only", action="store_true")
    args = cli.parse_args()
    try:
        report = inspect(args.root.resolve(), args.core_only)
    except (OSError, ValueError, TypeError, KeyError, EOFError, binascii.Error, zlib.error) as error:
        cli.exit(1, f"FAIL {error}\n")
    print(json.dumps(report, indent=2))
    raise SystemExit(1 if report["errors"] else 0)
