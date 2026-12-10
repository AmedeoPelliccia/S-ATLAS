"""Regression tests for the distributed SToST pilot. Run with python3 test_stost.py."""
import copy
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import yaml
import stost_check as st


ROOT = Path(__file__).resolve().parent
REGISTER = ROOT / "stost_pilot.yaml"
TOOL = ROOT / "stost_check.py"


def load():
    return yaml.load(REGISTER.read_text(encoding="utf-8"), Loader=st.StrictLoader)


def cli(*args, register=REGISTER, seed="1"):
    return subprocess.run([sys.executable, str(TOOL), str(register), *map(str, args)],
                          capture_output=True, env=dict(os.environ, PYTHONHASHSEED=seed))


class RegisterTests(unittest.TestCase):
    def setUp(self):
        self.data = load()

    def test_pilot(self):
        resolved = st.validate(self.data)
        self.assertEqual(len(self.data["binding"]["trial"]), 3)
        self.assertEqual({q for stage, q, src in resolved["012-110"] if stage == "LC-I"},
                         {"ramp-zone", "coupling"})
        self.assertEqual({src for stage, q, src in resolved["028-110"] if q == "carrier-quality"},
                         {"hydrogen25", "fuel26"})

    def test_stage_names(self):
        names = {s: f"Name of {s}" for s in self.data["binding"]["stages"]}
        for value, ok in ((names, True), (dict(list(names.items())[1:]), False),
                          ({**names, "LC-Z": "Extra"}, False), (dict(reversed(list(names.items()))), False),
                          ({**names, "LC-A": " "}, False)):
            data = copy.deepcopy(self.data)
            data["binding"]["stage_names"] = value
            with self.subTest(value=list(value)[:2]):
                if ok:
                    st.validate(data)
                else:
                    with self.assertRaises(st.RegisterError):
                        st.validate(data)

    def test_duplicate_keys(self):
        with self.assertRaisesRegex(st.RegisterError, "duplicate key"):
            yaml.load("sources:\n  edition: a\n  edition: b\n", Loader=st.StrictLoader)

    def test_foreign_keys(self):
        for field in ("node", "stage", "decision", "source", "kind"):
            with self.subTest(field=field):
                d = copy.deepcopy(self.data)
                d["links"]["P02"][field] = "unknown"
                with self.assertRaises(st.RegisterError):
                    st.validate(d)

    def test_source_edition_identity(self):
        self.data["sources"]["new"] = copy.deepcopy(self.data["sources"]["ramp"])
        with self.assertRaisesRegex(st.RegisterError, "already catalogued"):
            st.validate(self.data)
        self.data["sources"]["new"]["edition"] = "different edition (fixture)"
        st.validate(self.data)

    def test_duplicate_direct_claim(self):
        self.data["links"]["P09"] = copy.deepcopy(self.data["links"]["P02"])
        with self.assertRaisesRegex(st.RegisterError, "duplicate decision/source"):
            st.validate(self.data)

    def test_governance_fields(self):
        for field in ("programme", "applicability", "effectivity", "adopted_edition"):
            with self.subTest(field=field):
                d = copy.deepcopy(self.data)
                d["links"]["S01"][field] = "example"
                with self.assertRaisesRegex(st.RegisterError, "unexpected"):
                    st.validate(d)

    def test_scope_and_parent(self):
        self.data["links"]["P02"]["scope"] = ["other"]
        with self.assertRaisesRegex(st.RegisterError, "invalid members"):
            st.validate(self.data)
        self.data = load()
        self.data["binding"]["nodes"]["028-100"]["parent"] = "028-110"
        with self.assertRaisesRegex(st.RegisterError, "cyclic"):
            st.validate(self.data)

    def test_profile_and_inheritance(self):
        result = st.validate(self.data)
        ref = ("LC-A", "lca-boundary", "lca")
        self.assertNotIn(ref, result["012-110"])
        self.assertIn("candidate", result["000-470"][ref][2])
        self.assertIn("reviewed", result["028-110"][("LC-B", "storage-hazards", "faa-h2")][2])
        self.data["binding"]["nodes"]["012-110"]["profiles"].append("information")
        self.assertIn(ref, st.validate(self.data)["012-110"])

    def test_narrow_suppress_and_no_reexpansion(self):
        self.data["binding"]["node_pattern"] += "|child"  # Generic test binding includes an extra level.
        self.data["binding"]["nodes"]["child"] = dict(parent="028-110", profiles=["system"],
                                                     title="Fixture", path="fixture/README.md")
        key = ("LC-B", "storage-hazards", "faa-h2")
        for subset in (["liquid"], []):
            with self.subTest(scope=subset):
                d = copy.deepcopy(self.data)
                d["overrides"][0]["scope"] = subset
                projection = st.validate(d)["child"]
                if subset:
                    self.assertEqual(projection[key][1], subset)
                else:
                    self.assertNotIn(key, projection)
                d["overrides"].append(dict(node="child", link="P01", scope=["gas"],
                                           reason="fixture", checked_on=d["snapshot"], seen=[]))
                with self.assertRaisesRegex(st.RegisterError, "widens"):
                    st.validate(d)

    def test_shadow(self):
        another = copy.deepcopy(self.data["links"]["P01"])
        another["node"] = "028-110"
        self.data["links"]["new"] = another
        with self.assertRaisesRegex(st.RegisterError, "shadowed"):
            st.validate(self.data)
        self.data["overrides"][0]["scope"] = []
        with self.assertRaisesRegex(st.RegisterError, "shadowed"):
            st.validate(self.data)

    def test_gap_requires_closure_evidence(self):
        del self.data["gaps"]["G9"]["resolution"]
        with self.assertRaisesRegex(st.RegisterError, "closure needs"):
            st.validate(self.data)

    def test_status_review(self):
        self.assertEqual(st.pending(self.data, self.data["links"]["E02"]), ["tax-later-act"])
        self.assertEqual(st.pending(self.data, self.data["links"]["E03"]), ["tax-text-dates"])
        self.data["links"]["E03"]["seen"].append("tax-later-act")
        with self.assertRaisesRegex(st.RegisterError, "acknowledgement"):
            st.validate(self.data)

    def test_event_cannot_be_acknowledged_before_it_happened(self):
        self.data["links"]["E03"]["checked_on"] = "2026-11-25"
        with self.assertRaisesRegex(st.RegisterError, "acknowledgement"):
            st.validate(self.data)

    def test_impact_reaches_child(self):
        self.data["events"]["fixture"] = dict(source="faa-h2", date=self.data["snapshot"],
                                             type="notice", fact="test only", url="https://example.org")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fixture.yaml"
            path.write_text(yaml.safe_dump(self.data), encoding="utf-8")
            r = cli("--impact", "fixture", register=path)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual({line.split(b"\t")[0] for line in r.stdout.splitlines()}, {b"028-100", b"028-110"})
            self.assertEqual(r.stdout.count(b"REVIEW"), 2)

    def test_child_acknowledgement_is_independent(self):
        d = self.data
        d["events"]["fixture"] = dict(source="faa-h2", date=d["snapshot"], type="notice",
                                      fact="test only", url="https://example.org")
        link = d["links"]["P01"]
        link["seen"].append("fixture")
        st.validate(d)
        self.assertEqual(st.pending(d, link, "P01", "028-100"), [])
        self.assertEqual(st.pending(d, link, "P01", "028-110"), ["fixture"])
        d["overrides"][0]["seen"].append("fixture")
        st.validate(d)
        self.assertEqual(st.pending(d, link, "P01", "028-110"), [])

    def test_cli_and_determinism(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "views.md"
            self.assertEqual(cli("--plan", dest).returncode, 0)
            self.assertFalse(dest.exists())
            expected = cli("--view", seed="41")
            self.assertEqual(expected.returncode, 0, expected.stderr)
            self.assertEqual(expected.stdout, cli("--view", seed="983").stdout)
            self.assertEqual(cli("--apply", dest).returncode, 0)
            self.assertEqual(dest.read_bytes(), expected.stdout)
            self.assertEqual(cli("--apply", dest).stdout, b"OK current\n")
            self.assertEqual(cli("--plan", dest).stdout, b"")
            self.assertEqual(cli("--check-view", dest).returncode, 0)
            dest.write_text("user document\n", encoding="utf-8")
            self.assertNotEqual(cli("--check-view", dest).returncode, 0)
            self.assertNotEqual(cli("--apply", dest).returncode, 0)
            self.assertEqual(dest.read_text(), "user document\n")


    def test_controlled_documents_and_registry_octets(self):
        path = ROOT / "stost_views.md"
        expected = path.read_bytes()
        digest = hashlib.sha256(REGISTER.read_bytes()).hexdigest().encode()
        self.assertIn(digest, expected)
        self.assertIn(self.data["binding"]["document_id"].encode(), expected)
        self.assertEqual(cli("--check-view", path).returncode, 0)
        with tempfile.TemporaryDirectory() as tmp:
            changed = Path(tmp) / REGISTER.name
            raw = REGISTER.read_bytes().replace(b"\n", b"\r\n")
            changed.write_bytes(raw)
            self.assertNotEqual(cli("--check-view", path, register=changed).returncode, 0)
            projected = cli("--view", register=changed).stdout
            self.assertEqual(projected.replace(hashlib.sha256(raw).hexdigest().encode(), digest), expected)
        self.data["binding"]["document_id"] = self.data["method"]["id"]
        with self.assertRaisesRegex(st.RegisterError, "distinct"):
            st.validate(self.data)

    def test_reader_follows_question_and_credit(self):
        questions = self.data["questions"]
        links = self.data["links"]
        a, b = (links[k]["decision"] for k in ("E01", "E07"))
        self.assertNotEqual(a, b)
        self.assertEqual(questions[a]["reader"], "objective-author")
        self.assertEqual(questions[b]["reader"], "life-cycle-analyst")
        self.assertEqual(links["P02"]["decision"], links["P03"]["decision"])
        projected = st.validate(self.data)
        decisions = {(n, stage, q) for n in self.data["binding"]["trial"] for stage, q, src in projected[n]}
        self.assertEqual(len(decisions), 15)
        links["E07"]["reader"] = "objective-author"
        with self.assertRaisesRegex(st.RegisterError, "unexpected"):
            st.validate(self.data)

    def test_role_vocabulary(self):
        for section, key, field, invalid in (("links", "S01", "owner", ["Named organisation"]),
                                             ("questions", "coupling", "reader", "Named individual")):
            with self.subTest(field=field):
                d = copy.deepcopy(self.data)
                d[section][key][field] = invalid
                with self.assertRaises(st.RegisterError):
                    st.validate(d)

    def test_scope_and_two_independent_research_findings(self):
        gaps = self.data["gaps"]
        self.assertEqual(set(gaps["G4a"]["nodes"]), {"074", "024-360"})
        self.assertEqual(set(gaps["G4b"]["nodes"]), {"024-700", "020-800", "079"})
        for key in ("G4a", "G4b"):
            self.assertEqual(gaps[key]["sources"], ["faa-rd"])
            self.assertEqual(gaps[key]["state"], "open")
            self.assertFalse(any(key in link["gaps"] for link in self.data["links"].values()))
        self.assertEqual(self.data["links"]["S02"]["gaps"], ["G2"])
        self.assertEqual(gaps["G2"]["type"], "standard-in-development")
        self.assertEqual(gaps["G9"]["state"], "refuted")

    def test_binding_subjects_are_downstream(self):
        self.data["binding"]["nodes"]["028-110-100"] = dict(
            parent="028-110", profiles=["system"], title="Fixture", path="fixture/README.md")
        with self.assertRaisesRegex(st.RegisterError, "node address"):
            st.validate(self.data)
        self.data["binding"]["taxonomy"] = "Another taxonomy (fixture)"
        self.data["binding"]["node_pattern"] += "|[0-9]{3}-[0-9]{3}-[0-9]{3}"
        st.validate(self.data)

    def test_parallel_source_events_and_links(self):
        for event, expected_key in (("do160h-schedule", "P05"), ("igom15-release", "S04"),
                                    ("tax-text-dates", "E03")):
            with self.subTest(event=event):
                replay = cli("--impact", event)
                self.assertEqual(replay.returncode, 0, replay.stderr)
                result = [line.split("\t") for line in replay.stdout.decode().splitlines()]
                self.assertEqual([(fields[3], fields[4]) for fields in result], [(expected_key, "REVIEW")])
        self.assertEqual(self.data["events"]["igom15-release"]["successor"], "ramp15")
        self.data["events"]["igom15-release"]["successor"] = "missing"
        with self.assertRaises(st.RegisterError):
            st.validate(self.data)

    def test_navigation_has_one_reference_card_per_link(self):
        rendered = (ROOT / "stost_views.md").read_text(encoding="utf-8")
        for key, link in self.data["links"].items():
            self.assertIn(f"](#{key.lower()})", rendered)
            self.assertIn(f"[{key} · ", rendered)
            header = "### " + key + "\n"
            self.assertEqual(rendered.count(header), 1)
            card = rendered.split(header, 1)[1].split("\n##", 1)[0]
            for role in link["owner"]:
                self.assertIn(self.data["binding"]["roles"][role], card)
            for field in ("stops_at", "evidence"):
                self.assertIn(link[field], card)

    def test_related_decisions_and_distinct_source_labels(self):
        rendered = (ROOT / "stost_views.md").read_text(encoding="utf-8")
        self.assertIn("[P02 · ISO 14687:2025](#p02)", rendered)
        self.assertIn("[P03 · ASTM D7566-26A](#p03)", rendered)
        self.assertIn("**Related decision** [E06](#e06)", rendered)
        self.assertIn("**Source locator** Deliverables table.", rendered)
        for target in ("E05", "missing"):
            with self.subTest(target=target):
                d = copy.deepcopy(self.data)
                d["links"]["E05"]["related"] = {target:"Fixture"}
                with self.assertRaises(st.RegisterError):
                    st.validate(d)


if __name__ == "__main__":
    unittest.main()
