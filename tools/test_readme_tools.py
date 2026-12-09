# Generated 2026-12-09 - Claude Opus 5.5 - tests of tools/draft_readme.py and tools/check_readme.py
"""Run from the repository root: python3 -B tools/test_readme_tools.py"""
import contextlib
import io
import pathlib
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_stubs  # noqa: E402
import check_readme  # noqa: E402
import draft_readme  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
BAND = "studies/research/band/stost_band.yaml"
VIEWS = "studies/research/band/stost_band_views.md"


def fill(text):
    """Answer every question of the template with a declared gap, as an author would mark one."""
    for prompt in sorted(draft_readme.prompts(), key=len, reverse=True):
        text = text.replace(f"*{prompt}*", "Not verified: answer pending.")
    return text


def codes(problems):
    return {p.split(" ", 1)[0] for p in problems}


class Templates(unittest.TestCase):
    def test_every_template_is_generated(self):
        self.assertEqual(draft_readme.stale_templates(ROOT), [])
        self.assertEqual(len(draft_readme.TEMPLATE_NAMES), 12)

    def test_templates_ask_questions_and_carry_placeholders(self):
        for name in draft_readme.TEMPLATE_NAMES:
            with self.subTest(template=name):
                self.assertIn("C5", codes(check_readme.check(draft_readme.render_template(name))))


class Skeletons(unittest.TestCase):
    def test_a_skeleton_leaves_only_questions_to_answer(self):
        cases = (("049-900", "closure", [], None, None), ("028-110", "home", ["system"], BAND, VIEWS),
                 ("028-150", "home", ["system", "interface"], None, None), ("008", "index", [], None, None),
                 ("000-100", "pointer", [], None, None), ("028-120", "template", ["information"], None, None))
        for code, role, profiles, register, views in cases:
            with self.subTest(code=code, role=role):
                _, text = draft_readme.skeleton(ROOT, code, role, profiles, register, views, "2026-12-09")
                problems = check_readme.check(text)
                self.assertTrue(problems)
                self.assertEqual(codes(problems), {"C5"}, problems)
                self.assertEqual(check_readme.check(fill(text)), [])

    def test_a_skeleton_keeps_the_identity_of_the_stub(self):
        _, text = draft_readme.skeleton(ROOT, "049-900", "closure", [], day="2026-12-09")
        self.assertIn('title: "049-900 — Chapter Closure Evidence Glossary and Register"', text)
        self.assertIn("**Group** of chapter [`049`](../README.md) · **Role:** closure · **Status:** draft", text)
        self.assertIn("| [`049-980`](049-980_Delta/README.md) | Delta |", text)
        self.assertIn("- Doctrine, plane 2: none. The text of the former group `049-900`", text)
        self.assertNotIn("SToST:begin", text)
        _, text = draft_readme.skeleton(ROOT, "028-110", "home", ["system"], BAND, VIEWS, "2026-12-09")
        self.assertIn(f"<!-- SToST:begin node=028-110 register={BAND} views={VIEWS} -->", text)

    def test_refusals(self):
        cases = (("000-050", "home", ["governance"], None, None),      # written by hand
                 ("028-100", "home", ["system", "interface"], None, None),  # mixed, with children
                 ("028-110", "closure", [], None, None),                # closure outside NNN-900
                 ("028-110", "index", [], None, None),                  # index without children
                 ("028-110", "pointer", ["system"], None, None),        # a pointer has no profile
                 ("028-110", "home", [], None, None),                   # a home needs a profile
                 ("028-110", "home", ["system"], "./x.yaml", "y.md"),   # marker paths from the root
                 ("028-999", "home", ["system"], None, None))           # no such node
        for code, role, profiles, register, views in cases:
            with self.subTest(code=code, role=role):
                with self.assertRaises(SystemExit):
                    draft_readme.skeleton(ROOT, code, role, profiles, register, views, "2026-12-09")

    def test_apply_writes_over_a_stub_only(self):
        tmp = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp)
        parts = ("000-009_General-Information-and-Service", "008_Levelling-and-Weighing", "008-200_Levelling")
        for depth in range(1, 4):
            folder = tmp.joinpath(*parts[:depth])
            folder.mkdir()
            if depth >= 2:
                kids = [parts[depth]] if depth < 3 else []
                (folder / "README.md").write_text(build_stubs.render_stub(parts[:depth], kids, "**Source for the "
                                                  "audit:** none; the node is new in this tree."), encoding="utf-8")
        args = ["skeleton", "008-200", "--role", "home", "--profile", "activity", "--date", "2026-12-09",
                "--root", str(tmp), "--apply"]
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(draft_readme.main(args), 0)
            readme = tmp.joinpath(*parts, "README.md")
            self.assertIn("**Profile:** activity · **Status:** draft", readme.read_text(encoding="utf-8"))
            with self.assertRaises(SystemExit):
                draft_readme.main(args)

    def test_the_draw_is_reproducible(self):
        nodes = draft_readme.coded_folders(ROOT)
        self.assertEqual(len(nodes), len({rel for rel, _ in nodes}))
        out = []
        for _ in range(2):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                draft_readme.main(["draw", "1796817600", "--root", str(ROOT)])
            out.append(buf.getvalue())
        self.assertEqual(out[0], out[1])
        self.assertTrue((ROOT / out[0].strip().split("\t")[3] / "README.md").is_file())


class Writes(unittest.TestCase):
    def tmp(self):
        tmp = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp)
        return tmp

    def test_an_invalid_date_is_refused(self):
        for day in ("2026-02-30", "2026-12-9", "20261209", "today"):
            with self.subTest(day=day):
                with self.assertRaises(SystemExit):
                    draft_readme.skeleton(ROOT, "028-110", "home", ["system"], day=day)

    def test_a_write_keeps_the_mode_and_leaves_no_temporary_file(self):
        path = self.tmp() / "README.md"
        path.write_text("old\n", encoding="utf-8")
        path.chmod(0o640)
        draft_readme.write_atomic(path, "new\n")
        self.assertEqual(path.read_bytes(), b"new\n")
        self.assertEqual(path.stat().st_mode & 0o777, 0o640)
        self.assertEqual([x.name for x in path.parent.iterdir()], ["README.md"])

    def test_a_readme_changed_after_it_was_read_is_left_alone(self):
        path = self.tmp() / "README.md"
        path.write_text("edited by hand\n", encoding="utf-8")
        with self.assertRaises(SystemExit):
            draft_readme.write_if_unchanged(path, "the stub as read\n", "skeleton\n")
        self.assertEqual(path.read_text(encoding="utf-8"), "edited by hand\n")
        draft_readme.write_if_unchanged(path, "edited by hand\n", "skeleton\n")
        self.assertEqual(path.read_text(encoding="utf-8"), "skeleton\n")

    def test_a_draw_with_nothing_to_draw_stops_cleanly(self):
        tmp = self.tmp()
        for extra in ([], ["--stubs"]):
            with self.subTest(extra=extra):
                with self.assertRaises(SystemExit) as stop:
                    draft_readme.main(["draw", "1", "--root", str(tmp)] + extra)
                self.assertIn("STOP: no coded folder", str(stop.exception))


class Checker(unittest.TestCase):
    BAD = """\
---
code: 072-210
title: Electric Machine Cooling Interfaces
level: subdivision
role: interface
profile: interface
status: draft
version: 0.1.0
date: 2026-12-09
agnostic: true
---

# 072-210 — Electric Machine Cooling Interfaces

## Lifecycle and information needs

| Stage | Information needed | Owner | Source | Evidence |
|---|---|---|---|---|
| Design | Interface drawing | Propulsion | Programme | Review at TRL 4 |

<!-- SToST begin: 072-210 | register: studies/stost/... -->
"""

    def test_the_errors_of_a_free_answer_are_found(self):
        problems = check_readme.check(self.BAD)
        self.assertEqual(codes(problems), {"C1", "C2", "C4", "C6"}, problems)
        self.assertTrue(any("role 'interface'" in p for p in problems))
        self.assertTrue(any("missing field document_id" in p for p in problems))
        self.assertTrue(any("'Design'" in p for p in problems))
        self.assertTrue(any("TRL" in p for p in problems))

    def test_sections_out_of_order_are_found(self):
        _, text = draft_readme.skeleton(ROOT, "028-110", "home", ["system"], day="2026-12-09")
        text = fill(text).replace("## 5. Programme data", "## Notes\n\n## 5. Programme data")
        self.assertEqual(codes(check_readme.check(text)), {"C3"})

    def test_a_readme_without_role_gets_the_marker_check_only(self):
        self.assertEqual(check_readme.check("# Title\n\n<!-- SToST begin -->\n", full=False)[0][:2], "C6")
        self.assertEqual(check_readme.check("# Title\n\nPlain text, CODE and TRL.\n", full=False), [])

    def test_the_repository_passes(self):
        self.assertEqual(check_readme.check_tree(ROOT), [])


if __name__ == "__main__":
    unittest.main()
