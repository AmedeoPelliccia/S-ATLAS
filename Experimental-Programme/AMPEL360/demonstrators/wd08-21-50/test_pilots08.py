"""Reproduce the two WD08 proposals with Python unittest, including under -O."""
from copy import deepcopy
import unittest

from pilots08 import WD07, assess_join, selective_replay, verified_fixture, wd


class Pilots(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report, cls.events = verified_fixture()
        cls.prediction = cls.events["EVT-2150-004"]
        cls.plan = cls.events["EVT-2150-009"]

    @classmethod
    def tearDownClass(cls):
        wd.require(wd.canonical(cls.report) + b"\n" == (WD07 / "report07.json").read_bytes(),
                   "baseline changed during replay")

    def test_population(self):
        self.assertEqual(len({r["contract"] for r in self.events.values()}), 14)
        self.assertEqual(len({r["cepc"] for r in self.events.values()}), 15)

    def test_two_independent_bindings_to_one_criterion(self):
        self.assertNotEqual(self.prediction["cepc"], self.plan["cepc"])
        self.assertEqual(assess_join(self.prediction, self.plan), "CRITERION_MATCH")

    def test_missing_and_reversed_inputs(self):
        self.assertEqual(assess_join(self.prediction, None), "HOLD_MISSING_INPUT")
        self.assertEqual(assess_join(self.plan, self.prediction), "HOLD_WRONG_USE")

    def test_changed_or_absent_criterion(self):
        other = deepcopy(self.plan)
        src = other["facts"]["sources"]["DB0001"]
        src["rev"] = "02"
        self.assertEqual(assess_join(self.prediction, other), "HOLD_CRITERION_CONFLICT")
        del other["facts"]["sources"]["DB0001"]
        self.assertEqual(assess_join(self.prediction, other), "HOLD_MISSING_CRITERION")

    def test_scope_and_input_status(self):
        for field, value, outcome in (
                ("scope", "different study scope", "HOLD_SCOPE_REVIEW"),
                ("scope", None, "HOLD_SCOPE_REVIEW"),
                ("historical", "HELD", "HOLD_INPUT"),
                ("result", "BLOCK", "HOLD_INPUT")):
            with self.subTest(field=field, value=value):
                other = deepcopy(self.plan)
                target = other["facts"] if field == "scope" else other
                target[field] = value
                self.assertEqual(assess_join(self.prediction, other), outcome)

    def test_malformed_sources_never_match_each_other(self):
        for key, value, outcome in (
                ("files", {}, "HOLD_MISSING_CRITERION"),
                ("files", {"DB0001.json": "0" * 64}, "HOLD_CRITERION_CONFLICT"),
                ("kamc", "", "HOLD_CRITERION_CONFLICT"),
                ("rev", 1, "HOLD_CRITERION_CONFLICT"),
                ("tcn", None, "HOLD_BINDING")):
            with self.subTest(key=key, value=value):
                pair = deepcopy((self.prediction, self.plan))
                for row in pair:
                    row["facts"]["sources"]["DB0001"][key] = value
                self.assertEqual(assess_join(*pair), outcome)

    def test_selective_replay_and_stale_hold(self):
        selected, incremental = selective_replay(self.report, self.events)
        # Generate the control profile independently of the stored WD07 change study.
        proposal = wd.pinned("lbrex.json", wd.POLICY)
        proposal["revision"] = "04-PROPOSED"
        rule = next(r for r in proposal["rules"] if r["id"] == "LB-006")
        rule.update(revision="04-PROPOSED", reason="Request a second review reference for the BOM selection.")
        rule["check"].append(["present", "bom_review_ref"])
        profile = wd.Profile(wd.canonical(proposal), wd.digest(proposal))
        full = {k: profile.evaluate(r["gate"].split(" + "), r["facts"])
                for k, r in self.events.items()}
        self.assertEqual(wd.canonical(incremental), wd.canonical(full))
        self.assertEqual(len(selected), 5)
        self.assertEqual(sum(len(incremental[k][1]) for k in selected), 27)
        self.assertEqual(sum(len(result[1]) for result in full.values()), 62)
        changed = {k for k in full if self.events[k]["result"] != full[k][0]}
        self.assertEqual(len(changed), 4)
        self.assertEqual(len({self.events[k]["cepc"] for k in changed}), 3)

        key = "EVT-2150-001"
        row = self.events[key]
        stale = incremental.copy()
        stale[key] = (row["result"], row["checks"])
        self.assertTrue(all(stale[k][0] == full[k][0] for k in full))
        self.assertEqual([k for k in full if stale[k] != full[k]], [key])
        check = next(c for c in full[key][1] if c["id"] == "LB-006")
        self.assertEqual(check["state"], "HOLD")
        self.assertEqual(check["missing"], ["bom_review_ref"])
        self.assertEqual(check["failed"], [["all_same", "bom_interfaces", "interface"]])


if __name__ == "__main__":
    unittest.main()
