"""Check the draft review routes independently of the HTML build."""
import csv
import json
import unittest

from build import BASE, ROOT, build


class ReviewRoutes(unittest.TestCase):
    def test_receiving_tasks_and_preview_sources(self):
        profile = ROOT / "Experimental-Programme" / "AMPEL360"
        if not profile.exists():
            self.skipTest("Programme profile absent")
        _, nodes, _, routes = build(profile)
        schema = json.loads((ROOT / nodes["WD08-PREVIEW"]["path"]).read_bytes())
        skill = json.loads((ROOT / nodes["FREECAD-PROFILE"]["path"]).read_bytes())
        self.assertEqual(skill["format"], schema["properties"]["format"]["const"])
        paths = {node["source"] for node in nodes.values()
                 if node["space"] != "core" and (node.get("article") or node.get("detailFirst"))}
        for folder, files in [
            ("wd08-21-50", ("RECEIVER.md", "QUANTITIES.md", "receiver_contracts.json",
                            "receiver08.py", "quantity_review.py", "compare_archive.py")),
            ("freecad-21-50", ("skill-profile.json", "validator.py", "observations.py",
                               "observations.json", "test_document.py", "test_mesh.py",
                               "test_observations.py")),
        ]:
            for name in files:
                self.assertIn(f"demonstrators/{folder}/{name}", paths)
        tours = [r["path"] for r in routes if r["space"] != "core"]
        for start, end in [("EVT-2150-009", "WD08-RECEIVER"), ("WD07-STATIC", "ENGINE07"),
                           ("WD08-PREVIEW", "FREECAD-OBSERVATIONS")]:
            self.assertTrue(any(t[0] == start and t[-1] == end for t in tours))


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
