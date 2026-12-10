# Generated 2026-12-09 - Claude Opus 5.5 - tests of tools/build_definitions.py
# Revised 2026-12-09 - Claude Opus 5.5 - the two columns generated from the SToST registers
# Revised 2026-12-09 - Claude Opus 5.5 - routes, section 5
# Revised 2026-12-09 - Claude Opus 5.5 - lifecycle stages, section 6
"""Run from the repository root: python3 -B tools/test_build_definitions.py"""
import contextlib
import io
import re
import pathlib
import shutil
import sys
import tempfile
import unittest

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_definitions as bd  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
PARTS = ("000-009_General-Information-and-Service", "008_Levelling-and-Weighing", "008-200_Levelling",
         "008-210_Levelling-Points")


class Definitions(unittest.TestCase):
    def setUp(self):
        self.root = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root)
        self.root.joinpath(*PARTS).mkdir(parents=True)
        self.file = self.root / bd.FILE

    def apply(self):
        with contextlib.redirect_stdout(io.StringIO()):
            return bd.main([str(self.root), "--apply", "--date", "2026-12-09"])

    def edit(self, old, new):
        text = self.file.read_text(encoding="utf-8")
        self.assertEqual(text.count(old), 1, old)
        self.file.write_text(text.replace(old, new), encoding="utf-8")

    def define(self):
        self.apply()
        self.edit("| | 008-200 | | Levelling | |", "| | 008-200 | | Levelling | Levelling of the aircraft. |")
        self.edit("| Chapter | State | Drafted | Sources |\n|---|---|---|---|\n",
                  "| Chapter | State | Drafted | Sources |\n|---|---|---|---|\n| 008 | proposed | 2026-12-09 | Doctrine |\n")

    def test_the_repository_file_is_current(self):
        self.assertEqual(bd.problems(ROOT), [])

    def test_a_run_keeps_what_a_person_wrote(self):
        self.define()
        self.edit('version: "0.1.0"', 'version: "0.2.0"')
        before = self.file.read_text(encoding="utf-8")
        self.apply()
        self.assertEqual(self.file.read_text(encoding="utf-8"), before)
        self.assertEqual(bd.problems(self.root), [])

    def test_a_new_folder_adds_a_blank_row_and_keeps_the_rest(self):
        self.define()
        self.root.joinpath(*PARTS[:3], "008-220_Weighing-Points").mkdir()
        self.assertIn("differs", " ".join(bd.problems(self.root)))
        self.apply()
        text = self.file.read_text(encoding="utf-8")
        self.assertIn("| | | 008-220 | Weighing Points | |", text)
        self.assertIn("| | 008-200 | | Levelling | Levelling of the aircraft. |", text)
        self.assertEqual(bd.problems(self.root), [])

    def test_the_stages_carry_the_names_of_agents_md(self):
        row = next(line for line in (ROOT / "AGENTS.md").read_text(encoding="utf-8").split("\n")
                   if line.startswith("| Stage |"))
        named = [(code, name.strip()) for code, name in re.findall(r"`(LC-[A-N])` ([^·|]+)", row)]
        self.assertEqual(named, [(code, name) for code, name, _, _ in bd.LIFECYCLE])

    def test_the_band_register_names_the_stages_as_the_glossary(self):
        register = ROOT / "studies" / "research" / "band" / "stost_band.yaml"
        names = yaml.safe_load(register.read_text(encoding="utf-8"))["binding"]["stage_names"]
        self.assertEqual(list(names.items()), [(code, name) for code, name, _, _ in bd.LIFECYCLE])

    def test_the_moments_are_those_of_the_readme_model(self):
        prp = sorted((ROOT / "studies").glob("SATLAS-RVW-PRP-002_*.md"))
        if not prp:
            self.skipTest("PRP-002 is not in this tree")
        text = prp[-1].read_text(encoding="utf-8").split("### 8.2", 1)[1].split("\n### ", 1)[0]
        moments = {}
        for line in text.split("\n"):
            c = bd.cells(line)
            if c and c[0] not in ("Moment",) and not set(c[0]) <= set("-:"):
                for code, name in re.findall(r"`(LC-[A-N])` ([^,`]+)", c[1]):
                    moments[code] = (c[0], name.strip().rstrip(","))
        self.assertEqual(moments, {code: (moment, name) for code, name, moment, _ in bd.LIFECYCLE})

    def test_the_glossary_of_stages_is_generated(self):
        self.define()
        text = self.file.read_text(encoding="utf-8")
        self.assertIn("## " + bd.SECTION_STAGES, text)
        self.assertLess(text.index("## " + bd.SECTION_ROUTES), text.index("## " + bd.SECTION_STAGES))
        self.assertLess(text.index("## " + bd.SECTION_STAGES), text.index("## " + bd.SECTION_LOG))
        for code, name, moment, scope in bd.LIFECYCLE:
            self.assertIn(f"| `{code}` | {name} | {moment} | {scope} |", text)
            self.assertIsNone(bd.FORBIDDEN.search(f"{name} {moment} {scope}"), code)
        self.edit("| `LC-I` | Installation and Interface |", "| `LC-I` | Installation |")
        self.assertIn("differs", " ".join(bd.problems(self.root)))
        self.apply()
        self.assertEqual(bd.problems(self.root), [])

    def test_the_stages_to_examine_first_repeat_prp_002(self):
        prp = sorted((ROOT / "studies").glob("SATLAS-RVW-PRP-002_*.md"))[-1]
        text = prp.read_text(encoding="utf-8").split("### 7.1 Stages to examine first", 1)[1].split("\n## ", 1)[0]
        rows = [bd.cells(line) for line in text.split("\n")]
        rows = [c for c in rows if c and c[0] != "Profile" and not set(c[0]) <= set("-:")]
        self.assertEqual([(c[0], c[1], c[3]) for c in rows], list(bd.PROFILE_STAGES))

    def test_the_stages_to_examine_first_cover_the_profiles(self):
        register = ROOT / "studies" / "research" / "band" / "stost_band.yaml"
        profiles = yaml.safe_load(register.read_text(encoding="utf-8"))["binding"]["profiles"]
        self.assertEqual([p.strip("`") for p, _, _ in bd.PROFILE_STAGES],
                         [p for p in profiles if p != "navigation"])

    def test_the_view_of_the_stages_to_examine_first_is_generated(self):
        self.define()
        text = self.file.read_text(encoding="utf-8")
        self.assertLess(text.index("## " + bd.SECTION_STAGES), text.index("### 6.1 Stages to examine first"))
        self.assertLess(text.index("### 6.1 Stages to examine first"), text.index("## " + bd.SECTION_LOG))
        for p, s, b in bd.PROFILE_STAGES:
            self.assertIn(f"| {p} | {s} | {b.replace('(§', '(PRP-002 §')} |", text)
        self.edit("| `governance` |", "| `rules` |")
        self.assertIn("differs", " ".join(bd.problems(self.root)))
        self.apply()
        self.assertEqual(bd.problems(self.root), [])

    def test_a_definition_without_its_folder_stops_the_run(self):
        self.define()
        self.root.joinpath(*PARTS).rmdir()
        self.root.joinpath(*PARTS[:3]).rmdir()
        with self.assertRaises(SystemExit) as stop:
            self.apply()
        self.assertIn("008-200", str(stop.exception))
        self.assertNotIn("008-210", str(stop.exception))  # a blank row holds nothing to lose
        self.assertIn("Levelling of the aircraft.", self.file.read_text(encoding="utf-8"))

    def test_a_pipe_in_a_definition_stops_the_run(self):
        self.define()
        self.edit("Levelling of the aircraft. |", "Levelling | of the aircraft. |")
        with self.assertRaises(SystemExit):
            self.apply()

    def test_the_rules_of_a_definition_are_checked(self):
        self.define()
        self.edit("Levelling of the aircraft.", "Levelling of the aircraft at TRL 6.")
        self.assertTrue(any("'TRL'" in p for p in bd.problems(self.root)))
        self.edit("| 008 | proposed | 2026-12-09 | Doctrine |\n", "")
        self.assertTrue(any("no row in section 4" in p for p in bd.problems(self.root)))

    def test_a_source_row_needs_a_state_a_date_and_a_definition(self):
        self.define()
        self.edit("| 008 | proposed | 2026-12-09 |", "| 008 | draft | 2026-02-30 |")
        self.assertTrue(any("needs a state" in p for p in bd.problems(self.root)))
        self.edit("Levelling of the aircraft. |", "|")
        self.assertTrue(any("no definition" in p for p in bd.problems(self.root)))

    def test_an_escaped_pipe_in_a_definition_is_reported(self):
        self.define()
        self.edit("Levelling of the aircraft.", r"Levelling \| of the aircraft.")
        self.assertTrue(any("holds '|'" in p for p in bd.problems(self.root)))

    def test_without_a_register_every_node_is_to_be_examined(self):
        self.define()
        self.assertIn("| | 008-200 | | Levelling | Levelling of the aircraft. | To be examined | To be examined |",
                      self.file.read_text(encoding="utf-8"))

    def test_a_file_of_version_0_2_0_is_read_and_rewritten(self):
        self.define()
        current = self.file.read_text(encoding="utf-8")
        old = current.replace(bd.HEAD_DEFS + "\n|---|---|---|---|---|---|---|", bd.HEAD_DEFS_V02 + "\n|---|---|---|---|---|")
        old = old.replace(" | To be examined | To be examined |", " |")
        self.assertNotIn("| To be examined |", old)  # the rows have five cells again
        self.file.write_text(old, encoding="utf-8")
        self.apply()
        self.assertEqual(self.file.read_text(encoding="utf-8"), current)


class Columns(unittest.TestCase):
    """The last two columns, from a copy of the pilot register on a tree that holds its nodes."""
    PILOT = ("studies/stost/stost_check.py", "studies/stost/stost_pilot.yaml", "studies/stost/stost_views.md")

    def setUp(self):
        self.root = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root)
        for rel in self.PILOT:
            (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / rel, self.root / rel)
        register = self.root / self.PILOT[1]
        st = bd.checker(self.root)
        for node in st.yaml.safe_load(register.read_text(encoding="utf-8"))["binding"]["nodes"].values():
            if node["path"] != "README.md":
                (self.root / node["path"]).parent.mkdir(parents=True, exist_ok=True)
        self.file = self.root / bd.FILE
        self.apply()

    def apply(self):
        with contextlib.redirect_stdout(io.StringIO()):
            return bd.main([str(self.root), "--apply", "--date", "2026-12-09"])

    def cells(self, code):
        rows = [c for c in map(bd.cells, self.file.read_text(encoding="utf-8").split("\n"))
                if c and len(c) == 7 and code in c[:3]]  # a row of the definitions, not a route of section 5
        self.assertEqual(len(rows), 1, code)
        return rows[0]

    def test_decisions_and_references_of_a_node(self):
        row = self.cells("012-110")
        self.assertEqual(len(row), 7)
        self.assertIn("**LC-B** — Which provisions should the design reserve for replenishment interfaces? (S01)", row[5])
        self.assertIn("**LC-I** — Who defines the ramp safety zone and verifies the interface with the airport? (S03)",
                      row[5])
        self.assertEqual(row[5].count("**LC-I**"), 2)  # two questions at one stage stay two
        self.assertIn("**Joint industry report** · EUROCAE / SAE International · EUROCAE ER-034 / SAE AIR8466 · "
                      "[S01](studies/stost/stost_views.md#s01)", row[6])
        self.assertIn("[S02](studies/stost/stost_views.md#s02) · finding G2 open", row[6])
        self.assertEqual(bd.problems(self.root), [])

    def test_a_candidate_stays_out_and_a_reviewed_inheritance_shows(self):
        self.assertNotIn("E01", " ".join(self.cells("000-470")))
        row = self.cells("028-110")
        self.assertIn("(P01)", row[5])
        self.assertIn("[P01](studies/stost/stost_views.md#p01) · from `028-100`", row[6])
        self.assertIn("(P02, P03)", row[5])

    def test_a_node_without_decisions_is_to_be_examined(self):
        self.assertEqual(self.cells("012-100")[5:], [bd.TO_EXAMINE, bd.TO_EXAMINE])
        row = self.cells("024-360")
        self.assertEqual(row[5], bd.TO_EXAMINE)
        self.assertTrue(row[6].startswith("Open finding G4a, technical evidence: "))

    def test_a_change_of_the_register_is_seen(self):
        register = self.root / self.PILOT[1]
        text = register.read_text(encoding="utf-8")
        old = "Which provisions should the design reserve for replenishment interfaces?"
        self.assertEqual(text.count(old), 1)
        register.write_text(text.replace(old, "Which provisions should the design reserve for the interface?"),
                            encoding="utf-8")
        self.assertIn("differs", " ".join(bd.problems(self.root)))
        self.apply()
        self.assertIn("reserve for the interface? (S01)", self.cells("012-110")[5])
        self.assertEqual(bd.problems(self.root), [])

    def test_a_node_of_a_register_missing_from_the_tree_is_reported(self):
        node = self.root / "010-019_Ground-Handling-and-Servicing/012_Servicing/012-100_Replenishing/012-110_Energy-Carrier-Servicing"
        node.rmdir()
        self.assertTrue(any("at 012-110, which is not a node of the tree" in p for p in bd.problems(self.root)))

    def route(self, cells):
        head = bd.HEAD_ROUTES + "\n|---|---|---|---|---|\n"
        text = self.file.read_text(encoding="utf-8")
        self.assertEqual(text.count(head), 1)
        self.file.write_text(text.replace(head, head + "| " + " | ".join(cells) + " |\n"), encoding="utf-8")

    def test_a_route_joins_the_decision_of_its_question_and_follows_the_references(self):
        question = "Which provisions should the design reserve for replenishment interfaces?"
        self.route(["012-110", "pointer", "LC-B", question, "the provisions are at [the pilot](studies/stost/stost_views.md)"])
        self.apply()
        row = self.cells("012-110")
        self.assertIn(f"**LC-B** — {question} (S01, route)", row[5])
        self.assertTrue(row[6].endswith("Route · pointer · the provisions are at [the pilot](studies/stost/stost_views.md)"))
        self.assertEqual(bd.problems(self.root), [])

    def test_a_route_alone_makes_a_node_examined(self):
        self.route(["012-100", "index", "LC-A", "Which subdivision answers the reader?", "opens its subdivisions"])
        self.apply()
        row = self.cells("012-100")
        self.assertEqual(row[5:], ["**LC-A** — Which subdivision answers the reader? (route)",
                                   "Route · index · opens its subdivisions"])
        self.assertEqual(bd.problems(self.root), [])

    def test_the_rules_of_a_route_are_checked(self):
        self.route(["012-100", "shortcut", "LC-Z", "Which subdivision answers the reader", "see LC01 at [`012-110`](INDEX.md)"])
        self.apply()
        found = " ".join(bd.problems(self.root))
        for words in ("has kind 'shortcut'", "names no stage", "written as a question", "holds 'LC01'",
                      "links 012-110 to INDEX.md"):
            self.assertIn(words, found)

    def test_a_route_without_its_folder_stops_the_run(self):
        self.route(["012-990", "rule", "LC-A", "Which rule applies?", "the rule is held here"])
        with self.assertRaises(SystemExit) as stop:
            self.apply()
        self.assertIn("012-990", str(stop.exception))

    def test_a_cell_splits_only_on_pipes_that_are_not_escaped(self):
        self.assertEqual(bd.cells(r"| a \| b | c |"), [r"a \| b", "c"])


if __name__ == "__main__":
    unittest.main()
