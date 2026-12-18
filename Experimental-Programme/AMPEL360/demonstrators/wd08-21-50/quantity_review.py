"""WD08 sensitivity study over two pinned WD07 deflection comparisons. Read only."""
from pathlib import Path

from pilots08 import verified_fixture
import engine07 as engine  # Loaded by the WD07 replay via pilots08.

PROFILE = Path(__file__).with_name("quantity_profile.json")
PIN = "5b272fdf491e7aa90366f459b91d09c5cf3a63daac06439c9b58f1b4ec6fcd45"
CASES = {
    "STATIC-A-597": "f4f487c20401b455a51d22b4c464d5f1c509020c1ffd756692cff4fa97c92233",
    "STATIC-C-597": "4dc305f1e0bef93932b1f7afa6c31b6725739c4666e47357cde71c70616599f4",
}


def source_cases():
    report, _ = verified_fixture()
    cases = {row["id"]: row for row in report["engineering"] if row["id"] in CASES}
    engine.require(cases.keys() == CASES.keys(), "missing deflection comparison")
    return cases


def trial(case, allowance, guard):
    """Create an explicitly hypothetical pair of values in millimetres."""
    return {"basis": "SYNTHETIC_ALLOWANCE_V1", "applies_to": case["evidence_sha256"],
            "allowance": {"value": allowance, "unit": "mm"},
            "guard": {"value": guard, "unit": "mm"}}


def signed_zero(item):
    try:
        value, _ = engine.quantity(item)
    except engine.Invalid:
        # The predicates retain the actual missing or invalid evidence finding.
        return False
    return value.is_zero() and value.is_signed()


def review(case, evidence=None):
    """Return a separate hypothetical screen, preserving the original comparison."""
    identity = case["id"]
    source = {k: v for k, v in case.items() if k != "evidence_sha256"}
    engine.require(identity in CASES and
                   engine.digest(source) == case["evidence_sha256"] == CASES[identity],
                   "out-of-scope or modified comparison")
    extra = {} if evidence is None else evidence
    engine.require(type(extra) is dict and extra.keys() <= {"basis", "applies_to", "allowance", "guard"},
                   "unexpected trial field")
    original = case["checks"][0]["quantities"][0]
    facts = dict(extra, case_sha256=CASES[identity], tip_limit=case["facts"]["tip_limit"],
                 margin={"value": original["margin"], "unit": original["unit"]},
                 no_signed_zero=not any(signed_zero(extra.get(k)) for k in ("allowance", "guard")))
    profile = engine.Profile(PROFILE.read_bytes(), PIN)
    state, checks = profile.evaluate(["GUARD"], facts)
    guarded = "UNASSESSED" if checks[0]["state"] != "PASS" else checks[1]["quantities"][0]["state"]
    return dict(id=identity, case_sha256=CASES[identity], profile_sha256=PIN, release=False,
                baseline=case["assessment"], margin=facts["margin"], guarded=guarded,
                action=state, checks=checks)


if __name__ == "__main__":
    for case in source_cases().values():
        for guard in (None, "0.001", "0.002"):
            result = review(case, None if guard is None else trial(case, "0.001", guard))
            print(result["id"], result["baseline"], result["margin"]["value"], "mm",
                  "guard", "absent" if guard is None else f"{guard} mm (synthetic)",
                  result["guarded"], result["action"], "release=false")
