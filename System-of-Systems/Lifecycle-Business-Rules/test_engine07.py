"""Reference interpreter tests. Run with python -B -m unittest -v test_engine07."""
from decimal import Inexact, localcontext
import unittest

from engine07 import Invalid, Profile, canonical, parse, sha


def q(value, unit="mm"):
    return {"value": value, "unit": unit}


def rule(number, checks, *, on_false="BLOCK", on_missing="HOLD"):
    return dict(id=f"LB-{number:03d}", revision="01", title="Example test", owner="Reviewer",
                decisions=["SAT-DP-024"], layer="DISCIPLINE", state="TEST_ONLY", check=checks,
                on_false=on_false, on_missing=on_missing, reason="Conflicting evidence.")


def profile(rules, gates=None):
    if gates is None:
        gates = {"TEST": [r["id"] for r in rules]}
    spec = dict(format="L-BREX/0.7", id="TEST", revision="01", mode="REPLAY_ONLY",
                layers=["DISCIPLINE"], gates=gates, rules=rules)
    raw = canonical(spec)
    return Profile(raw, sha(raw))


def assess(checks, facts, **kw):
    state, rows = profile([rule(1, checks, **kw)]).evaluate(["TEST"], facts)
    assert rows[0]["state"] == state
    return rows[0]


class Evidence(unittest.TestCase):
    def test_missing_is_unassessed(self):
        for facts in ({}, {"reviewer": None}, {"reviewer": ""}, {"reviewer": " \t"}):
            result = assess([["present", "reviewer"]], facts)
            self.assertEqual(result["state"], "HOLD")
            self.assertEqual(result["missing"], ["reviewer"])
            self.assertEqual(result["reason"], "Missing evidence: reviewer")
            self.assertEqual(result["failed"], [])
            self.assertEqual(result["unassessed"], result["predicates"])

    def test_missing_may_be_blocking_without_asserting_a_breach(self):
        row = assess([["eq", "release", False]], {}, on_missing="BLOCK")
        self.assertEqual(row["state"], "BLOCK")
        self.assertEqual(row["reason"], "Missing evidence: release")
        self.assertEqual(row["failed"], [])

    def test_invalid_facts_cannot_weaken_a_missing_evidence_block(self):
        for check, value in [(["eq", "input", False], 0),
                             (["lte_qty", "input", q("1")], q("0.5", "%RH")),
                             (["gte_qty", "input", q("1")], q("1e2"))]:
            with self.subTest(check=check):
                row = assess([check], {"input": value}, on_missing="BLOCK", on_false="HOLD")
                self.assertEqual(row["state"], "BLOCK")
                self.assertTrue(row["reason"].startswith("Invalid evidence: "))
                self.assertEqual(row["unassessed"], [check])
                self.assertFalse(row["missing"] or row["failed"] or row["quantities"])

    def test_block_for_invalid_operand_preserves_independent_failure(self):
        checks = [["eq", "available", True], ["present", "user"]]
        row = assess(checks, {"available": False, "user": 9}, on_missing="BLOCK", on_false="HOLD")
        self.assertEqual(row["state"], "BLOCK")
        self.assertEqual(row["failed"], checks[:1])
        self.assertEqual(row["unassessed"], checks[1:])
        self.assertTrue(row["invalid"])
        self.assertIn("Conflicting evidence.", row["reason"])

    def test_false_is_valid_evidence(self):
        checks = [["eq", "release", False]]
        self.assertEqual(assess(checks, {"release": False})["state"], "PASS")
        self.assertEqual(assess(checks, {"release": True})["state"], "BLOCK")
        result = assess(checks, {"release": 0})
        self.assertEqual(result["state"], "HOLD")
        self.assertIn("scalar type mismatch", result["reason"])
        self.assertEqual(result["failed"], [])

    def test_mixed_results_retain_all_findings(self):
        checks = [["eq", "write", False], ["present", "reviewer"], ["same", "msn", "aircraft"]]
        facts = {"write": True, "msn": "004", "aircraft": 4}
        r = assess(checks, facts)
        self.assertEqual(r["state"], "BLOCK")
        self.assertEqual(r["failed"], checks[:1])
        self.assertEqual(r["missing"], ["reviewer"])
        self.assertEqual(r["unassessed"], checks[1:])
        self.assertEqual(len(r["invalid"]), 1)
        for msg in ("Missing evidence", "Invalid evidence", "Conflicting evidence"):
            self.assertIn(msg, r["reason"])
        reverse = assess(checks, facts, on_false="HOLD", on_missing="BLOCK")
        self.assertEqual(reverse["state"], "BLOCK")

    def test_no_implicit_migration_or_permissive_missing_state(self):
        for mode in (None, "PASS", "IGNORE"):
            item = rule(1, [["present", "proof"]], on_missing=mode)
            if mode is None:
                del item["on_missing"]
            with self.assertRaises(Invalid):
                profile([item])

    def test_output_is_detached_from_inputs_and_rules(self):
        p = profile([rule(1, [["unique", "ts"]])])
        facts = {"ts": ["T1", "T2"]}
        _, out = p.evaluate(["TEST"], facts)
        out[0]["observed"]["ts"].clear()
        out[0]["predicates"][0][0] = "invalid"
        self.assertEqual(p.evaluate(["TEST"], facts)[0], "PASS")

    def test_original_structural_predicates(self):
        p = [["unique", "tcns"], ["all_same", "interfaces", "expected"]]
        good = dict(tcns=["T1", "T2"], interfaces=["A", "A"], expected="A")
        self.assertEqual(assess(p, good)["state"], "PASS")
        self.assertEqual(assess(p, dict(good, tcns=["T1", "T1"]))["failed"], p[:1])
        self.assertEqual(assess(p, dict(good, interfaces=[]))["failed"], p[1:])
        self.assertEqual(assess(p, dict(good, interfaces=["B", "A"]))["failed"], p[1:])

    def test_manual_example_separate_or_same_load_receiver(self):
        checks = [["present", "stress_record"], ["same", "claim_receiver", "load_receiver"]]
        for receiver, claim, stress, state in [
            ("B", "B", "S1", "PASS"), ("B", "A", "S1", "HOLD"),
            ("B", "B", None, "HOLD"), ("A", "A", "S2", "PASS")]:
            result = assess(checks, dict(load_receiver=receiver, claim_receiver=claim,
                                         stress_record=stress, nha="A"), on_false="HOLD")
            self.assertEqual(result["state"], state)


class ExactQuantities(unittest.TestCase):
    def test_static_inclusive_limit_and_full_precision(self):
        checks = [["lte_qty", "deflection", q("0.550")]]
        for value, state, margin in [
                ("0.5487423596267665", "PASS", "0.0012576403732335"),
                ("0.550", "PASS", "0.000"),
                ("0.550000000000000000000001", "BLOCK", "-0.000000000000000000000001")]:
            row = assess(checks, {"deflection": q(value)})
            self.assertEqual(row["state"], state)
            self.assertEqual(row["quantities"][0]["margin"], margin)
            self.assertEqual(row["quantities"][0]["unit"], "mm")

    def test_dynamic_threshold_and_missing_bound(self):
        checks = [["lte_qty", "peak", "limit"]]
        for peak, status, margin in [("0.388123", "BLOCK", "-0.138123"),
                                     ("0.250", "PASS", "0.000"),
                                     ("0.201951", "PASS", "0.048049")]:
            result = assess(checks, {"peak": q(peak, "m/s2"), "limit": q("0.250", "m/s2")})
            self.assertEqual(result["state"], status)
            self.assertEqual(result["quantities"][0]["margin"], margin)
        result = assess(checks, {"peak": q("0.250", "m/s2")})
        self.assertEqual(result["missing"], ["limit"])
        self.assertEqual(result["state"], "HOLD")
        self.assertEqual(result["quantities"], [])

    def test_band_both_edges_and_nearest_limit(self):
        # Invented test thresholds. These are not aircraft requirements.
        checks = [["within_band", "rh", q("40", "%RH"), q("60", "%RH")]]
        for rh, status, margin in [("39.9", "OUTSIDE", "-0.1"), ("40", "WITHIN", "0"),
                                   ("45", "WITHIN", "5"), ("58", "WITHIN", "2"),
                                   ("60", "WITHIN", "0"), ("60.001", "OUTSIDE", "-0.001")]:
            result = assess(checks, {"rh": q(rh, "%RH")})
            measure = result["quantities"][0]
            self.assertEqual((measure["state"], measure["margin"]), (status, margin))
            self.assertEqual((measure["lower"], measure["upper"]), ("40", "60"))

    def test_lower_threshold_literal_or_reference(self):
        for bound in (q("0.500"), "minimum"):
            for value, margin, result in [("0.499", "-0.001", "OUTSIDE"),
                                          ("0.500", "0.000", "WITHIN"),
                                          ("0.501", "0.001", "WITHIN")]:
                row = assess([["gte_qty", "thickness", bound]],
                             {"thickness": q(value), "minimum": q("0.500")})
                measurement, = row["quantities"]
                self.assertEqual((measurement["lower"], measurement["upper"]), ("0.500", None))
                self.assertEqual((measurement["margin"], measurement["state"]), (margin, result))
                self.assertEqual(row["state"], "PASS" if result == "WITHIN" else "BLOCK")
                self.assertEqual("minimum" in row["observed"], bound == "minimum")

    def test_mixed_and_referenced_inclusive_band(self):
        for lo in ("low", q("40", "%RH")):
            for hi in ("high", q("60", "%RH")):
                checks = [["within_band", "rh", lo, hi]]
                for v, m in [("39", "-1"), ("40", "0"), ("55", "5"), ("60", "0"), ("62", "-2")]:
                    facts = dict(rh=q(v, "%RH"), low=q("40", "%RH"), high=q("60", "%RH"))
                    row = assess(checks, facts)
                    measurement, = row["quantities"]
                    self.assertEqual((measurement["lower"], measurement["upper"]), ("40", "60"))
                    self.assertEqual(measurement["margin"], m)
                    self.assertEqual(row["state"], "BLOCK" if m.startswith("-") else "PASS")
                    self.assertEqual(set(row["observed"]),
                                     {"rh"} | {b for b in (lo, hi) if isinstance(b, str)})

    def test_missing_bound_preserves_evidence_policy(self):
        for check, missing in [(["gte_qty", "x", "minimum"], ["minimum"]),
                               (["within_band", "x", "low", "high"], ["high", "low"]),
                               (["within_band", "x", q("1"), "high"], ["high"])]:
            for policy in ("HOLD", "BLOCK"):
                row = assess([check], dict(x=q("2"), high=None), on_missing=policy)
                self.assertEqual(row["missing"], missing)
                self.assertEqual(row["unassessed"], [check])
                self.assertEqual(row["state"], policy)
                self.assertFalse(row["invalid"] or row["failed"] or row["quantities"])

    def test_invalid_band_is_unassessed(self):
        checks = [["within_band", "x", "low", "high"]]
        for lo, hi, reason in [(q("2"), q("1"), "inverted band limits"),
                               (q("0", "%RH"), q("2"), "unit mismatch"),
                               (q("0"), q("2", "%RH"), "unit mismatch"),
                               (q("0"), q("2e0"), "invalid fixed-point decimal")]:
            for policy in ("HOLD", "BLOCK"):
                row = assess(checks, dict(x=q("1"), low=lo, high=hi), on_missing=policy)
                self.assertEqual(row["state"], policy)
                self.assertIn(reason, row["invalid"][0])
                self.assertEqual(row["unassessed"], checks)
                self.assertFalse(row["missing"] or row["failed"] or row["quantities"])

    def test_equal_dynamic_bounds_allow_singleton(self):
        row = assess([["within_band", "x", "low", q("0.500")]],
                     {"x": q("0.500"), "low": q("0.5")})
        self.assertEqual(row["state"], "PASS")
        self.assertEqual(row["quantities"][0]["margin"], "0.000")

    def test_invalid_decimal_and_unit_never_pass(self):
        checks = [["lte_qty", "reading", q("0.550")]]
        for value in [q("5.5e-1"), q("+0.55"), q(True), q(0.55), q(" 0.550"), q("00.550"),
                      q(".550"), q("0."), q("0.55\n"), q("0,5"), q("NaN"), q("Infinity"),
                      q("0.55", "m"), q("0.55", "m/s2"), q("0.55", "%RH"),
                      q("0.55", "MM"), q("0.55", "mm "), q("0.55", None),
                      q("1"*13), q("0."+"1"*25), "0.55", {"value": "0.55"},
                      dict(q("0.55"), original="inches")]:
            with self.subTest(value=value):
                row = assess(checks, {"reading": value})
                self.assertEqual(row["state"], "HOLD")
                self.assertTrue(row["invalid"])
                self.assertEqual(row["unassessed"], checks)
                self.assertFalse(row["failed"] or row["quantities"])

    def test_reject_invalid_profile_before_data(self):
        for p in (["lte_qty", "load", 1], ["lte_qty", "load", q("1e2")],
                  ["within_band", "load", q("2"), q("1")],
                  ["within_band", "load", q("1"), q("2", "m/s2")],
                  ["within_band", "load", "BAD-LOWER", q("2")],
                  ["within_band", "load", "lower", None],
                  ["gte_qty", "load", q("1e3")], ["gte_qty", "load"],
                  ["eval", "load", "code"]):
            with self.assertRaises(Invalid):
                profile([rule(1, [p])])

    def test_decimal_context_does_not_change_results(self):
        maximum = "999999999999.999999999999999999999999"
        with localcontext() as ctx:
            ctx.prec = 2
            ctx.traps[Inexact] = True
            row = assess([["lte_qty", "reading", q(maximum)]], {"reading": q("-"+maximum)})
        self.assertEqual(row["quantities"][0]["margin"], "1999999999999.999999999999999999999998")


class StaticChecks(unittest.TestCase):
    def test_disjoint_intervals_across_gates_are_rejected_before_data(self):
        for other in (["within_band", "x", q("0.600"), q("0.800")],
                      ["within_band", "x", q("0.600"), "high"],
                      ["gte_qty", "x", q("0.500000000000000000000001")]):
            p = profile([rule(1, [["lte_qty", "x", q("0.500")]]), rule(2, [other])],
                        {"LEFT": ["LB-001"], "RIGHT": ["LB-002"]})
            for gates in (["LEFT", "RIGHT"], ["RIGHT", "LEFT"]):
                with self.assertRaisesRegex(Invalid, "empty literal interval for x"):
                    p.evaluate(gates, {})

    def test_reject_incompatible_units_across_selected_rules(self):
        with self.assertRaisesRegex(Invalid, "incompatible literal units for x"):
            profile([rule(1, [["gte_qty", "x", q("0.500")]]),
                     rule(2, [["within_band", "x", "low", q("1", "%RH")]])])

    def test_static_intersection_includes_touching_edges_and_independent_fields(self):
        checks = [["lte_qty", "x", q("0.500")], ["within_band", "x", q("0.5"), q("0.8")],
                  ["gte_qty", "x", q("0.10")], ["gte_qty", "rh", q("40", "%RH")]]
        self.assertEqual(assess(checks, dict(x=q("0.5"), rh=q("50", "%RH")))["state"], "PASS")
        with self.assertRaisesRegex(Invalid, "empty literal interval"):
            profile([rule(1, checks + [["within_band", "x", "low", q("0.499")]])])

    def test_dynamic_thresholds_are_checked_only_at_runtime(self):
        checks = [["gte_qty", "x", "low"], ["lte_qty", "x", q("0.5")]]
        row = assess(checks, {"x": q("0.50"), "low": q("0.6")})
        self.assertEqual(row["failed"], checks[:1])
        self.assertEqual(row["quantities"][0]["margin"], "-0.10")

    def test_transitive_in_single_gate_with_reverse_edges(self):
        items = [["eq", "a", "X"], ["eq", "c", "Y"], ["same", "a", "b"], ["same", "c", "b"]]
        for checks in (items, list(reversed(items))):
            with self.assertRaisesRegex(Invalid, "incompatible constant"):
                profile([rule(1, checks)])

    def test_typed_conflict_only_when_gates_combine(self):
        p = profile([rule(1, [["eq", "a", 1], ["same", "a", "b"]]),
                     rule(2, [["eq", "c", True], ["same", "c", "b"]])],
                    {"LEFT": ["LB-001"], "RIGHT": ["LB-002"]})
        self.assertEqual(p.evaluate(["LEFT"], {"a": 1, "b": 1})[0], "PASS")
        self.assertEqual(p.evaluate(["RIGHT"], {"b": True, "c": True})[0], "PASS")
        for gates in (["LEFT", "RIGHT"], ["RIGHT", "LEFT"]):
            with self.assertRaisesRegex(Invalid, "incompatible constant"):
                p.evaluate(gates, {})

    def test_cycle_and_repeated_rules_are_safe(self):
        p = profile([rule(1, [["eq", "a", "X"], ["same", "a", "b"], ["same", "c", "b"]]),
                     rule(2, [["eq", "c", "X"], ["same", "a", "c"]])],
                    {"LEFT": ["LB-001"], "RIGHT": ["LB-002", "LB-001"]})
        status, rows = p.evaluate(["RIGHT", "LEFT"], {"a": "X", "b": "X", "c": "X"})
        self.assertEqual(status, "PASS")
        self.assertEqual([r["id"] for r in rows], ["LB-001", "LB-002"])

    def test_strict_json(self):
        for raw in [b'{"id":1,"id":2}', b'{"a":1.0}', b'{"a":NaN}', b'{"a":1e4}']:
            with self.assertRaises(Invalid):
                parse(raw)


if __name__ == "__main__":
    unittest.main()
