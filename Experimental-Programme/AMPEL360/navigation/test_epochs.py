"""The programme owns the example phase codes. Run from this directory."""
from pathlib import Path
import re
import sys
import unittest

PROGRAMME = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROGRAMME.parents[1] / "System-of-Systems/navigation"))
from build import build


class LifecycleExample(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.nodes, cls.edges, cls.routes = build(PROGRAMME)

    def test_primary_groups(self):
        actual = [(e["from"], e["to"]) for e in self.edges
                  if self.nodes[e["to"]]["type"] == "phase" and e["label"] == "includes"]
        expected = [(group, "LC-" + letter)
                    for group, letters in (("E1", "ABCD"), ("E2", "EFGHIJ"),
                                           ("E3", "KLMN"), ("E4", "OPQ"))
                    for letter in letters]
        self.assertCountEqual(actual, expected)
        self.assertCountEqual([n for n, x in self.nodes.items() if x["type"] == "phase"],
                              [p for _, p in expected])
        for epoch, phase in expected:
            for node in (epoch, phase):
                self.assertEqual(self.nodes[node]["space"], "AMPEL360")
                self.assertTrue(self.nodes[node]["body"].strip())

    def test_handoffs(self):
        expected = re.findall(r'^\| (LC-[A-Q]) → (LC-[A-Q]) \|',
                              self.nodes["PHASES"]["body"], re.M)
        edges = [(e["from"], e["to"]) for e in self.edges
                 if e["from"].startswith("LC-") and e["to"].startswith("LC-")]
        self.assertCountEqual(edges, expected)
        self.assertEqual(len(set(edges)), 22)
        self.assertTrue({("LC-F","LC-G"), ("LC-G","LC-H"), ("LC-M","LC-J"),
                         ("LC-M","LC-B"), ("LC-P","LC-K"), ("LC-P","LC-Q")} <= set(edges))
        self.assertNotIn(("LC-F","LC-H"), edges)
        self.assertEqual({b for a, b in edges if a == "LC-N"}, {"LC-M"})

    def test_documentation_in_the_guided_route(self):
        routes = [r["path"] for r in self.routes if r["space"] == "AMPEL360"]
        self.assertIn(["PHASES", "E1", "LC-C", "LC-D", "LC-E", "LC-F",
                       "E2", "LC-J", "LC-K", "E3"], routes)
        expected = {
            "E1": ("maintenance planning", "technical publications"),
            "LC-C": ("DMU", "maintenance tasks"),
            "LC-F": ("Before first flight", "Configuration Zero", "every difference"),
            "LC-J": ("Before each delivery", "as-delivered configuration", "release evidence",
                     "recipient access", "Hold delivery for that MSN"),
            "LC-K": ("delivery manifest", "technical publications"),
        }
        for node, phrases in expected.items():
            with self.subTest(node=node):
                for phrase in phrases:
                    self.assertIn(phrase, self.nodes[node]["body"])

    def test_core_does_not_depend_on_profile(self):
        _, core, _, _ = build()
        self.assertEqual(core, {k: v for k,v in self.nodes.items() if v["space"] == "core"})
        routes = [r["path"] for r in self.routes if r["space"] == "AMPEL360"]
        self.assertIn(["PHASES","E4","LC-O","LC-P","LC-K","E3"], routes)
        self.assertFalse(any(n["type"] in ("epoch", "phase") for n in core.values()))


if __name__ == "__main__":
    unittest.main()
