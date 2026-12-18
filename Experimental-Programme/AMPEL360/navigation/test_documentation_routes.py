"""Verify the programme's two documentation walks without rendering HTML."""
from pathlib import Path
import sys
import unittest

PROGRAMME = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROGRAMME.parents[1] / "System-of-Systems/navigation"))
from build import build


class DocumentationRoutes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.nodes, edges, routes = build(PROGRAMME)
        cls.links = {(e["from"], e["to"]) for e in edges}
        cls.walks = [r["path"] for r in routes if r["space"] == "AMPEL360"
                     and "DOC-2150-REPORT" in r["path"]]

    def test_programme_sources_and_phases(self):
        self.assertEqual(self.nodes["WD08-DOC-RULES"]["space"], "core")
        for node, source in [("DOC-2150", "README.md"), ("DOC-2150-REPORT", "report.json")]:
            self.assertEqual(self.nodes[node]["source"], "demonstrators/documentation-21-50/" + source)
            self.assertEqual(self.nodes[node]["msns"], ["003", "004"])
        self.assertTrue(self.nodes["DOC-2150-REPORT"]["detailFirst"])
        for phase in ("LC-F", "LC-J"):
            self.assertIn((phase, "DOC-2150"), self.links)

    def test_serial_walks_end_at_the_current_applicable_dm(self):
        self.assertEqual(len(self.walks), 2)
        for msn, series, variant in [("003", "STD", "A"), ("004", "CUSTOM", "B")]:
            with self.subTest(msn=msn):
                dm = f"DMC-AMPEL360-{variant}-21-50-0100-00A-040A-A_000-02_EN-US"
                self.assertIn(["WD08-DOC-RULES", "DOC-2150", "DOC-2150-REPORT",
                               "MSN-" + msn, "DOC-2150-" + msn, "PATH-" + series, dm], self.walks)
                self.assertEqual(self.nodes[dm]["state"], "current")
                self.assertIn(msn, self.nodes[dm]["msns"])
                self.assertIn(("MSN-" + msn, dm), self.links)
                self.assertIn(msn, self.nodes["PATH-" + series]["msns"])
                self.assertEqual({b for a, b in self.links if a == "DOC-2150-" + msn
                                  and self.nodes[b]["type"] == "dm"}, {dm})

    def test_gate_cards_separate_installations(self):
        for msn, support, receiver in [("003", "SUP-I", "mounting frame"),
                                       ("004", "SUP-L", "floor crossbeam")]:
            card = self.nodes["DOC-2150-" + msn]
            self.assertEqual(card["msns"], [msn])
            self.assertIn(support, card["summary"])
            self.assertIn(receiver, card["summary"])
            for term in ("FIRST_FLIGHT", "DELIVERY", "unverified draft"):
                self.assertIn(term, card["body"])


if __name__ == "__main__":
    unittest.main()
