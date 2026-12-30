"""Regression checks for the WD05 graph. The core can run by itself."""
import csv
import json
import unittest

from build import BASE, ROOT, build


class WorkingDraft(unittest.TestCase):
    def test_decision_register(self):
        _, nodes, _, routes = build()
        rows = [line.strip("|").strip().split(" | ") for line in nodes["WD05"]["body"].splitlines()
                if line.startswith("| SAT-DP-")]
        self.assertEqual([row[0] for row in rows], [f"SAT-DP-{i:03d}" for i in range(1, 20)])
        with (BASE / nodes["SAT-DP"]["source"]).open(encoding="utf-8-sig", newline="") as stream:
            actual = list(csv.reader(stream))
        self.assertEqual([row[:3] for row in actual[1:]], rows)
        self.assertIn(["WD05", "KAM", "TCI", "CEP", "JOURNAL", "DECISION"],
                      [route["path"] for route in routes])
        self.assertTrue(all(node["space"] == "core" and "registerPath" not in node
                            for node in nodes.values()))


PROFILE = ROOT / "Experimental-Programme" / "AMPEL360"


@unittest.skipUnless(PROFILE.exists(), "Programme profile absent")
class ProfileReplay(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.nodes, edges, routes = build(PROFILE)
        cls.links = {(e["from"], e["label"], e["to"]) for e in edges}
        cls.paths = [r["path"] for r in routes]

    def test_scope_and_reader(self):
        for key, core in build()[1].items():
            self.assertEqual(self.nodes[key], core)
        reader = self.nodes["WD05-CASE"]["registerPath"]
        self.assertEqual(self.nodes["WD05-NOTE"]["registerPath"], reader)
        self.assertTrue((ROOT / reader).resolve().is_relative_to(PROFILE))
        self.assertTrue((ROOT / reader).is_file())
        self.assertIn("SIMULATION_ONLY", self.nodes["WD05-BH0002"]["body"])
        self.assertIn(["EVT-2150-011", "WD05-BH0002", "EVT-2150-016", "CSDB"], self.paths)

    def test_receipt_identity_and_history(self):
        keys = [key for key in self.nodes if key.startswith("EVT-2150-")]
        self.assertEqual(set(keys), {f"EVT-2150-{i:03d}" for i in range(1, 17)})
        for index, key in enumerate(keys, 1):
            node = self.nodes[key]
            receipt = json.loads((ROOT / node["path"]).read_bytes())["body"]
            self.assertEqual((receipt["event"], receipt["seq"]), (key, index))
            self.assertIn(receipt["verdict"], node["title"])
            self.assertIn("HELD" if key == "EVT-2150-001" else "ACCEPTED", node["title"])
            for tcn in receipt["tcns"]:
                self.assertIn(tcn, node["body"])
        self.assertEqual(keys[-1], "EVT-2150-003")
        self.assertIn(("EVT-2150-003", "retries", "EVT-2150-002"), self.links)
        self.assertIn(("EVT-2150-002", "records the correction to", "EVT-2150-001"), self.links)
        self.assertIn(["WD05-CASE", "EVT-2150-001", "EVT-2150-002", "EVT-2150-003"], self.paths)


if __name__ == "__main__":
    unittest.main()
