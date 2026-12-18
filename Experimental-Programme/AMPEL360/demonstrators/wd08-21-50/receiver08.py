"""Read-only WD08 receiver contracts and verification planning over the pinned 21-50 study."""
import json
from pathlib import Path

from pilots08 import WD07, assess_join, verified_fixture, wd

OVERLAY = "382ca0cbda4c4740fb732d05e8a5369268d4ac9f290ebf816eb1e4ac30ecac5d"


def load_contracts():
    raw = Path(__file__).with_name("receiver_contracts.json").read_bytes()
    wd.require(wd.sha(raw) == OVERLAY, "receiver overlay digest")
    policy = wd.parse(raw)
    routes = wd.pinned("contracts.json", wd.ROUTES)
    wd.require(policy["contracts_sha256"] == wd.ROUTES and policy["mode"] == "REVIEW_ONLY"
               and policy["tasks"].keys() == routes.keys(), "contract population or scope")
    for key, route in routes.items():
        task = policy["tasks"][key]
        wd.require(task["receipt"] == route["gates"] and task["revision"] == route["contract_revision"]
                   and all(task[k] for k in ("role", "extract", "operation", "next_use", "files", "on_pass")),
                   "inconsistent task " + key)
    return policy


def receipt(policy, row):
    """Select ordered gates from the overlay without calling WD07 select or reading its outcome."""
    facts = row["facts"]
    task = policy["tasks"][row["contract"]]
    files = sorted(name for src in facts["sources"].values() for name in src["files"])
    wd.require(files == task["files"] and facts["contract"] == row["contract"]
               and facts["contract_revision"] == task["revision"], "task binding")
    gates = list(task["receipt"])
    use = facts["request_use"]
    allowed = policy["allowed_queries"]
    wd.require(use in allowed and set(allowed[use]) <= set(gates), "unsupported query")
    patch = set(row["overrides"])
    changes = patch.union(row["removed"])
    for condition in policy["conditional_receipt"]:
        keys = condition["keys"]
        op = condition["when"]
        if op == "bound":
            matches = any(facts[k] is not None for k in keys)
        elif op == "changed_prefix":
            matches = any(k.startswith(tuple(keys)) for k in changes)
        elif op == "patched":
            matches = bool(patch.intersection(keys))
        elif op == "use":
            matches = use in keys
        else:
            raise ValueError("unknown receipt condition")
        if matches:
            wd.require(set(condition.get("requires", [])) <= set(gates), "missing gate prerequisite")
            if condition["add"] not in gates:
                gates.append(condition["add"])
    return gates


def compare(policy, report):
    """Re-evaluate every pinned projection using independently routed gates and shared L-BREX."""
    profile = wd.Profile((WD07 / "lbrex.json").read_bytes(), wd.POLICY)
    count = 0
    actions = policy["actions"]
    for row in report["records"] + report["scenarios"] + report["engineering"]:
        task = policy["tasks"].get(row["contract"])
        if row["kind"] == "ENGINEERING":
            gates = task["engineering"] if task else policy["separate_engineering"][row["route"]]
        else:
            gates = receipt(policy, row)
        wd.require(gates and " + ".join(gates) == row["gate"], "gate drift " + row["id"])
        state, checks = profile.evaluate(gates, row["facts"])
        wd.require(state == row["result"] and wd.canonical(checks) == wd.canonical(row["checks"]),
                   "replay drift " + row["id"])
        count += len(checks)
        if row["kind"] == "ENGINEERING":
            values = [q["state"] for c in checks for q in c["quantities"]]
            usable = len(values) == 1 and all(not c["unassessed"] and
                     (c["quantities"] or c["state"] == "PASS") for c in checks)
            assessment = values[0] if usable else "UNASSESSED"
            wd.require(assessment == row["assessment"], "assessment drift " + row["id"])
            expected = [actions[assessment]]
        else:
            if state != "PASS":
                expected = [actions[state]]
            elif "RETRY" in gates:
                expected = [actions["RETRY"]]
            else:
                expected = [task["on_pass"]]
            if row["kind"] == "COUNTERFACTUAL":
                expected.append(actions["COUNTERFACTUAL"])
        wd.require(expected == row["actions"] and row["release"] is False, "action drift " + row["id"])
    return count


def plan_inputs(policy, events):
    """Read each WD05 payload once, compare its bytes to the verified event, then parse those bytes."""
    spec = policy["PLAN_COVERAGE"]
    prediction, plan = (events.get(key) for key in spec["events"])
    wd.require(assess_join(prediction, plan) == "CRITERION_MATCH", "criterion join")
    wd.require(policy["tasks"][plan["contract"]]["supplement"] == ["PLAN_COVERAGE"], "coverage gate")
    docs = {}
    for code, tcn in spec["bindings"].items():
        name = code + ".json"
        source = plan["facts"]["sources"].get(code, {})
        wd.require(source.get("tcn") == tcn and tcn in plan["tcns"], "plan TCN " + code)
        raw = (wd.WD05 / "evidence" / "payloads" / tcn / name).read_bytes()
        wd.require(wd.sha(raw) == source["files"].get(name), "payload digest " + code)
        doc = wd.parse(raw)
        wd.require(doc["kamc"] == source["kamc"] and doc["rev"] == source["rev"]
                   and doc["synthetic"] is True, "plan source " + code)
        docs[code] = doc
    return docs


def coverage(spec, docs, predicted):
    """Interpret this edition's explicit pending status only. No path grants physical credit."""
    plan, criterion, loads = (docs[x] for x in ("BQ0001", "DB0001", "DB0002"))
    tones = list(range(spec["lower_Hz"], spec["upper_Hz"] + 1))
    wd.require(plan["requirement"] == predicted["prediction_requirement"] == predicted["requirement_ref"] == spec["criterion"]
               and criterion["requirement"] == spec["requirement"]
               and criterion["criterion_rev"] == criterion["rev"]
               and plan["analysis"] == spec["analysis"] and plan["coverage"] == spec["coverage"]
               and predicted["required_metric"] == criterion["metric"] == spec["metric"]
               and criterion["force_N_rms"] == spec["force_N_rms"]
               and criterion["amplitude_factor"] == spec["amplitude_factor"]
               and predicted["prediction_sensor"] == predicted["required_sensor"] == criterion["sensor"] == spec["sensor"]
               and criterion["tones_Hz"] == predicted["allowed_tones_hz"] == tones
               and {"value": criterion["upper_limit_m_s2"], "unit": "m/s2"}
               == predicted["vibration_limit"] == spec["upper_limit"], "plan or method mismatch")
    wd.require(plan["physical_evidence"] == spec["pending"] and loads["physical_qualification"] is False
               and predicted["prediction_measured"] is False and predicted["structure_verified"] is False,
               "unsupported physical status")
    matrix = []
    seen = set()
    for item in predicted["predictions"]:
        key = (item["interface"], item["layout"])
        tone = item["tone_hz"]
        wd.require(type(tone) is int and type(key[1]) is int and key not in seen and tone in tones, "duplicate option or invalid governing tone")
        seen.add(key)
        matrix.append(dict(interface=key[0], layout=key[1], governing_Hz=tone,
                           other_tones_without_rows_Hz=[x for x in tones if x != tone]))
    expected = {(i, n) for i in spec["interfaces"] for n in spec["layouts"]}
    wd.require(seen and seen == expected, "incomplete or unexpected option population")
    return dict(events=spec["events"], bindings=spec["bindings"], scope=predicted["scope"],
                requirement=criterion["requirement"], analysis=plan["analysis"], sensor=criterion["sensor"],
                metric=criterion["metric"], force_N_rms=criterion["force_N_rms"],
                amplitude_factor=criterion["amplitude_factor"], limit=spec["upper_limit"], planned_tones_Hz=tones,
                planning="MATCH", reported_options=matrix, full_tone_evidence="NOT_DEMONSTRATED",
                physical_evidence=plan["physical_evidence"], physical_qualification=loads["physical_qualification"],
                measured=predicted["prediction_measured"], physical_verification="OPEN", article=None,
                approved_physical_method=None, open_items=spec["open_items"], claim="HOLD",
                next_action=spec["next_action"], release=False)


def run():
    policy = load_contracts()
    report, events = verified_fixture()
    checks = compare(policy, report)
    spec = policy["PLAN_COVERAGE"]
    docs = plan_inputs(policy, events)
    assessment = coverage(spec, docs, events[spec["events"][0]]["facts"])
    return dict(overlay_sha256=OVERLAY, report_sha256=report["report_sha256"],
                routes=len(policy["tasks"]), checks=checks, verification=assessment)


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
