"""Check the draft review routes independently of the HTML build."""
import csv
import unittest

from build import BASE, ROOT, build


class ReviewRoutes(unittest.TestCase):
    def test_skill_proposal_with_and_without_programme(self):
        _, core, _, tours = build()
        skill = core["WD08-SKILLS"]
        self.assertEqual(skill["uri"], "core/WD08-SKILLS")
        self.assertNotIn("registerPath", skill)
        self.assertNotIn("FREECAD-CASE", core)
        self.assertIn(["WD08-API", "WD08-SKILLS", "WD08-CHECKER", "CLDB"],
                      [t["path"] for t in tours])

        profile = ROOT / "Experimental-Programme" / "AMPEL360"
        if not profile.exists():
            return
        _, combined, edges, routes = build(profile)
        self.assertEqual(combined["WD08-SKILLS"], skill)
        case = combined["FREECAD-CASE"]
        self.assertEqual(case["space"], "AMPEL360")
        self.assertEqual(case["registerLabel"], "Explorer")
        self.assertEqual(ROOT / case["registerPath"],
                         profile / "demonstrators/freecad-21-50/S-ATLAS_FreeCAD_21-50.html")
        self.assertIn(["STUDIES", "FREECAD-CASE", "WD08-SKILLS"],
                      [r["path"] for r in routes if r["space"] == case["space"]])
        self.assertIn(("FREECAD-CASE", "WD08-SKILLS"),
                      {(e["from"], e["to"]) for e in edges})

    def test_core_review(self):
        _, nodes, _, routes = build()
        paths = [r["path"] for r in routes]
        self.assertIn(["WD08", "WD08-API", "WD08-CHECKER", "ENGINE07",
                       "WD07", "L-BREX", "SAT-DP-07"], paths)
        self.assertIn(["CLDB", "AGES", "AGES-OWL", "AGES-PLCS"], paths)
        self.assertEqual(nodes["ENGINE07"]["source"], "Lifecycle-Business-Rules/engine07.py")
        with (BASE / nodes["SAT-DP-07"]["source"]).open(encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual([r["id"] for r in rows], [f"SAT-DP-{i:03d}" for i in range(1, 35)])
        self.assertEqual({r["decision_status"] for r in rows}, {"OPEN"})

    def test_explorers_and_joint_use(self):
        profile = ROOT / "Experimental-Programme" / "AMPEL360"
        if not profile.exists():
            self.skipTest("Programme profile absent")
        _, nodes, edges, routes = build(profile)
        for draft in ["WD06", "WD07"]:
            case = nodes[draft + "-CASE"]
            snapshot = ROOT / case["registerPath"]
            self.assertEqual(snapshot.parent, (ROOT / case["path"]).parent)
            self.assertIn(draft, snapshot.name)
            self.assertEqual(case["registerLabel"], "Explorer")
        self.assertIn(["EVT-2150-004", "WD08-CASE", "EVT-2150-009"],
                      [r["path"] for r in routes])
        self.assertIn(("AGES-CASE", "AGES-OWL"),
                      {(e["from"], e["to"]) for e in edges})
