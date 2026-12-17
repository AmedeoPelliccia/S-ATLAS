"""One reversible AGES experiment. Compare a proposed policy to the frozen edition in memory."""
import argparse
import json
from pathlib import Path
import sys

from replay06 import HERE, POLICY, Profile, build, canonical, digest, parse, require, sha


def compare(run):
    policy = (HERE / "lbrex.json").read_bytes()
    require(sha(policy) == POLICY == run["policy_sha256"], "base policy")
    candidate = parse(policy)
    candidate["revision"] = "02-PROPOSED"
    rule = next(row for row in candidate["rules"] if row["id"] == "LB-006")
    rule.update(revision="02-PROPOSED", reason="Request a second review reference for the BOM selection.")
    rule["check"].append(["present", "bom_review_ref"])
    proposed = canonical(candidate)
    experiment = Profile(proposed, sha(proposed))
    matches = {r["event"] for r in run["ages"]["candidates"]}
    rows = []
    for r in run["records"]:
        # Re-evaluate the entire population as an independent control of dependency selection.
        status, checks = experiment.evaluate(r["gate"].split(" + "), r["facts"])
        failed = [x["id"] for x in checks if x["state"] != "PASS"]
        touched = any(x["id"] == "LB-006" for x in checks)
        require(touched == (r["event"] in matches), "incomplete or overbroad dependency query")
        if not touched:
            require(status == r["result"] and r["checks"] == checks, "unaffected control changed")
        rows.append(dict(event=r["event"], cepc=r["cepc"], source_evidence=r["evidence_sha256"],
                         selected=touched, before=r["result"], after=status, changed=status!=r["result"],
                         findings=failed, retry_of=r["facts"]["retry_of"]))
    require(sum(x["selected"] for x in rows) == 5 and sum(x["changed"] for x in rows) == 4,
            "unexpected number of changed events")
    changed_issues = {x["cepc"] for x in rows if x["changed"]}
    require(len(changed_issues) == 3, "the retry is not a new issue")
    result = dict(state="PROPOSE_REVIEW_ONLY", baseline_report=run["report_sha256"],
                  implementation_sha256=sha(Path(__file__).read_bytes()), base_profile=POLICY,
                  next_profile_sha256=sha(proposed), proposed_profile=candidate, comparison=rows,
                  summary=dict(events=len(rows), selected=5, changed=4, changed_packages=3,
                               held_before_and_after=1, unchanged_outside_selection=11, updates=0))
    result["digest"] = digest(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--anchor-sha256", required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        result = compare(build(args.anchor_sha256))
        if args.check:
            require((HERE/"impact06.json").read_bytes()==canonical(result)+b"\n", "stale comparison")
            print(json.dumps(result["summary"], sort_keys=True))
        else:
            sys.stdout.buffer.write(canonical(result)+b"\n")
    except Exception as exc:
        print("STOP | NO DECISION |", str(exc), file=sys.stderr)
        sys.exit(2)
