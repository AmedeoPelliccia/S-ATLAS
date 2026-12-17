"""Independent regression assertions for both receipt and engineering decisions."""
import csv
from copy import deepcopy
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import re
import tempfile
import unittest

import replay07 as run
from impact07 import compare
from test_source07 import PIN


class Replay(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = run.build(PIN)
        cls.all = sum((cls.report[k] for k in ("records","scenarios","engineering")), [])
        cls.lookup = {r["id"]:r for r in cls.all}
        cls.p = run.Profile((run.HERE/"lbrex.json").read_bytes(), run.POLICY)
        cls.previous = run.parse((run.WD06/"report06.json").read_bytes())
        cls.routes = run.pinned("contracts.json", run.ROUTES)

    def test_all_original_findings_preserved(self):
        for old in self.previous["records"] + self.previous["scenarios"]:
            new = self.lookup[old["id"]]
            for k in ("event","seq","receipt_sha256","historical","result","findings","tcns"):
                self.assertEqual(new[k], old[k], (old["id"],k))
            self.assertFalse(new["release"])

    def test_differential_missing_authority(self):
        path = run.WD06.parents[3]/"System-of-Systems"/"Lifecycle-Business-Rules"/"plcs2.py"
        spec = spec_from_file_location("legacy_engine", path)
        old = module_from_spec(spec)
        spec.loader.exec_module(old)
        prior = old.Profile((run.WD06/"lbrex.json").read_bytes(), self.previous["policy_sha256"])
        absent = self.lookup["CF-23"]["facts"]
        self.assertNotIn("authority_msn",absent)
        gates = ["LIMITS","INTAKE"]
        self.assertEqual(prior.evaluate(gates,absent)[0],"BLOCK")
        self.assertEqual(self.p.evaluate(gates,absent)[0],"HOLD")
        for code in ("23","24","28","33","34"):
            row = self.lookup["CF-"+code]
            self.assertEqual(row["result"],"HOLD")
            for c in row["checks"]:
                if c["state"]!="PASS":
                    self.assertTrue(c["missing"] and c["unassessed"])
                    self.assertFalse(c["failed"])
                    self.assertTrue(c["reason"].startswith("Missing evidence"))

    def test_mixed_and_invalid(self):
        for code in ("25","35"):
            row = self.lookup["CF-"+code]
            self.assertEqual(row["result"],"BLOCK")
            self.assertTrue(any(c["missing"] and c["unassessed"] and c["failed"] for c in row["checks"]))
        finding = next(c for c in self.lookup["CF-36"]["checks"] if c["id"]=="LB-008")
        self.assertTrue(finding["invalid"])
        self.assertFalse(finding["failed"] or finding["missing"])
        self.assertEqual(finding["state"],"HOLD")

    def test_exercised_routes(self):
        rows = self.report["records"]
        self.assertEqual([len({r[k] for r in rows}) for k in ("contract","cepc","event")],[14,15,16])
        self.assertEqual({r["event"][-3:] for r in rows if r["gate"]=="BASE"},
                         {"005","006","007","008","009","010"})
        self.assertEqual({r["id"] for r in rows if r["result"]=="HOLD"},{"EVT-2150-001"})
        for key in ["004","015"]:
            self.assertEqual(self.lookup["EVT-2150-"+key]["result"],"PASS")
        for number in [26,27,28,29,30,31,32,33,38]:
            self.assertNotEqual(self.lookup["CF-"+str(number)]["result"],"PASS")

    def test_positive_receipt_retains_adverse_candidate(self):
        rec = self.lookup["EVT-2150-004"]
        self.assertEqual(rec["historical"],"ACCEPTED")
        self.assertTrue(all("screen" not in p for p in rec["facts"]["predictions"]))
        adverse = self.lookup["RMS-CAB-STD-597"]
        self.assertEqual(adverse["receipt_sha256"],rec["receipt_sha256"])
        self.assertEqual(adverse["assessment"],"OUTSIDE")
        self.assertEqual(adverse["checks"][0]["quantities"][0]["margin"],"-0.138123")
        self.assertEqual(self.lookup["RMS-CAB-ISO-597"]["checks"][0]["quantities"][0]["margin"],"0.048049")
        self.assertTrue(all("screen" not in r["facts"] and "expected" not in r["facts"]
                            for r in self.report["engineering"]))

    def test_legacy_static_quantity_evidence(self):
        for code,delta in zip(["A-597","A-682","C-597","C-682"],
                              ["0.0012576403732335","0.0167808757687357","-0.0810537135707817","-0.063201992865954"]):
            r=self.lookup["STATIC-"+code]
            self.assertEqual(r["checks"][0]["quantities"][0]["margin"],delta)
            self.assertEqual(r["historical"],"N/A")
            self.assertIsNone(r["receipt_sha256"])
            self.assertTrue(r["facts"]["row_sha256"])

    def test_withheld_context_despite_numerical_pass(self):
        controls = [r for r in self.report["engineering"] if r["gate"]=="BAND_TEST"]
        self.assertEqual([r["assessment"] for r in controls],
             ["WITHIN","WITHIN","OUTSIDE","OUTSIDE","UNASSESSED","UNASSESSED","UNASSESSED","WITHIN"])
        self.assertEqual(controls[6]["result"],"HOLD")
        self.assertEqual(controls[6]["checks"][0]["quantities"][0]["state"],"WITHIN")
        self.assertTrue(controls[4]["checks"][0]["invalid"])

    def test_no_hidden_waiver(self):
        orig = deepcopy(self.lookup["EVT-2150-016"]["facts"])
        orig["receipt_verdict"]="ACCEPTED"
        bad=run.pinned("vectors.json",run.VECTORS)[12]
        with self.assertRaisesRegex(ValueError,"mandatory scenario"):
            run.record(self.p,self.routes,"test",orig,dict(bad,extra=[]))
        with self.assertRaisesRegex(ValueError,"re-route"):
            run.record(self.p,self.routes,"test",orig,dict(bad,remove=["contract"]))
        with self.assertRaises(ValueError):
            run.select(dict(orig,contract_revision="02"),self.routes)

    def test_specimen_and_decisions(self):
        doc=next((run.CORE.parent/"Technical-Specification").glob("*WD07.md")).read_text("utf8")
        blocks= re.findall(r'~~~json\n(.*?)~~~',doc.replace(chr(96)*3,"~~~"),re.S)
        example = next(b for b in blocks if "EXAMPLE-LOAD-PATH" in b).encode("utf8")
        p = run.Profile(example,run.sha(example))
        self.assertEqual(p.evaluate(["CLAIM"],dict(claim_receiver="X",load_receiver="X",stress_record="S"))[0],"PASS")
        self.assertEqual(p.evaluate(["CLAIM"],dict(claim_receiver="Y",load_receiver="X",stress_record="S"))[0],"HOLD")
        with next(run.CORE.glob("*WD07.csv")).open(encoding="utf-8-sig",newline="") as stream:
            rows=list(csv.DictReader(stream))
        self.assertEqual([r["id"] for r in rows],[f"SAT-DP-{i:03d}" for i in range(1,35)])
        for row in rows:
            self.assertEqual(row["decision_status"],"OPEN")
            self.assertIn(row["question"]+" | "+row["minimum_evidence"]+" |",doc)
        for rule in self.p.rules.values():
            self.assertLessEqual(set(rule["decisions"]),{r["id"] for r in rows})

    def test_specification_quantity_fragments(self):
        doc = next((run.CORE.parent/"Technical-Specification").glob("*WD07.md")).read_text("utf8")
        blocks = [run.parse(b.encode("utf8")) for b in re.findall(r"```json\n(.*?)```", doc, re.S)]
        example, = [b for b in blocks if isinstance(b, dict) and b.get("id") == "EXAMPLE-LOAD-PATH"]
        checks, = [b for b in blocks if isinstance(b, list)]
        # A separate synthetic profile executes the exact five fragments from Section 6.10.2.
        example["id"] = "EXAMPLE-QUANTITIES"
        rule = example["rules"][0]
        rule.update(title="Reference arithmetic", check=checks, on_missing="BLOCK",
                    reason="Threshold exceeded.")
        raw = run.canonical(example)
        profile = run.Profile(raw, run.sha(raw))
        def q(number, unit="mm"):
            return {"value": number, "unit": unit}
        facts = dict(deflection=q("0.550"), acceleration=q("0.250", "m/s2"),
                     vibration_limit=self.lookup["EVT-2150-004"]["facts"]["vibration_limit"],
                     thickness=q("0.600"), minimum_thickness=q("0.500"),
                     relative_humidity=q("50.0", "%RH"), rh_min=q("40.0", "%RH"),
                     rh_max=q("60.0", "%RH"))
        status, rows = profile.evaluate(["CLAIM"], facts)
        self.assertEqual(status, "PASS")
        self.assertEqual([q["margin"] for q in rows[0]["quantities"]],
                         ["0.000", "0.000", "0.100", "10.0", "10.0"])
        for limit in [None, q("60.0", "mm"), q("39.0", "%RH")]:
            with self.subTest(limit=limit):
                status, rows = profile.evaluate(["CLAIM"], dict(facts, rh_max=limit))
                self.assertEqual(status, "BLOCK")
                self.assertEqual(rows[0]["failed"], [])
                self.assertEqual(len(rows[0]["unassessed"]), 2)
                self.assertEqual(len(rows[0]["quantities"]), 3)
                self.assertTrue(rows[0]["missing" if limit is None else "invalid"])

    def test_coverage_and_no_release(self):
        self.assertEqual(len(self.lookup),70)
        self.assertFalse(any(x["release"] for x in self.all))
        self.assertEqual(sum(len(x["checks"]) for x in self.all),335)
        self.assertEqual({rule for i in self.all for rule in i["findings"]},set(self.p.rules))
        passed={c["id"] for r in self.all for c in r["checks"] if c["state"]=="PASS"}
        self.assertEqual(set(self.p.rules)-passed, {"LB-014","LB-016"})

    def test_report_and_impact_reproduction(self):
        self.assertEqual(run.canonical(compare(self.report))+b"\n",(run.HERE/"impact07.json").read_bytes())
        for name,raw in run.render_files(self.report).items():
            self.assertEqual(run.sha(raw),run.sha((run.HERE/name).read_bytes()))
        obj=deepcopy(self.report)
        stored=obj.pop("report_sha256")
        self.assertEqual(run.digest(obj),stored)
        for row in self.all:
            copy=dict(row)
            expected=copy.pop("evidence_sha256")
            self.assertEqual(run.digest(copy),expected)
            self.assertNotEqual(run.digest(dict(copy,release=True)),expected)


if __name__ == "__main__":
    unittest.main()
