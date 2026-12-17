"""Independent expected results and failure modes for Part 5, using only local files."""
from copy import deepcopy
import csv
import json
import re
import unittest

import replay06 as run
from plcs2 import Profile, Invalid, canonical, digest, parse, sha, test as predicate
from test_source06 import PIN


def compile_test(obj):
    raw = canonical(obj)
    return Profile(raw, sha(raw))


class Interpreter(unittest.TestCase):
    def setUp(self):
        self.raw = (run.HERE / "lbrex.json").read_bytes()
        self.spec = parse(self.raw)

    def test_strict_types(self):
        self.assertFalse(predicate(["eq", "a", 1], {"a": True}))
        self.assertFalse(predicate(["same", "a", "b"], {"a": "004", "b": 4}))
        self.assertFalse(predicate(["same", "a", "b"], {}))
        self.assertFalse(predicate(["present", "a"], {"a": " \t"}))
        self.assertFalse(predicate(["unique", "a"], {"a": ["x", "x"]}))
        self.assertFalse(predicate(["all_same", "a", "b"], {"a": [], "b": "A"}))

    def test_reject_ambiguous_documents(self):
        for raw in [b'{"id":1,"id":2}', b'{"a":1.0}', b'{"a":NaN}']:
            with self.assertRaises(Invalid):
                parse(raw)

    def test_profile_bytes(self):
        with self.assertRaisesRegex(Invalid, "hash mismatch"):
            Profile(self.raw+b"\n", run.POLICY)

    def test_reject_malformed_profiles(self):
        changes = [
            lambda p: p.update(mode="LIVE"),
            lambda p: p["rules"][0].update(state="ACTIVATED"),
            lambda p: p["rules"][0].update(check=[["eval", "a", 1]]),
            lambda p: p["rules"][0].update(check=[]),
            lambda p: p["rules"][0].update(on_false="PASS"),
            lambda p: p["rules"].append(p["rules"][0]),
            lambda p: p["gates"].update(INVALID=[]),
            lambda p: p["gates"].pop("AI"),
            lambda p: p["gates"]["BASE"].append("LB-999"),
            lambda p: p["rules"][1]["check"].append(["eq", "receipt_release", True]),
        ]
        for n, change in enumerate(changes):
            with self.subTest(case=n):
                obj = deepcopy(self.spec)
                change(obj)
                with self.assertRaises(Invalid):
                    compile_test(obj)

    def test_no_vacuous_pass(self):
        profile = compile_test(self.spec)
        for g in [[], ["UNKNOWN"], ["BASE", "BASE"]]:
            with self.assertRaises(Invalid):
                profile.evaluate(g, {})
        result, rows = profile.evaluate(["BASE"], {})
        self.assertEqual(result, "BLOCK")
        self.assertEqual([x["state"] for x in rows], ["HOLD", "BLOCK"])

    def test_layer_intersection_and_conflict(self):
        self.spec["gates"]["ALSO"] = ["LB-001"]
        profile = compile_test(self.spec)
        self.assertEqual(profile.evaluate(["BASE", "ALSO"], {}),
                         profile.evaluate(["ALSO", "BASE"], {}))
        self.assertEqual(len(profile.evaluate(["BASE", "ALSO"], {})[1]), 2)
        self.spec["rules"][2]["check"].append(["eq", "receipt_release", True])
        with self.assertRaises(Invalid):
            compile_test(self.spec).evaluate(["BASE", "CORRECTION"], {})

    def test_specimen_in_specification(self):
        md = (run.CORE.parent / "Technical-Specification" /
              "S-ATLAS_Technical_Specification_WD06.md").read_text("utf8")
        block = next(b for b in re.findall(r'~~~json\n(.*?)~~~', md.replace(chr(96)*3, "~~~"), re.S)
                     if "EXAMPLE-LOAD-PATH" in b)
        p = compile_test(json.loads(block))
        for receiver, claim, stress, outcome in [
            ("B", "B", "S1", "PASS"), ("B", "A", "S1", "HOLD"),
            ("B", "B", None, "HOLD"), ("A", "A", "S2", "PASS")]:
            result, _ = p.evaluate(["CLAIM"], dict(load_receiver=receiver,
                                   claim_receiver=claim, stress_record=stress, nha="A"))
            self.assertEqual(result, outcome)


class Replay(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = run.build(PIN)
        cls.all = cls.report["records"] + cls.report["scenarios"]
        cls.by_id = {i["id"]: i for i in cls.all}
        cls.p = Profile((run.HERE/"lbrex.json").read_bytes(), run.POLICY)
        cls.routes = run.pinned("contracts.json", run.ROUTES)

    def test_correction_and_retry(self):
        a,b,c = [self.by_id["EVT-2150-00"+d] for d in "123"]
        self.assertEqual([v["seq"] for v in (a,b,c)], [4,5,16])
        self.assertEqual([v["result"] for v in (a,b,c)], ["HOLD","PASS","PASS"])
        self.assertEqual(a["findings"], ["LB-006"])
        self.assertTrue(set(a["tcns"]).isdisjoint(b["tcns"]))
        self.assertEqual(b["tcns"], c["tcns"])
        self.assertEqual(a["facts"]["sources"]["TB0001"]["files"],
                         b["facts"]["sources"]["TB0001"]["files"])
        self.assertNotEqual(a["facts"]["sources"]["PB0001"]["files"],
                            b["facts"]["sources"]["PB0001"]["files"])

    def test_semantics_and_authority(self):
        self.assertEqual([v["result"] for v in self.report["scenarios"]],
                         "PASS HOLD PASS HOLD BLOCK BLOCK BLOCK HOLD BLOCK HOLD BLOCK BLOCK PASS BLOCK BLOCK HOLD HOLD BLOCK HOLD HOLD BLOCK BLOCK".split())
        self.assertEqual(self.by_id["CF-14"]["findings"], ["LB-012", "LB-015"])
        self.assertEqual(self.by_id["CF-21"]["findings"], ["LB-010"])
        self.assertEqual(self.by_id["CF-22"]["findings"], ["LB-004"])
        self.assertFalse(any(row["release"] for row in self.all))
        self.assertEqual(self.by_id["EVT-2150-016"]["facts"]["substantiation"], "OPEN")

    def test_rule_coverage(self):
        self.assertEqual(len(self.all),38)
        self.assertEqual(sum(len(x["checks"]) for x in self.all),211)
        self.assertEqual({rule for i in self.all for rule in i["findings"]},set(self.p.rules))
        passed={c["id"] for r in self.all for c in r["checks"] if c["state"]=="PASS"}
        self.assertEqual(set(self.p.rules)-passed, {"LB-014","LB-016"})
        self.assertFalse(any("receipt_verdict" in x["facts"] for x in self.all))

    def test_recompute_hashes(self):
        raw = deepcopy(self.report)
        stored = raw.pop("report_sha256")
        self.assertEqual(digest(raw),stored)
        for row in raw["records"]+raw["scenarios"]:
            expected = row.pop("evidence_sha256")
            self.assertEqual(expected, digest(row))
            row["release"] = True
            self.assertNotEqual(expected, digest(row))

    def test_no_route_or_gate_bypass(self):
        original = deepcopy(self.by_id["EVT-2150-016"]["facts"])
        original["receipt_verdict"]="ACCEPTED"
        for field in ("purpose","scope","contract_revision","contract","src","dst"):
            with self.assertRaises(Invalid):
                run.select({**original,field:"OTHER"}, self.routes)
        for v in run.pinned("vectors.json",run.VECTORS):
            if v["event"] == original["event"] and v["extra"]:
                v["extra"]=[]
                with self.assertRaisesRegex(Invalid,"mandatory scenario"):
                    run.record(self.p,self.routes,"test",original,v)

    def test_ages_dependencies(self):
        proposal = self.report["ages"]
        self.assertEqual(proposal["updates"], [])
        self.assertEqual([r["event"][-3:] for r in proposal["candidates"]],
                         ["001","002","012","014","003"])
        self.assertEqual(len({r["tcn"] for r in proposal["candidates"]}),4)
        self.assertEqual(run.reactivation(self.report["records"],"MISSING")["candidates"],[])

    def test_decision_register_matches_spec(self):
        with (run.CORE/"S-ATLAS_Lifecycle_Decision_Points_WD06.csv").open(
                encoding="utf-8-sig",newline="") as fp:
            rows = list(csv.DictReader(fp))
        md = (run.CORE.parent/"Technical-Specification"/
              "S-ATLAS_Technical_Specification_WD06.md").read_text("utf8")
        self.assertEqual([r["id"] for r in rows], [f"SAT-DP-{i:03d}" for i in range(1,35)])
        for row in rows:
            self.assertEqual(row["decision_status"],"OPEN")
            self.assertIn(row["question"]+" | "+row["minimum_evidence"]+" |",md)
        for rule in self.p.rules.values():
            self.assertLessEqual(set(rule["decisions"]), {r["id"] for r in rows})

    def test_output_reproduction(self):
        for name, payload in run.render_files(self.report).items():
            self.assertEqual(sha((run.HERE/name).read_bytes()),sha(payload))

    def test_candidate_rule_preserves_every_original(self):
        from impact06 import compare
        before = digest(self.report)
        impact = compare(self.report)
        self.assertEqual(before, digest(self.report))
        self.assertEqual(impact["summary"]["changed_packages"], 3)
        self.assertEqual(impact["summary"]["unchanged_outside_selection"], 11)
        self.assertEqual([x["event"][-3:] for x in impact["comparison"] if x["changed"]],
                         ["002", "012", "014", "003"])
        self.assertEqual(canonical(impact)+b"\n", (run.HERE/"impact06.json").read_bytes())


if __name__ == "__main__":
    unittest.main()
