"""Conformance and negative controls for the read-only receiver overlay."""
from copy import deepcopy
import unittest

from receiver08 import compare, coverage, load_contracts, plan_inputs, receipt, verified_fixture, wd


class Receiver(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.policy = load_contracts()
        cls.report, cls.events = verified_fixture()
        cls.spec = cls.policy["PLAN_COVERAGE"]
        cls.predicted = cls.events["EVT-2150-004"]["facts"]
        cls.plan = cls.events["EVT-2150-009"]
        cls.docs = plan_inputs(cls.policy, cls.events)

    def test_population_and_decisions(self):
        before = wd.digest(self.report)
        self.assertEqual(len(self.policy["tasks"]), 14)
        self.assertEqual([len(self.report[k]) for k in ("records", "scenarios", "engineering")], [16, 38, 16])
        self.assertEqual(compare(self.policy, self.report), 335)
        self.assertEqual(wd.digest(self.report), before)

    def test_route_and_action_drift(self):
        for key in ("receipt", "on_pass", "engineering"):
            with self.subTest(field=key):
                altered = deepcopy(self.policy)
                altered["tasks"]["CTR-ANA-VER-01"][key] = [] if key != "on_pass" else "Release."
                with self.assertRaises(ValueError):
                    compare(altered, self.report)

    def test_missing_file_or_unavailable_query(self):
        altered = deepcopy(self.plan)
        del altered["facts"]["sources"]["DB0002"]
        with self.assertRaisesRegex(ValueError, "task binding"):
            receipt(self.policy, altered)
        for use in ("PUBLISH", "UNKNOWN"):
            altered = deepcopy(self.plan)
            altered["facts"]["request_use"] = use
            with self.assertRaisesRegex(ValueError, "unsupported query"):
                receipt(self.policy, altered)

    def test_removed_ai_field_and_duplicate_publish_trigger(self):
        scenario = deepcopy(self.events["EVT-2150-016"])
        scenario["removed"] = ["ai_source"]
        scenario["overrides"] = {"editorial_release_granted": False, "request_use": "PUBLISH"}
        scenario["facts"]["request_use"] = "PUBLISH"
        self.assertEqual(receipt(self.policy, scenario), ["BASE", "LIMITS", "INTAKE", "CLAIM", "AI", "PUBLISH"])

    def test_plan_cannot_close_a_claim(self):
        self.assertEqual((self.plan["historical"], self.plan["gate"]), ("ACCEPTED", "BASE"))
        result = coverage(self.spec, self.docs, self.predicted)
        self.assertEqual((result["planning"], result["physical_verification"], result["claim"]),
                         ("MATCH", "OPEN", "HOLD"))
        self.assertEqual(result["full_tone_evidence"], "NOT_DEMONSTRATED")
        self.assertEqual(len(result["planned_tones_Hz"]), 31)
        self.assertEqual(len(result["reported_options"]), 4)
        for item in result["reported_options"]:
            self.assertEqual(sorted([item["governing_Hz"]] + item["other_tones_without_rows_Hz"]),
                             result["planned_tones_Hz"])
        self.assertIsNone(result["article"])
        self.assertIsNone(result["approved_physical_method"])
        self.assertIs(result["measured"], False)
        self.assertIs(result["release"], False)

    def test_wrong_scope_binding_or_digest(self):
        for field in ("scope", "tcn", "digest", "missing"):
            with self.subTest(field=field):
                altered = deepcopy(self.events)
                facts = altered["EVT-2150-009"]["facts"]
                if field == "scope":
                    facts["scope"] = "MSN 005 alone"
                elif field == "missing":
                    del altered["EVT-2150-004"]
                elif field == "tcn":
                    facts["sources"]["BQ0001"]["tcn"] = facts["sources"]["DB0002"]["tcn"]
                else:
                    facts["sources"]["BQ0001"]["files"]["BQ0001.json"] = "0" * 64
                with self.assertRaises(ValueError):
                    plan_inputs(self.policy, altered)

    def test_plan_method_and_physical_flags(self):
        for code, key, value in (("BQ0001", "requirement", "DB0001@02"),
                                 ("BQ0001", "physical_evidence", "Closed"),
                                 ("BQ0001", "analysis", "Compare the average only"),
                                 ("DB0001", "amplitude_factor", "1.00"),
                                 ("DB0001", "force_N_rms", "6"),
                                 ("DB0001", "sensor", "FLOOR-P02-Z"),
                                 ("DB0001", "tones_Hz", list(range(45, 75))),
                                 ("DB0001", "upper_limit_m_s2", "0.251"),
                                 ("DB0002", "physical_qualification", 0)):
            with self.subTest(field=key):
                docs = deepcopy(self.docs)
                docs[code][key] = value
                with self.assertRaises(ValueError):
                    coverage(self.spec, docs, self.predicted)

    def test_mislabelled_or_duplicate_predictions(self):
        for key, value in (("prediction_measured", True), ("structure_verified", True),
                           ("required_sensor", "FLOOR-P02-Z"), ("requirement_ref", "DB0001@02"),
                           ("predictions", self.predicted["predictions"][:-1]),
                           ("predictions", self.predicted["predictions"] * 2)):
            with self.subTest(field=key):
                with self.assertRaises(ValueError):
                    coverage(self.spec, self.docs, dict(self.predicted, **{key: value}))


if __name__ == "__main__":
    unittest.main()
