# Generated 2026-12-09 - Claude Opus 5.5 - tests of the README projection of stost_check.py, on the frozen pilot register
"""Run from this folder: python3 test_stost_project.py"""
import contextlib
import hashlib
import io
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

import yaml

import stost_check as st

HERE = Path(__file__).resolve().parent
PILOT = HERE / "stost_pilot.yaml"
NODE = "000-470"


class Projection(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.register = self.tmp / "studies" / "stost" / "stost_pilot.yaml"
        self.register.parent.mkdir(parents=True)
        shutil.copyfile(PILOT, self.register)
        raw = self.register.read_bytes()
        self.d = yaml.load(raw.decode("utf-8"), Loader=st.StrictLoader)
        self.views = self.register.parent / "stost_views.md"
        self.views.write_text(st.view(self.d, st.validate(self.d), self.register.name,
                                      hashlib.sha256(raw).hexdigest()), encoding="utf-8")
        self.readme = self.tmp / self.d["binding"]["nodes"][NODE]["path"]
        self.readme.parent.mkdir(parents=True)
        self.write(self.readme, NODE)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write(self, path, node, end=True):
        marker = (f"<!-- SToST:begin node={node} register=studies/stost/stost_pilot.yaml "
                  f"views=studies/stost/stost_views.md -->")
        path.write_text("# Title\n\nWritten by hand.\n\n" + marker + "\n" + (st.README_END + "\n" if end else "")
                        + "\nTail written by hand.\n", encoding="utf-8")

    def apply(self):
        problems, changes = st.project(self.register, self.tmp)
        self.assertEqual(problems, [])
        for path, _, new in changes:
            st.write_atomic(path, new)
        return changes

    def test_apply_fills_the_block_and_keeps_the_text_outside(self):
        self.assertEqual(len(self.apply()), 1)
        text = self.readme.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("# Title\n\nWritten by hand.\n\n<!-- SToST:begin"))
        self.assertTrue(text.endswith(st.README_END + "\n\nTail written by hand.\n"))
        self.assertIn(st.README_NOTE, text)
        direct = [k for k, l in self.d["links"].items() if l["node"] == NODE]
        for key in direct:
            self.assertIn(f"#{key.lower()})", text)

    def test_apply_is_idempotent(self):
        self.apply()
        self.assertEqual(st.project(self.register, self.tmp), ([], []))

    def test_hand_edit_inside_the_block_is_reported(self):
        self.apply()
        text = self.readme.read_text(encoding="utf-8")
        self.readme.write_text(text.replace("| Stage |", "| Phase |"), encoding="utf-8")
        problems, changes = st.project(self.register, self.tmp)
        self.assertEqual(problems, [])
        self.assertEqual(len(changes), 1)

    def test_missing_end_marker_is_refused(self):
        self.write(self.readme, NODE, end=False)
        with self.assertRaises(st.RegisterError):
            st.project(self.register, self.tmp)

    def test_block_in_another_nodes_readme_is_refused(self):
        other = self.tmp / "elsewhere" / "README.md"
        other.parent.mkdir()
        self.write(other, NODE)
        problems, _ = st.project(self.register, self.tmp)
        self.assertTrue(any("does not have this README" in p for p in problems))

    def test_node_outside_the_trial_is_refused(self):
        root = self.d["binding"]["root"]
        self.assertNotIn(root, self.d["binding"]["trial"])
        path = self.tmp / self.d["binding"]["nodes"][root]["path"]
        self.write(path, root)
        problems, _ = st.project(self.register, self.tmp)
        self.assertTrue(any("not a trial node" in p for p in problems))

    def test_stale_views_are_refused(self):
        self.views.write_text(self.views.read_text(encoding="utf-8") + "\nedited\n", encoding="utf-8")
        problems, _ = st.project(self.register, self.tmp)
        self.assertTrue(any("differs from the generated views" in p for p in problems))

    def test_command_line_check_fails_before_apply_and_passes_after(self):
        def run(*args):
            argv, sys.argv = sys.argv, ["stost_check.py", str(self.register), *args]
            try:
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    return st.main()
            finally:
                sys.argv = argv
        self.assertEqual(run("--check-project", str(self.tmp)), 1)
        self.assertEqual(run("--project-apply", str(self.tmp)), 0)
        self.assertEqual(run("--check-project", str(self.tmp)), 0)


if __name__ == "__main__":
    unittest.main()
