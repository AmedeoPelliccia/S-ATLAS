"""Build the portable WD05 reader from a previously computed audit snapshot."""
import json
from pathlib import Path


def build(outpath, data, report):
    """Render a read-only offline view. Always run the verifier independently."""
    def encode(obj):
        return json.dumps(obj, ensure_ascii=False, allow_nan=False, separators=(",", ":")).replace("<", "\\u003c")

    packages = {p["cepc"] for p in data["packages"]}
    if packages != {r["cepc"] for r in report["receipts"]}:
        raise ValueError("Package and receipt sets differ")
    if len(report["receipts"]) != len(data["events"]):
        raise ValueError("Receipt count does not match the journal")
    doc = Path(__file__).with_name("explorer05.template.html").read_text(encoding="utf-8")
    prefix, data_mark, rest = doc.partition("__DATA__")
    between, audit_mark, tail = rest.partition("__AUDIT__")
    if not (data_mark and audit_mark):
        raise ValueError("Missing HTML data slots")
    result = prefix + encode(data) + between + encode(report) + tail
    Path(outpath).write_bytes(result.encode("utf-8"))
