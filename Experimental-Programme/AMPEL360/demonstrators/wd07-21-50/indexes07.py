"""Build two review indexes from report07.json. No judgement is recomputed here."""
import argparse
from collections import Counter
import csv
from io import StringIO
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def render(columns, rows):
    stream = StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\r\n")
    writer.writerow(columns.split())
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8-sig")


def indexes():
    report = json.loads((HERE / "report07.json").read_bytes())
    cases, coverage = [], {}
    for group in ("records", "scenarios", "engineering"):
        for row in report[group]:
            metrics = [v for check in row["checks"] for v in check["quantities"]]
            if len(metrics) > 1:
                raise ValueError("This index supports one quantity per case.")
            qty = metrics[0] if metrics else {}
            cases.append([
                row["id"], row["kind"], row["label"], row["event"], row["contract"], row["gate"],
                row["historical"], row["result"], row.get("assessment"), qty.get("state"),
                qty.get("value"), qty.get("unit"), qty.get("lower"), qty.get("upper"), qty.get("margin"),
                " | ".join(row["findings"]), row["release"], row["evidence_sha256"]])
            for check in row["checks"]:
                key = (check["id"], check["revision"], check["title"], check["owner"])
                counts, examples = coverage.setdefault(key, (Counter(), {}))
                counts[group] += 1
                counts[check["state"]] += 1
                examples.setdefault(check["state"], row["id"])
    by_rule = []
    for key, (counts, examples) in sorted(coverage.items()):
        by_rule.append([*key, counts["records"], counts["scenarios"], counts["engineering"],
                        counts["PASS"], counts["HOLD"], counts["BLOCK"],
                        examples.get("PASS"), examples.get("HOLD"), examples.get("BLOCK")])
    return {
        "case_index.csv": render(
            "id kind label source_event contract gate historical_receipt rule_result assessment "
            "arithmetic_state value unit lower upper margin findings release evidence_sha256", cases),
        "rule_coverage.csv": render(
            "rule revision title owner historical_checks hypothetical_checks engineering_checks "
            "pass hold block pass_example hold_example block_example", by_rule)
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="new directory outside the review package")
    args = parser.parse_args()
    outputs = indexes()
    if args.out is not None:
        target = args.out.resolve()
        if target.is_relative_to(HERE.parents[3]):
            parser.error("Choose a destination outside the review package.")
        target.mkdir(parents=True, exist_ok=False)
        for name, output in outputs.items():
            (target / name).write_bytes(output)
    else:
        for name, output in outputs.items():
            if (HERE / name).read_bytes() != output:
                raise SystemExit("Index mismatch in " + name)
        print("Matched both CSV indexes to the supplied report.")
