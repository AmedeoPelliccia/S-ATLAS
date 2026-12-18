"""Read the X21 drafts and screen two alternative first flights and two deliveries."""
import argparse
import json
from pathlib import Path
import sys
import dm_projection as dm

HERE = Path(__file__).resolve().parent
RULES = HERE.parents[3] / "System-of-Systems" / "Lifecycle-Business-Rules"
sys.path.insert(0, str(RULES))
import documentation_gate as gate
import engine07 as engine

PLANS = "60c6ef232739f558be94d64ebb2492187cf959413e0846c7bb9513f22eaaefc0"
SCREENS = {"issue6.json": "77de8daca4e821d205a7867370b37d5381a2716f821c63d26d888c84b839194f",
           "false_nha_issue6.json": "555579ef742d7434927277109d634a2b0693c58297df403210974391942943e7"}
ENGINE = "0b64de085a537eaeaa5bded0b626b6973b7966ad2c748ab16c46ab79828fb856"
REPORT = HERE / "report.json"
NEGATIVE = {("003", "FIRST_FLIGHT"): "GROUND_TASK_MISSING",
            ("004", "FIRST_FLIGHT"): "STALE_COMPARISON",
            ("003", "DELIVERY"): "RECIPIENT_ACCESS_MISSING",
            ("004", "DELIVERY"): "FALSE_NHA"}
# Independent synthetic records for other document families. No flight or maintenance data.
SUPPORTING = {"FIRST_FLIGHT": ("configuration_zero", "differences", "flight_instructions",
                               "ground_maintenance"),
              "DELIVERY": ("aircraft_record", "operations", "maintenance", "parts", "wiring",
                           "supplier_data", "continuing_airworthiness")}


def read(path, pin):
    raw = path.read_bytes()
    engine.require(engine.sha(raw) == pin, "unrecognised revision of " + path.name)
    return engine.parse(raw)


def plans():
    data = read(HERE / "plans.json", PLANS)
    engine.require(data["scope"] == "SYNTHETIC_21_50_ONLY", "scope")
    return data["events"]


def structural(projection):
    """Match the exact observed bytes to a frozen offline XSD and partial BREX result."""
    screens = {name: read(dm.X21 / "checks" / name, pin) for name, pin in SCREENS.items()}
    matches = []
    for src in projection["trace"]:
        if not src["path"].endswith(".XML"):
            continue
        name = Path(src["path"]).name
        hits = [(key, r) for key, screen in screens.items() for r in screen["documents"]
                if r["file"] in ("current/" + name, name) and r["sha256"] == src["sha256"]]
        if len(hits) != 1:
            return False, matches
        key, record = hits[0]
        if not (record["xsd_valid"] is True and record["brex"]["failed"] == 0):
            return False, matches
        matches.append(dict(file=name, source=key, sha256=record["sha256"],
                            applied=record["brex"]["applied"]))
    return len(matches) == 3, matches


def proposal(msn, trial):
    if trial != "FALSE_NHA":
        return dm.project(msn)
    name = dm.project(msn)["filename"]
    original = (dm.CURRENT / name).read_bytes()
    changed = original.replace(b"to the cabin floor crossbeam.", b"to the next higher assembly (NHA).")
    engine.require(original != changed, "negative control requires the custom installation")
    return dm.project(msn, {name: changed})


def prepare(plan, trial):
    msn, event = plan["aircraft"], plan["event"]
    negative = NEGATIVE[msn, event]
    engine.require(trial in ("DRAFT", negative, "RECHECK"), "unknown trial")
    projection = proposal(msn, trial)
    screen_ok, screens = structural(projection)
    match = all(projection.get(k) == v for k, v in plan["installation"].items())
    content = dict(identity_ok=projection["identity_ok"], digest_ok=projection["digest_ok"],
                   structural_screen_ok=screen_ok, applicability_ok=projection["applicability_ok"],
                   evidence_ok=match and projection["evidence_ok"], content_ok=projection["wording_ok"],
                   published_statement=projection["sentence"], expected_statement=projection["expected_sentence"])
    scope = {k: plan[k] for k in gate.SCOPE}
    content["scope"] = dict(scope, aircraft=projection["msn"])
    content["payloads"] = {Path(item["path"]).name: item["sha256"]
                           for item in projection["trace"] if item["path"].endswith(".XML")}
    flight = event == "FIRST_FLIGHT"
    code, status = ("FF", "CONTROLLED") if flight else ("DL", "RELEASED")
    observed = (20 if flight else 70) + (0 if trial == "DRAFT" else 10 if trial == negative else 20)
    evidence = dict(checked_at=observed + 1, requested_use="DOCUMENTATION_CHECK",
                    authorise_event=False, records=[])
    if flight:
        evidence.update(comparison_from=f"SIM-{msn}-ZERO-A", differences_resolved=True,
                        comparison_to=f"SIM-{msn}-TEST-B" if trial != "STALE_COMPARISON" else "SIM-004-TEST-A")
    else:
        evidence.update(delivery_aircraft=msn, as_delivered=f"SIM-{msn}-AS-BUILT-C")

    def add(key, sha, basis, access=True):
        # Only in the hypothetical branch do we posit a disposition for the content.
        draft = basis == "STORED_DRAFT"
        row = dict(scope, issue_key=key, payload_sha256=sha, basis=basis, observed_at=observed,
                   accessible=access, verified_for_use=not draft, status="DRAFT" if draft else status)
        if not draft:
            row["disposition"] = dict(scope, issue_key=key, payload_sha256=sha, status=status)
        evidence["records"].append(row)

    for role in SUPPORTING[event]:
        if trial == "GROUND_TASK_MISSING" and role == "ground_maintenance":
            continue
        key = f"SIM-{code}-{msn}-{role.upper()}@01"
        placeholder = dict(reference=key, scope=scope, kind="SIMULATED_INDEX_ENTRY")
        add(key, engine.digest(placeholder), "SIMULATED_INDEX_ENTRY")
    for item in projection["trace"]:
        name = Path(item["path"]).name
        if name.endswith(".XML"):
            readable = not (trial == "RECIPIENT_ACCESS_MISSING" and name == projection["filename"])
            add(name, item["sha256"], "STORED_DRAFT" if trial == "DRAFT" else "ASSUMED_DISPOSITION", readable)
    return evidence, content, projection, screens


def simulate(plan, trial):
    evidence, content, projection, screens = prepare(plan, trial)
    verdict = gate.evaluate(plan, evidence, content)
    return dict(attempt=plan["event_id"] + "-" + trial, trial=trial,
                basis="DRAFT_SCREEN" if trial == "DRAFT" else "COUNTERFACTUAL",
                evidence=evidence, projection=projection, structural_matches=screens,
                **verdict)


def replay():
    engine.require(engine.sha((RULES / "engine07.py").read_bytes()) == ENGINE, "engine revision")
    result = dict(scope="SYNTHETIC_21_50_ONLY", aircraft_readiness="NOT_ASSESSED",
                  operational_authority=False, xml_updated=False, policy_sha256=gate.PIN,
                  plans_sha256=PLANS, engine_sha256=ENGINE, screen_sha256=SCREENS, events=[])
    for plan in plans():
        negative = NEGATIVE[plan["aircraft"], plan["event"]]
        attempts = [simulate(plan, t) for t in ("DRAFT", negative, "RECHECK")]
        engine.require([r["result"] for r in attempts] == ["HOLD", "HOLD", "PASS"],
                       "unexpected trial outcome for " + plan["event_id"])
        result["events"].append(dict(plan=plan, attempts=attempts))
    return result


def encode(report):
    return (json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--write", action="store_true", help="refresh only the synthetic report")
    args = cli.parse_args()
    report = replay()
    raw = encode(report)
    if args.write:
        REPORT.write_bytes(raw)
    if REPORT.read_bytes() != raw:
        raise SystemExit("Stored report differs from the replay.")
    for row in report["events"]:
        print(row["plan"]["event_id"], " / ".join(
            a["trial"] + " " + a["result"] + " " + ",".join(a["findings"])
            for a in row["attempts"]))
    print("Replay verified", engine.sha(raw), "No operational authority.")
