"""Regressions for both synthetic gates, each serial and each retained outcome."""
import unittest
import replay
from replay import gate


class Replay(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.events = {(p["aircraft"], p["event"]): p for p in replay.plans()}

    def test_report_and_trace(self):
        report = replay.replay()
        self.assertEqual(replay.encode(report), replay.REPORT.read_bytes())
        self.assertEqual(len(report["events"]), 4)
        self.assertEqual(set(self.events), set(replay.NEGATIVE))
        self.assertFalse(report["operational_authority"] or report["xml_updated"])
        self.assertEqual(report["aircraft_readiness"], "NOT_ASSESSED")
        for event in report["events"]:
            draft, failed, corrected = event["attempts"]
            self.assertEqual([r["result"] for r in event["attempts"]], ["HOLD", "HOLD", "PASS"])
            self.assertIn("LB-916", draft["findings"])
            self.assertIn("LB-918" if draft["gate"] == "FIRST_FLIGHT" else "LB-920", draft["findings"])
            self.assertEqual(corrected["basis"], "COUNTERFACTUAL")
            self.assertEqual(corrected["projection"], draft["projection"])
            self.assertEqual(corrected["projection"]["qa"], "unverified")
            self.assertEqual(len({t["attempt"] for t in event["attempts"]}), 3)
            for attempt in event["attempts"]:
                self.assertEqual(len(attempt["checks"]), 9)
                self.assertEqual(len(attempt["structural_matches"]), 3)

    def test_expected_negative_controls(self):
        expected = {"GROUND_TASK_MISSING": ["LB-912"], "STALE_COMPARISON": ["LB-917"],
                    "RECIPIENT_ACCESS_MISSING": ["LB-914"], "FALSE_NHA": ["LB-914", "LB-915"]}
        for key, trial in replay.NEGATIVE.items():
            attempt = replay.simulate(self.events[key], trial)
            self.assertEqual(attempt["findings"], expected[trial])

    def test_false_receiver_passes_structural_screen(self):
        plan = self.events["004", "DELIVERY"]
        row = replay.simulate(plan, "FALSE_NHA")
        self.assertEqual(row["structural_matches"][-1]["source"], "false_nha_issue6.json")
        self.assertEqual(row["structural_matches"][-1]["applied"], 228)
        self.assertTrue(row["projection"]["applicability_ok"])
        self.assertFalse(row["projection"]["wording_ok"])
        semantic = next(c for c in row["checks"] if c["id"] == "LB-915")
        self.assertIn(["same", "published_statement", "expected_statement"], semantic["failed"])
        self.assertEqual(semantic["observed"]["expected_statement"],
                         "The support transfers the cooling pack loads to the cabin floor crossbeam.")

    def test_opposite_aircraft_cannot_supply_content(self):
        for (msn, event), plan in self.events.items():
            other = self.events["004" if msn == "003" else "003", event]
            evidence, content, *_ = replay.prepare(plan, "RECHECK")
            foreign = replay.prepare(other, "RECHECK")[1]
            for bad in (foreign, dict(foreign, scope=content["scope"]),
                        dict(content, scope=foreign["scope"])):
                self.assertIn("LB-914", gate.evaluate(plan, evidence, bad)["findings"])

    def test_wrong_recipient_and_stale_disposition(self):
        for plan in self.events.values():
            evidence, content, *_ = replay.prepare(plan, "RECHECK")
            evidence["records"][-1]["recipient"] = "Another team"
            self.assertIn("LB-911", gate.evaluate(plan, evidence, content)["findings"])
            evidence["records"][-1]["disposition"]["issue_key"] = "older"
            self.assertIn("LB-916", gate.evaluate(plan, evidence, content)["findings"])

    def test_swapping_bytes_and_disposition_together_fails(self):
        for plan in self.events.values():
            evidence, content, *_ = replay.prepare(plan, "RECHECK")
            item = evidence["records"][-1]
            item["payload_sha256"] = item["disposition"]["payload_sha256"] = "a" * 64
            self.assertIn("LB-914", gate.evaluate(plan, evidence, content)["findings"])

    def test_controls_cannot_be_reused_for_delivery(self):
        for msn in ("003", "004"):
            plan = self.events[msn, "DELIVERY"]
            evidence, content, *_ = replay.prepare(self.events[msn, "FIRST_FLIGHT"], "RECHECK")
            failures = gate.evaluate(plan, evidence, content)["findings"]
            self.assertTrue({"LB-911", "LB-912", "LB-919", "LB-920"} <= set(failures))

    def test_deadline_and_observation_window(self):
        for plan in self.events.values():
            evidence, content, *_ = replay.prepare(plan, "RECHECK")
            for t in (plan["event_at"], plan["event_at"] + 1, None, True, 0):
                self.assertIn("LB-913", gate.evaluate(plan, dict(evidence, checked_at=t), content)["findings"])

    def test_delivery_binding(self):
        for msn in ("003", "004"):
            plan = self.events[msn, "DELIVERY"]
            evidence, content, *_ = replay.prepare(plan, "RECHECK")
            for changes in ({"delivery_aircraft": "005"}, {"as_delivered": "simulated old fit"}):
                result = gate.evaluate(plan, dict(evidence, **changes), content)
                self.assertIn("LB-919", result["findings"])

    def test_replay_cannot_release(self):
        for plan in self.events.values():
            evidence, content, *_ = replay.prepare(plan, "RECHECK")
            for changes in ({"requested_use": "RELEASE"}, {"authorise_event": True}):
                self.assertEqual(gate.evaluate(plan, dict(evidence, **changes), content)["result"], "BLOCK")


if __name__ == "__main__":
    unittest.main()
