"""Run a deterministic, unsigned WD07 policy comparison against the authenticated WD05 fixture."""
from __future__ import annotations
from pathlib import Path
import argparse
import json
import sys

HERE = Path(__file__).resolve().parent
CORE = HERE.parents[3] / "System-of-Systems" / "Lifecycle-Business-Rules"
sys.path.insert(0, str(CORE))
from engine07 import Profile, canonical, digest, parse, require, sha
sys.path.pop(0)
from source07 import load_verified, WD05, WD06, SELECTORS_SHA256
from legacy.project import load_verified as archived, EXCERPT_SHA256

# These convenience pins fix this test edition. The trusted code distribution and the
# custodian's separately retained WD05 anchor are preconditions for independent use.
POLICY = "92ffd788e66165b8b93c6c22ad43a734cc04cd3b40339d59e1fc37ef8ab9a943"
ROUTES = "539cccaa9b89fc1e565519c4d5bfac02e66cb45445ec394ff5787d374bbf0dc6"
VECTORS = "712cf4a09956b4c507ecdd385d9bf56922a34d22c41cade91f49baab9160533a"
BANDS = "669480cf690a793fc70c7f3078848de7fdce5e78ca406c095f7d47922e1df4fa"
HTML = "AMPEL360_21-50_LBREX_WD07.html"
ARTIFACTS = ("report07.json", HTML)


def pinned(filename, pin):
    raw = (HERE / filename).read_bytes()
    require(sha(raw) == pin, "changed input: " + filename)
    return parse(raw)


def select(facts, routes):
    route = routes.get(facts["contract"])
    require(route and all(facts.get(k) == route[k] for k in
            ("contract_revision", "src", "dst", "purpose", "scope")), "unknown route or revision")
    gates = list(route["gates"])
    if facts["corrects"] is not None:
        gates.append("CORRECTION")
    if facts["retry_of"] is not None:
        gates.append("RETRY")
    return gates


def record(profile, routes, context, original, vector=None):
    gates = select(original, routes)
    facts = {k: v for k, v in original.items() if k != "receipt_verdict"}
    if "predictions" in facts:
        facts["predictions"] = [{k:v for k,v in row.items() if k != "screen"} for row in facts["predictions"]]
    # A query proposed by this experiment. It is not a new field signed by WD05.
    facts["request_use"] = "REVIEW_ONLY"
    identifier = original["event"]
    label = original["purpose"]
    if original["retry_of"]:
        label = "Retry of " + original["retry_of"]
    elif original["corrects"]:
        label = "Corrected delivery for analysis"
    if vector:
        identifier, label = vector["id"], vector["label"]
        patch = vector["patch"]
        removed = vector.get("remove", [])
        require(set(removed) <= set(facts) and set(removed).isdisjoint(patch), "unknown or conflicting removal")
        require(vector["event"] == original["event"] and not (set(patch) | set(removed)).intersection(
                {"event", "seq", "contract", "contract_revision", "src", "dst", "scope",
                 "purpose", "retry_of", "corrects", "sources", "provenance", "receipt_sha256", "receipt_verdict"}),
                "a scenario may not re-route the signed attempt")
        for key in removed:
            facts.pop(key)
        facts.update(patch)
        if original["retry_of"] and any(facts.get(k) != original.get(k)
                                        for k in ("cepc", "tcns", "sources")):
            facts["retry_same"] = False
        # A query may add controls. It cannot remove a required gate.
        extra = []
        if any(k.startswith(("ai_", "claim_")) for k in set(patch) | set(removed)):
            require("INTAKE" in gates, "claim outside editorial intake")
            extra.append("CLAIM")
        if any(k.startswith("ai_") for k in set(patch) | set(removed)):
            extra.append("AI")
        if "exception_requested" in patch:
            extra.append("WAIVER")
        if facts["request_use"] == "PUBLISH" or "editorial_release_granted" in patch:
            extra.append("PUBLISH")
        require(facts["request_use"] == "REVIEW_ONLY" or "LIMITS" in gates,
                "unsupported use on this route")
        require(extra == vector["extra"], "mandatory scenario gates differ")
        gates.extend(extra)
    outcome, checks = profile.evaluate(gates, facts)
    findings = [r["id"] for r in checks if r["state"] != "PASS"]
    if vector:
        require((outcome, findings) == (vector["expected"], vector["findings"]),
                "unexpected scenario finding " + identifier)
    else:
        expected = {"PASS": "ACCEPTED", "HOLD": "HELD"}.get(outcome)
        require(expected == original["receipt_verdict"], "historical divergence " + identifier)
    if outcome == "BLOCK":
        actions = ["Refuse the requested use and retain all findings for authority review."]
    elif outcome == "HOLD":
        actions = ["Withhold this input and request evidence or a corrected issue."]
    elif original["retry_of"]:
        actions = ["Link to the earlier receipt. Do not duplicate the engineering effect."]
    elif "INTAKE" in gates:
        actions = ["Review sources in the CSDB intake queue only. Keep substantiation open."]
    elif "PREDICTION" in gates:
        actions = ["Accept predictions for review. Retain every adverse result. No measurement is asserted."]
    elif "STATION" in gates:
        actions = ["Review simulated identity against the previous plan. No production release or physical acceptance."]
    elif "COMPLIANCE" in gates:
        actions = ["Retain the open physical finding for independent review."]
    elif "LIMITS" in gates:
        actions = ["Review planning inputs within the synthetic simulation boundary only."]
    elif "SUPPORT" in gates:
        actions = ["Prepare the simulation input. No finding on physical performance."]
    else:
        actions = ["Review the declared input. Only the common controls ran on this route."]
    if vector:
        actions.append("Hypothetical test only. The original signed event is unchanged.")
    data = dict(id=identifier, label=label, event=original["event"], seq=original["seq"],
                route=original["src"] + " → " + original["dst"], cepc=original["cepc"],
                contract=original["contract"], tcns=original["tcns"],
                receipt_sha256=original["receipt_sha256"], historical=original["receipt_verdict"],
                result=outcome, gate=" + ".join(gates), actions=actions, checks=checks,
                facts=facts, context_sha256=context, release=False, findings=findings,
                kind="COUNTERFACTUAL" if vector else "RETROSPECTIVE",
                overrides=vector["patch"] if vector else {}, removed=vector.get("remove", []) if vector else [])
    data["evidence_sha256"] = digest(data)
    return data


def reactivation(records, source_code):
    """Dependency discovery, not a decision. A referenced input may warrant review."""
    candidates = []
    for item in records:
        source = item["facts"]["sources"].get(source_code)
        if source:
            candidates.append({"event": item["event"], "tcn": source["tcn"],
                               "kamc": source["kamc"], "revision": source["rev"],
                               "prior_result": item["result"], "evidence_sha256": item["evidence_sha256"]})
    return {"trigger": "Consider a revision of " + source_code,
            "basis": "Direct KAM references in this fixture, including held and retry events",
            "candidates": candidates, "state": "PROPOSE_REVIEW_ONLY", "updates": []}


def engineering(profile, context, event):
    """Assess candidate values outside the receipt gate. No result can grant authority."""
    cases = []

    def screen(key, label, gate, facts, expected, origin, source=None):
        state, checks = profile.evaluate([gate], facts)
        quantities = [q for c in checks for q in c["quantities"]]
        comparable = (len(quantities) == 1 and not any(c["unassessed"] for c in checks)
                      and all(c["state"] == "PASS" for c in checks if not c["quantities"]))
        value = quantities[0]["state"] if comparable else "UNASSESSED"
        require(value == expected, "numerical regression: " + key)
        findings = [r["id"] for r in checks if r["state"] != "PASS"]
        actions = {"WITHIN": "Retain the numerical comparison. This result grants no approval.",
                   "OUTSIDE": "Retain the adverse result. Hold the candidate for the stated criterion.",
                   "UNASSESSED": "Resolve units, context or missing evidence before using the comparison."}
        item = dict(id=key, label=label, kind="ENGINEERING", route=origin,
                    event=source["event"] if source else origin,
                    seq=source["seq"] if source else None, cepc=source["cepc"] if source else None,
                    contract=source["contract"] if source else gate,
                    tcns=source["tcns"] if source else [],
                    historical=source["receipt_verdict"] if source else "N/A",
                    receipt_sha256=source["receipt_sha256"] if source else None,
                    result=state, assessment=value, gate=gate, actions=[actions[value]],
                    checks=checks, facts=facts, context_sha256=context, release=False, findings=findings)
        item["evidence_sha256"] = digest(item)
        cases.append(item)

    def reference(label):
        require(label in ("PASS", "FAIL"), "unknown historical label")
        return {"PASS": "WITHIN", "FAIL": "OUTSIDE"}[label]

    require(event["contract"]=="CTR-ANA-VER-01" and event["prediction_measured"] is False,
            "unexpected prediction origin")
    require(profile.evaluate(["PREDICTION"], event)[0] == "PASS", "incomparable prediction basis")
    for pos, entry in enumerate(event["predictions"]):
        fields = {k: v for k,v in entry.items() if k != "screen"}
        fields.update(vibration_limit=event["vibration_limit"], required_metric=event["required_metric"],
                      sensor=event["prediction_sensor"], model=event["model_ref"],
                      prediction_row=pos, provenance={k:event["provenance"][k] for k in
                      ("predictions","prediction_sensor","model_ref","required_metric","vibration_limit")})
        screen("RMS-" + entry["interface"] + "-" + str(entry["layout"]),
               f"{entry['interface']} · Layout {entry['layout']} · {entry['tone_hz']} Hz",
               "ACCELERATION", fields, reference(entry["screen"]), "ANA → VER", event)
    for row in archived():
        fields = {k:v for k,v in row.items() if k != "expected"}
        screen(row["id"], f"Tip deflection · {row['revision']} · Layout {row['layout']}",
               "DEFLECTION", fields, reference(row["expected"]), "CLDB 0.1.0 extract")
    for v in pinned("band_tests.json", BANDS):
        screen(v["id"], v["label"], "BAND_TEST", v["inputs"], v["expected"], "Synthetic band test")
    return cases


def build(pin, root=None):
    profile = Profile((HERE / "lbrex.json").read_bytes(), POLICY)
    routes = pinned("contracts.json", ROUTES)
    vectors = pinned("vectors.json", VECTORS)
    rows = load_verified(pin, root)
    require(set(routes) == {row["contract"] for row in rows}, "contract coverage")
    manifest = {f.name: sha(f.read_bytes()) for f in [CORE / "engine07.py", HERE / "source07.py",
                HERE / "replay07.py", HERE / "legacy/project.py", WD06 / "source06.py", *(WD05 / (mod + ".py") for mod in
                ("verify05", "verify04", "journal05", "merkle05", "pki05"))]}
    report = dict(format="WD07/1", mode="RETROSPECTIVE_TEST_ONLY", anchor_sha256=pin,
                  profile=profile.id, revision=profile.revision, policy_sha256=POLICY,
                  contracts_sha256=ROUTES, vectors_sha256=VECTORS, engine_sha256=manifest["engine07.py"],
                  selectors_sha256=SELECTORS_SHA256, static_extract_sha256=EXCERPT_SHA256, band_tests_sha256=BANDS,
                  implementation=manifest, signed_by_wd07=False, release=False)
    context = digest(report)
    by_event = {r["event"]: r for r in rows}
    records = [record(profile, routes, context, r) for r in rows]
    scenarios = [record(profile, routes, context, by_event[v["event"]], v) for v in vectors]
    require(len({x["id"] for x in records + scenarios}) == len(records + scenarios), "duplicate ID")
    quantities = engineering(profile, context, by_event["EVT-2150-004"])
    population = records + scenarios + quantities
    require(len({x["id"] for x in population}) == len(population), "duplicate test ID")
    negative = {code for x in population for code in x["findings"]}
    require(negative == set(profile.rules), "missing negative coverage")
    def count(items):
        return {key: sum(i["result"] == key for i in items) for key in Profile.priorities}
    report.update(context_sha256=context, records=records, scenarios=scenarios, engineering=quantities,
                  summary=dict(replay=count(records), scenarios=count(scenarios), rules=len(profile.rules),
                               checks=sum(len(i["checks"]) for i in population),
                               numeric={k: sum(q["assessment"] == k for q in quantities)
                                        for k in ("WITHIN", "OUTSIDE", "UNASSESSED")},
                               base_only=sum(r["gate"] == "BASE" for r in records),
                               contracts=len(routes), deliveries=len({r["cepc"] for r in records}),
                               rules_with_negative=len(negative)),
                  ages=reactivation(records, "PB0001"))
    report["report_sha256"] = digest(report)
    return report


def render_files(report):
    from view07 import render
    return {ARTIFACTS[0]: canonical(report) + b"\n", HTML: render(parse(canonical(report))).encode("utf-8")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--anchor-sha256", required=True, help="independently retained WD05 digest")
    parser.add_argument("--evidence", type=Path, help="optional copy of the historical evidence tree")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true", help="compare both shipped outputs byte for byte")
    group.add_argument("--out", type=Path, help="new directory for comparison outputs")
    args = parser.parse_args()
    try:
        report = build(args.anchor_sha256, args.evidence)
        if args.check or args.out:
            content = render_files(report)
            if args.check:
                for name, payload in content.items():
                    require((HERE / name).read_bytes() == payload, "stale output " + name)
            else:
                target = args.out.resolve()
                require(not target.is_relative_to(HERE.parents[3].resolve()), "write outside the review bundle")
                target.mkdir(parents=True, exist_ok=False)
                for name, payload in content.items():
                    (target / name).write_bytes(payload)
        print(json.dumps(report["summary"], sort_keys=True))
        print("WD07 replay verified | unsigned simulation only | no release")
        print("Report digest", report["report_sha256"])
    except Exception as exc:
        print("STOP | NO DECISION |", str(exc), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
