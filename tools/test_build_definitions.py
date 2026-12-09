# Generated 2026-12-09 - Claude Opus 5.5 - tests of tools/build_definitions.py
"""Run from the repository root: python3 -B tools/test_build_definitions.py"""
import contextlib
import io
import pathlib
import shutil
import sys
import tempfile
import unittest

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


if __name__ == "__main__":
    unittest.main()
