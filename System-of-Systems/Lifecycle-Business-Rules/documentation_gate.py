"""WD08 replay adapter. Only the reference interpreter determines the rule result."""
from pathlib import Path
import re
import engine07 as engine

HERE = Path(__file__).resolve().parent
POLICY = HERE / "documentation_rules.json"
PIN = "afb8247ed4c8bac9ad108b856774d978181b7dcc2c17ecae59139d2fcf8d9010"
SCOPE = ("event", "event_id", "aircraft", "configuration", "recipient", "plan_revision")


def profile():
    return engine.Profile(POLICY.read_bytes(), PIN)


def _issues(rows):
    # A unique, non-blank key per entry. Revision and language are part of the key.
    values = [row.get("issue_key") for row in rows]
    if not values or not all(engine.text(v) for v in values):
        return None, None
    return values, engine.digest(sorted(values))


def _all(rows, field):
    values = [r.get(field) for r in rows]
    if any(v is not None and v is not True for v in values):
        return False
    return True if rows and all(v is True for v in values) else None


def _bound_payloads(required, rows, content):
    """Compare the subject of the content checks with the manifest of source payloads."""
    names = [entry["issue_key"] for entry in required if entry.get("source_payload") is True]
    supplied = content.get("payloads")
    if not names or not isinstance(supplied, dict) or set(names) != set(supplied):
        return False
    actual = {r.get("issue_key"): r.get("payload_sha256") for r in rows if r.get("issue_key") in names}
    return (actual == supplied and all(type(v) is str and re.fullmatch("[0-9a-f]{64}", v)
                                       for v in actual.values()))


def project(plan, evidence, content):
    """Project trusted plan and observed records separately. Times use one integer clock."""
    scope = {k: plan.get(k) for k in SCOPE}
    rows = evidence["records"]
    required, expected = _issues(plan["required"])
    received, actual = _issues(rows)
    facts = dict(scope, mode="REPLAY_ONLY", requested_use=evidence.get("requested_use"),
                 authorise_event=evidence.get("authorise_event"), required_issues=required,
                 received_issues=received, required_digest=expected, received_digest=actual,
                 required_status=plan.get("required_status"),
                 document_status=[r.get("status") for r in rows] or None)
    for k in SCOPE:
        facts["record_" + k] = [r.get(k) for r in rows] or None
    start, check, end = plan.get("effective_at"), evidence.get("checked_at"), plan.get("event_at")
    if all(type(t) is int for t in (start, check, end)):
        facts["checked_before_event"] = check < end
        times = [r.get("observed_at") for r in rows]
        if times and all(type(t) is int for t in times):
            facts["observations_current"] = all(start <= t <= check for t in times)
    for k in ("accessible", "verified_for_use"):
        facts[k] = _all(rows, k)
    # A disposition refers to one specific scope, issue, payload and use class.
    bindings = [r.get("disposition") for r in rows]
    if rows and all(type(v) is dict for v in bindings):
        facts["disposition_bound"] = all(
            binding == {**scope, "issue_key": r.get("issue_key"), "status": r.get("status"),
                        "payload_sha256": r.get("payload_sha256")}
            and type(r.get("payload_sha256")) is str and re.fullmatch("[0-9a-f]{64}", r["payload_sha256"])
            for r, binding in zip(rows, bindings))
    for k in ("identity_ok", "digest_ok", "structural_screen_ok", "applicability_ok",
              "evidence_ok", "published_statement", "expected_statement", "content_ok"):
        facts[k] = content.get(k)
    if content.get("scope") != scope:
        facts["identity_ok"] = False
    if not _bound_payloads(plan["required"], rows, content):
        facts["digest_ok"] = False
    roles = [r.get("role") for r in plan["required"]]
    if scope["event"] == "FIRST_FLIGHT":
        facts.update(configuration_zero=plan.get("configuration_zero"),
                     comparison_from=evidence.get("comparison_from"),
                     comparison_to=evidence.get("comparison_to"),
                     differences_resolved=evidence.get("differences_resolved"),
                     test_scope_complete=all(k in roles for k in
                       ("configuration_zero", "differences", "flight_instructions", "ground_maintenance")))
    elif scope["event"] == "DELIVERY":
        facts.update(as_delivered=evidence.get("as_delivered"),
                     delivery_aircraft=evidence.get("delivery_aircraft"),
                     delivery_scope_complete=all(k in roles for k in
                       ("aircraft_record", "maintenance", "operations")))
    return facts


def evaluate(plan, evidence, content):
    rules = profile()
    gate = plan["event"]
    facts = project(plan, evidence, content)
    result, checks = rules.evaluate([gate], facts)
    return dict(gate=gate, policy_sha256=rules.sha256, result=result,
                documentation="DOCUMENTED" if result == "PASS" else "HOLD",
                findings=[r["id"] for r in checks if r["state"] != "PASS"],
                checks=checks)
