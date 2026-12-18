"""Additional decision screens for deflection. All test inputs are synthetic."""
from copy import deepcopy
from pathlib import Path
import unittest

import quantity_review as q

try:
    from jsonschema import Draft202012Validator
except ImportError:
    Draft202012Validator = None


class GuardReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cases = q.source_cases()
        cls.a, cls.c = cases["STATIC-A-597"], cases["STATIC-C-597"]

    def test_six_assessments(self):
        for case, original, margin, actions in (
                (self.a, "WITHIN", "0.0012576403732335", ("BLOCK", "PASS", "HOLD")),
                (self.c, "OUTSIDE", "-0.0810537135707817", ("BLOCK", "HOLD", "HOLD"))):
            before = deepcopy(case)
            for guard, expected in zip((None, "0.001", "0.002"), actions, strict=True):
                trial = None if guard is None else q.trial(case, "0.001", guard)
                with self.subTest(case=case["id"], guard=guard):
                    result = q.review(case, trial)
                    self.assertEqual(result["action"], expected)
                    self.assertEqual(result["guarded"], {"BLOCK": "UNASSESSED", "PASS": "WITHIN",
                                                         "HOLD": "OUTSIDE"}[expected])
                    self.assertEqual(result["margin"], {"value": margin, "unit": "mm"})
                    self.assertEqual(result["baseline"], original)
                    self.assertIs(result["release"], False)
                    self.assertEqual([x["id"] for x in result["checks"]], ["LB-901", "LB-902"])
            self.assertEqual(case, before)

    def test_missing_is_explicit_and_never_waives(self):
        for field in ("basis", "applies_to", "allowance", "guard"):
            trial = q.trial(self.a, "0.001", "0.001")
            del trial[field]
            result = q.review(self.a, trial)
            self.assertEqual((result["action"], result["guarded"]), ("BLOCK", "UNASSESSED"))
            self.assertEqual(result["checks"][0]["missing"], [field])
            self.assertFalse(result["checks"][0]["failed"])

    def test_invalid_is_not_weaker_than_missing(self):
        for field in ("allowance", "guard"):
            for bad in ({"value": "0.001", "unit": "m/s2"}, {"value": "1e-3", "unit": "mm"},
                        {"value": 0.001, "unit": "mm"}, {"value": True, "unit": "mm"}, 1, []):
                trial = q.trial(self.a, "0.001", "0.001")
                trial[field] = bad
                result = q.review(self.a, trial)
                self.assertEqual((result["action"], result["guarded"]), ("BLOCK", "UNASSESSED"))
                self.assertTrue(result["checks"][0]["invalid"])

    def test_guard_boundary_and_precision(self):
        for guard, action in (("0.001257640373233500000000", "PASS"),
                              ("0.001257640373233500000001", "HOLD")):
            result = q.review(self.a, q.trial(self.a, "0.001", guard))
            self.assertEqual(result["action"], action)

    def test_field_bounds(self):
        for allowance, guard, action in (("0.550", "0.550", "HOLD"), ("0.000", "0.551", "BLOCK"),
                                         ("0.002", "0.001", "BLOCK"), ("-0.01", "0.001", "BLOCK")):
            self.assertEqual(q.review(self.a, q.trial(self.a, allowance, guard))["action"], action)
        check = q.review(self.a, q.trial(self.a, "0.551", "0.550"))["checks"][0]
        self.assertIn("inverted band limits", check["reason"])
        self.assertEqual(check["state"], "BLOCK")

    def test_signed_zero(self):
        for allowance, guard in (("-0", "0.001"), ("0", "-0.000")):
            outcome = q.review(self.a, q.trial(self.a, allowance, guard))
            self.assertEqual((outcome["guarded"], outcome["action"]), ("UNASSESSED", "BLOCK"))
        self.assertEqual(q.review(self.a, q.trial(self.a, "0", "0"))["action"], "PASS")

    def test_substitutions_and_physical_claims(self):
        self.assertEqual(q.review(self.a, q.trial(self.c, "0", "0"))["action"], "BLOCK")
        trial = q.trial(self.a, "0", "0")
        trial["basis"] = "PHYSICAL_MEASUREMENT"
        self.assertEqual(q.review(self.a, trial)["action"], "BLOCK")
        for field in ("tip_limit", "margin", "release", "physical_qualification"):
            with self.assertRaisesRegex(q.engine.Invalid, "unexpected trial field"):
                q.review(self.a, {field: True})

    def test_case_and_policy_pins(self):
        changed = deepcopy(self.a)
        changed["checks"][0]["quantities"][0]["margin"] = "0.55"
        with self.assertRaisesRegex(q.engine.Invalid, "modified comparison"):
            q.review(changed)
        with self.assertRaisesRegex(q.engine.Invalid, "hash mismatch"):
            q.engine.Profile(q.PROFILE.read_bytes() + b" ", q.PIN)

    @unittest.skipUnless(Draft202012Validator, "optional jsonschema Draft 2020-12 dependency")
    def test_schema_then_interpreter(self):
        schema = Path(q.engine.__file__).with_name("lbrex-0.7.schema.json")
        validator = Draft202012Validator(q.engine.parse(schema.read_bytes()))
        profile = q.engine.parse(q.PROFILE.read_bytes())
        validator.validate(profile)
        profile["rules"][0]["check"][-1][2:] = [{"value": x, "unit": "mm"} for x in ("2", "1")]
        validator.validate(profile)
        raw = q.engine.canonical(profile)
        with self.assertRaisesRegex(q.engine.Invalid, "inconsistent band"):
            q.engine.Profile(raw, q.engine.sha(raw))


if __name__ == "__main__":
    unittest.main()
