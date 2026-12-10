# Generated 2026-12-09 - Claude Opus 5.5 - tests of the README projection of stost_check.py, on the frozen pilot register
# Extended 2026-12-09 after the re-audit of PR 5: view identity, review order, required blocks, kept bytes and mode
"""Run from this folder: python3 test_stost_project.py"""
import contextlib
import copy
import hashlib
import importlib.util
import io
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import yaml

import stost_check as st

HERE = Path(__file__).resolve().parent
PILOT = HERE / "stost_pilot.yaml"
TOOL = HERE / "stost_check.py"
LINT = HERE.parent.parent / "tools" / "satlas_lint.py"
NODE = "000-470"
REGISTER = "studies/stost/stost_pilot.yaml"
VIEWS = "studies/stost/stost_views.md"


def cli(*args):
    r = subprocess.run([sys.executable, "-B", str(TOOL), *map(str, args)], capture_output=True, text=True,
                       env=dict(os.environ, PYTHONHASHSEED="1"))
    return r.returncode, r.stdout + r.stderr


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

    def write(self, path, node, end=True, register=REGISTER, views=VIEWS):
        marker = f"<!-- SToST:begin node={node} register={register} views={views} -->"
        path.write_text("# Title\n\nWritten by hand.\n\n" + marker + "\n" + (st.README_END + "\n" if end else "")
                        + "\nTail written by hand.\n", encoding="utf-8")

    def apply(self):
        problems, changes = st.project(self.register, self.tmp)
        self.assertEqual(problems, [])
        for path, _, new in changes:
            st.write_atomic(path, new)
        return changes

    def regenerate(self, d):
        """Write d as the register of the temporary repository and regenerate its views."""
        self.register.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
        raw = self.register.read_bytes()
        self.views.write_text(st.view(d, st.validate(d), self.register.name, hashlib.sha256(raw).hexdigest()),
                              encoding="utf-8")

    def test_apply_fills_the_block_and_keeps_the_text_outside(self):
        self.assertEqual(len(self.apply()), 1)
        text = self.readme.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("# Title\n\nWritten by hand.\n\n<!-- SToST:begin"))
        self.assertTrue(text.endswith(st.README_END + "\n\nTail written by hand.\n"))
        self.assertIn(st.README_NOTE, text)
        direct = [k for k, l in self.d["links"].items() if l["node"] == NODE]
        for key in direct:
            self.assertIn(f"#{key.lower()})", text)

    def test_without_stage_names_the_block_keeps_five_columns(self):
        self.apply()
        text = self.readme.read_text(encoding="utf-8")
        self.assertIn("| Stage | Reader | Decision | Evidence needed | Home and reference |", text)
        self.assertNotIn(st.STAGE_COLUMN, text)

    def test_stage_names_fill_the_second_column(self):
        d = copy.deepcopy(self.d)
        d["binding"]["stage_names"] = {s: f"Stage {s[-1]} name" for s in d["binding"]["stages"]}
        self.regenerate(d)
        self.apply()
        text = self.readme.read_text(encoding="utf-8")
        self.assertIn(f"| Stage | {st.STAGE_COLUMN} | Reader | Decision | Evidence needed | Home and reference |\n"
                      "|---|---|---|---|---|---|", text)
        stages = {l["stage"] for l in self.d["links"].values() if l["node"] == NODE}
        for stage in stages:
            self.assertIn(f"| {stage} | Stage {stage[-1]} name | ", text)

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

    # Re-audit of PR 5, finding 3: required blocks and marker paths.

    def test_marker_paths_are_written_from_the_root(self):
        for register, views in (("./" + REGISTER, VIEWS), (REGISTER, "./" + VIEWS), ("studies//stost/stost_pilot.yaml",
                                VIEWS), ("studies/../" + REGISTER, VIEWS), ("/" + REGISTER, VIEWS)):
            with self.subTest(register=register, views=views):
                self.write(self.readme, NODE, register=register, views=views)
                with self.assertRaisesRegex(st.RegisterError, "repository root"):
                    st.project(self.register, self.tmp)

    def test_required_block_absent_then_stale(self):
        d = copy.deepcopy(self.d)
        d["binding"]["readme_blocks"] = [NODE]
        self.regenerate(d)
        self.readme.write_text("# Title\n\nNo block yet.\n", encoding="utf-8")
        problems, changes = st.project(self.register, self.tmp)
        self.assertEqual(changes, [])
        self.assertTrue(any("is required" in p and NODE in p for p in problems), problems)
        self.write(self.readme, NODE)
        self.apply()
        self.assertEqual(st.project(self.register, self.tmp), ([], []))
        text = self.readme.read_text(encoding="utf-8")
        self.readme.write_text(text.replace("| Stage |", "| Phase |"), encoding="utf-8")
        self.assertEqual(cli(self.register, "--check-project", self.tmp)[0], 1)

    def test_required_blocks_are_trial_nodes(self):
        self.d["binding"]["readme_blocks"] = [self.d["binding"]["root"]]
        with self.assertRaisesRegex(st.RegisterError, "must be a trial node"):
            st.validate(self.d)

    def test_lint_t9_checks_registers_without_any_block(self):
        spec = importlib.util.spec_from_file_location("satlas_lint", LINT)
        lint = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(lint)
        shutil.copyfile(TOOL, self.tmp / "studies" / "stost" / "stost_check.py")
        d = copy.deepcopy(self.d)
        d["binding"]["readme_blocks"] = [NODE]
        self.regenerate(d)
        self.readme.write_text("# Title\n\nNo block yet.\n", encoding="utf-8")
        self.assertTrue(any("is required" in p for p in lint.stost_blocks(self.tmp)))
        self.write(self.readme, NODE)
        self.apply()
        self.assertEqual(lint.stost_blocks(self.tmp), [])
        twin = self.tmp / "studies" / "other" / "stost_pilot.yaml"
        twin.parent.mkdir()
        shutil.copyfile(self.register, twin)
        self.assertTrue(any("used twice" in p for p in lint.stost_blocks(self.tmp)))

    # Re-audit of PR 5, finding 4: the file around the block keeps its bytes and its mode.

    def test_windows_line_ends_and_mode_are_kept(self):
        raw = self.readme.read_bytes().replace(b"\n", b"\r\n")
        self.readme.write_bytes(raw)
        os.chmod(self.readme, 0o640)
        head, tail = raw.split(st.README_END.encode())
        head = head[:head.index(b"\n", head.index(b"<!-- SToST:begin")) + 1]
        self.assertEqual(len(self.apply()), 1)
        after = self.readme.read_bytes()
        self.assertTrue(after.startswith(head))
        self.assertTrue(after.endswith(st.README_END.encode() + tail))
        block = after[len(head):after.index(st.README_END.encode())]
        self.assertGreater(block.count(b"\r\n"), 3)
        self.assertEqual(block.count(b"\n"), block.count(b"\r\n"))
        self.assertEqual(os.stat(self.readme).st_mode & 0o777, 0o640)
        self.assertEqual(st.project(self.register, self.tmp), ([], []))

    # Re-audit of PR 5, the 028-130 case: the Views link opens the section of the node.

    def test_views_link_opens_the_node_section(self):
        self.apply()
        title = self.d["binding"]["nodes"][NODE]["title"]
        self.assertEqual(title, "Environmental Objectives and Well to Wake")
        self.assertIn(f"## {NODE} · {title}\n", self.views.read_text(encoding="utf-8"))
        self.assertIn("stost_views.md#000-470--environmental-objectives-and-well-to-wake)",
                      self.readme.read_text(encoding="utf-8"))
        self.assertEqual(st.heading_anchor("S-ATLAS"), "s-atlas")


class ViewIdentity(unittest.TestCase):
    """Re-audit of PR 5, finding 1: a view is replaced only by the register that generated it."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.a, self.b = self.tmp / "first.yaml", self.tmp / "second.yaml"
        shutil.copyfile(PILOT, self.a)
        shutil.copyfile(PILOT, self.b)
        self.va, self.vb = self.tmp / "first_views.md", self.tmp / "second_views.md"
        for register, views in ((self.a, self.va), (self.b, self.vb)):
            self.assertEqual(cli(register, "--apply", views), (0, "OK updated\n"))

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_legitimate_update(self):
        self.a.write_text(self.a.read_text(encoding="utf-8").replace("reviewer: ", "reviewer: Fixture, ", 1),
                          encoding="utf-8")
        self.assertEqual(cli(self.a, "--check-view", self.va)[0], 1)
        self.assertEqual(cli(self.a, "--apply", self.va), (0, "OK updated\n"))
        self.assertEqual(cli(self.a, "--check-view", self.va), (0, "OK projection\n"))

    def test_cross_register_writes_are_refused_and_leave_the_file(self):
        for register, views in ((self.a, self.vb), (self.b, self.va)):
            with self.subTest(register=register.name):
                before = views.read_bytes()
                for mode in ("--apply", "--plan"):
                    code, out = cli(register, mode, views)
                    self.assertEqual(code, 1)
                    self.assertIn("view of register", out)
                self.assertEqual(views.read_bytes(), before)


class ReviewOrder(unittest.TestCase):
    """Re-audit of PR 5, finding 2: an override reviews an event after the record above it, never before."""

    def setUp(self):
        self.d = yaml.load(PILOT.read_text(encoding="utf-8"), Loader=st.StrictLoader)
        self.d["events"]["fixture"] = dict(source="faa-h2", date="2026-12-01", type="notice", fact="test only",
                                           url="https://example.org")
        self.link = self.d["links"]["P01"]
        self.override = self.d["overrides"][0]
        self.assertEqual((self.override["node"], self.override["link"]), ("028-110", "P01"))

    def test_override_cannot_acknowledge_before_the_reference(self):
        self.override["seen"] = ["fixture"]
        with self.assertRaisesRegex(st.RegisterError, "before the record above it"):
            st.validate(self.d)

    def test_older_local_check_stays_open_until_checked_again(self):
        self.link["seen"] = ["fixture"]
        self.link["checked_on"] = "2026-12-08"
        self.override["seen"] = ["fixture"]
        self.override["checked_on"] = "2026-12-05"
        st.validate(self.d)
        self.assertEqual(st.pending(self.d, self.link, "P01", "028-100"), [])
        self.assertEqual(st.pending(self.d, self.link, "P01", "028-110"), ["fixture"])
        self.override["checked_on"] = "2026-12-08"
        self.assertEqual(st.pending(self.d, self.link, "P01", "028-110"), [])
        self.d["snapshot"] = self.link["checked_on"] = "2026-12-09"  # a later check above reopens the review
        st.validate(self.d)
        self.assertEqual(st.pending(self.d, self.link, "P01", "028-110"), ["fixture"])

    def test_impact_view_and_readme_agree(self):
        self.link["seen"] = ["fixture"]
        self.override["seen"] = ["fixture"]
        self.override["checked_on"] = "2026-12-05"
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp)
        register = tmp / "studies" / "stost" / "stost_pilot.yaml"
        register.parent.mkdir(parents=True)
        for checked_on, status in (("2026-12-05", "REVIEW"), ("2026-12-08", "SEEN")):
            with self.subTest(override_checked_on=checked_on):
                self.override["checked_on"] = checked_on
                register.write_text(yaml.safe_dump(self.d, allow_unicode=True, sort_keys=False), encoding="utf-8")
                code, out = cli(register, "--impact", "fixture")
                self.assertEqual(code, 0, out)
                rows = [line.split("\t") for line in out.splitlines() if line.startswith("028-110\t")]
                self.assertEqual({(r[3], r[4]) for r in rows}, {("P01", status)})
                self.assertEqual(cli(register, "--apply", tmp / "studies" / "stost" / "stost_views.md")[0], 0)
                readme = tmp / self.d["binding"]["nodes"]["028-110"]["path"]
                readme.parent.mkdir(parents=True, exist_ok=True)
                readme.write_text(f"# Node\n\n<!-- SToST:begin node=028-110 register={REGISTER} views={VIEWS} -->\n"
                                  f"{st.README_END}\n", encoding="utf-8")
                self.assertEqual(cli(register, "--project-apply", tmp)[0], 0)
                text = readme.read_text(encoding="utf-8")
                opened = "- `P01` narrowed to gas, liquid · review open:" in text
                listed = "- `P01` · review open: `fixture`" in text
                self.assertEqual((opened, listed), (status == "REVIEW",) * 2)


if __name__ == "__main__":
    unittest.main()
