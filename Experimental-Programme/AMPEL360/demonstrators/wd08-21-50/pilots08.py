"""Two read-only experiments over one verified WD07 fixture. No authority to release."""
from pathlib import Path
import sys

WD07 = Path(__file__).resolve().parent.parent / "wd07-21-50"
sys.path.insert(0, str(WD07))
try:
    import replay07 as wd
finally:
    sys.path.pop(0)

# Test pins for this repository edition. Authenticate the verifier and anchor independently.
ANCHOR = "d1e1b2e3ba6be3e2ef4072f2bc6494f58d2923b9e89fe1f537e357fb4cbf6a4a"
REPORT = "a1c0c21d54bc8d5fb61eb76267a6ec53c1064c7d98b90dc0cc94d42a629ed681"
IMPACT = "31b22fcdb8237fbee793cd81ad320416d4f8148edd2aab77c7d20e83fa43983a"
SCOPE = "CUSTOM · MSNs 004–005 · study only"
CRITERION = ("KAM-AMPEL360-00-21-50-0100-DB0001", "01",
             "23473f11a3e34edb2db11b287f2a1c77314b384384bf9a6f7a61cb4838edccee")


def verified_fixture():
    wd.require(wd.HERE == WD07, "unexpected replay module")
    report = wd.build(ANCHOR)
    raw = (WD07 / "report07.json").read_bytes()
    wd.require(wd.sha(raw) == REPORT and wd.canonical(report) + b"\n" == raw, "WD07 report")
    events = {r["event"]: r for r in report["records"]}
    wd.require(len(events) == len(report["records"]) == 16, "event population")
    return report, events


def selective_replay(report, events):
    """Only for the pinned LB-006 revision. Rule membership and all facts stay fixed."""
    impact = wd.pinned("impact07.json", IMPACT)
    wd.require(impact["baseline_report"] == report["report_sha256"], "wrong baseline")
    profile = wd.Profile(wd.canonical(impact["proposed_profile"]), impact["next_profile_sha256"])
    selected = {k for k, r in events.items() if any(c["id"] == "LB-006" for c in r["checks"])}
    wd.require(selected == {r["event"] for r in report["ages"]["candidates"]},
               "rule links and direct PB0001 users differ")
    results = {}
    for key, row in events.items():
        if key in selected:
            results[key] = profile.evaluate(row["gate"].split(" + "), row["facts"])
        else:
            results[key] = (row["result"], row["checks"])
    return selected, results


def assess_join(prediction, plan):
    """Check one precondition on verified projections or synthetic copies of them."""
    if prediction is None or plan is None:
        return "HOLD_MISSING_INPUT"
    for row, contract, tcn in ((prediction, "CTR-ANA-VER-01", "TCN-AMPEL360-0000000015"),
                               (plan, "CTR-REQ-VER-01", "TCN-AMPEL360-0000000031")):
        if type(row) is not dict or type(row.get("facts")) is not dict:
            return "HOLD_INPUT"
        facts = row["facts"]
        if (row.get("contract") != contract or facts.get("contract") != contract
                or facts.get("contract_revision") != "01" or facts.get("request_use") != "REVIEW_ONLY"):
            return "HOLD_WRONG_USE"
        if row.get("historical") != "ACCEPTED" or row.get("result") != "PASS":
            return "HOLD_INPUT"
        if facts.get("scope") != SCOPE:
            return "HOLD_SCOPE_REVIEW"
        try:
            src = facts["sources"]["DB0001"]
            identity = (src["kamc"], src["rev"], src["files"]["DB0001.json"])
        except (KeyError, TypeError):
            return "HOLD_MISSING_CRITERION"
        if identity != CRITERION:
            return "HOLD_CRITERION_CONFLICT"
        if src.get("tcn") != tcn or type(row.get("tcns")) is not list or tcn not in row["tcns"]:
            return "HOLD_BINDING"
    return "CRITERION_MATCH"
