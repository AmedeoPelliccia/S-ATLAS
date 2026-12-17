"""Separate authenticated replay tests from deliberately malformed selector inputs."""
from copy import deepcopy
import json
import re
import unittest
from unittest.mock import patch

import source07 as s


PIN = "d1e1b2e3ba6be3e2ef4072f2bc6494f58d2923b9e89fe1f537e357fb4cbf6a4a"
EVIDENCE = s.WD05 / "evidence"


class SelectorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = s.catalogue()
        cls.rows = s.load_verified(PIN)
        cls.by_id = {i["event"][-3:]:i for i in cls.rows}

    def raw(self, alias, tcn):
        spec = self.catalog["selectors"][alias]
        return (EVIDENCE / "payloads" / f"TCN-AMPEL360-{tcn:010}" / spec["file"]).read_bytes()

    def project(self, name, raw, spec=None):
        spec = spec or self.catalog["selectors"][name]
        return dict(s._extract(raw, spec, self.catalog["namespace"] + spec["source"]))

    def selector_from_specification(self, source):
        directory = s.HERE.parents[3] / "System-of-Systems" / "Technical-Specification"
        doc = next(directory.glob("*WD07.md")).read_text("utf8")
        section = doc.split("#### 6.10.3 ", 1)[1].split("#### 6.10.4 ", 1)[0]
        entries = [s.decode(b.encode("utf8")) for b in re.findall(r"```json\n(.*?)```", section, re.S)]
        entry, = [e for e in entries if e["source"] == source]
        self.assertEqual(entry, self.catalog["selectors"][source])
        self.assertEqual(self.catalog["on_error"], "STOP")
        return entry

    def test_published_csv_selector_and_cardinality(self):
        entry = self.selector_from_specification("PB0001")
        self.assertEqual(self.catalog["contracts"]["CTR-DES-ANA-01@01"]["current"],
                         ["PB0001", "MB0001"])
        raw = self.raw("PB0001", 9)
        facts = self.project("PB0001", raw, entry)
        self.assertEqual(facts, {"bom_interfaces": ["CAB-ISO", "CAB-ISO"], "bom_support": "SUP-L"})
        for key in facts:
            self.assertEqual(facts[key], self.by_id["002"][key])
        for bad in (raw.replace(b",support,", b",bracket,"),
                    raw.replace(b",bracket,", b",support,")):
            self.assertNotEqual(bad, raw)
            with self.assertRaisesRegex(ValueError, "ambiguous CSV selection"):
                self.project("PB0001", bad, entry)

    def test_published_requirement_selector_and_unit(self):
        entry = self.selector_from_specification("DB0001")
        self.assertIn("DB0001", self.catalog["contracts"]["CTR-ANA-VER-01@01"]["current"])
        facts = self.project("DB0001", self.raw("DB0001", 15), entry)
        self.assertEqual(facts["vibration_limit"], {"value": "0.250", "unit": "m/s2"})
        self.assertEqual(facts["allowed_tones_hz"], list(range(45, 76)))
        for key in facts:
            self.assertEqual(facts[key], self.by_id["004"][key])

    def test_baseline_parity(self):
        original = s.historical.load_verified(PIN)
        self.assertEqual(len(self.rows), 16)
        self.assertEqual(len({r["cepc"] for r in self.rows}), 15)
        self.assertEqual(len(self.catalog["contracts"]), 14)
        for old,row in zip(original, self.rows, strict=True):
            self.assertEqual({k:row[k] for k in old}, old)

    def test_verified_qualifiers(self):
        case = self.by_id["004"]
        self.assertIs(case["prediction_measured"], False)
        self.assertIs(case["structure_verified"], False)
        self.assertEqual(case["vibration_limit"], {"value":"0.250","unit":"m/s2"})
        self.assertEqual([v["acceleration"]["value"] for v in case["predictions"]],
                         ["0.388123", "0.157451", "0.201951", "0.046106"])
        self.assertEqual(case["allowed_tones_hz"], list(range(45,76)))
        self.assertEqual(case["prediction_requirement"], case["requirement_ref"])
        self.assertEqual(case["prediction_sensor"], case["required_sensor"])
        self.assertEqual(case["provenance"]["predictions"]["path"], "/observations")
        self.assertEqual(case["provenance"]["predictions"]["sha256"],
                         case["sources"]["DD0001"]["files"]["DD0001.json"])

    def test_previous_plan_binding(self):
        case = self.by_id["015"]
        for key in ("planned_lot", "plan_ref", "planned_serial", "planned_route", "drawing_ref"):
            provenance = case["provenance"][key]
            self.assertEqual(provenance["event"], self.by_id["013"]["event"])
            self.assertEqual(provenance["cepc"], self.by_id["013"]["cepc"])
        self.assertEqual(case["planned_lot"], case["part_lot"])
        self.assertEqual(case["provenance"]["part_lot"]["event"], case["event"])
        self.assertEqual(case["plan_acceptance"], "OPEN")
        self.assertFalse(case["production_ready"])
        self.assertFalse(case["conformity_release"])

    def test_wrong_anchor_prevents_mapping(self):
        with patch.object(s, "_project", side_effect=AssertionError("premature projection")):
            with self.assertRaisesRegex(ValueError, "external anchor mismatch"):
                s.load_verified("0" * 64)

    def test_unpinned_catalogue_refused(self):
        with patch.object(s, "SELECTORS_SHA256", "0" * 64):
            with self.assertRaisesRegex(ValueError, "selector digest"):
                s.catalogue()

    def test_ambiguous_path_and_identity(self):
        raw = self.raw("DB0001", 15)
        for path in ("/sensor/*", "/sensor/..", "sensor", "/missing", "/*"):
            altered = deepcopy(self.catalog["selectors"]["DB0001"])
            altered["fields"]["required_sensor"]["path"] = path
            with self.subTest(path=path), self.assertRaises(ValueError):
                self.project("DB0001", raw, altered)
        with self.assertRaisesRegex(ValueError,"payload revision"):
            self.project("DB0001", raw.replace(b'"rev":"01"', b'"rev":"02"'))
        with self.assertRaisesRegex(ValueError,"duplicate JSON key"):
            self.project("DB0001", b'{"rev":"01",' + raw[1:])

    def test_ambiguous_selection_and_header(self):
        raw = self.raw("PB0001", 3)
        for bad in (raw.replace(b",kind,",b",part,"), raw.replace(b",bracket,", b",support,"),
                    raw.replace(b",support,", b",unmatched,"), raw + raw, raw.replace(b",1,",b",1,1,")):
            self.assertNotEqual(bad, raw)
            with self.assertRaises(ValueError):
                self.project("PB0001", bad)
        raw = self.raw("PB0002", 62)
        with self.assertRaisesRegex(ValueError,"conflicting CSV"):
            self.project("PB0002",raw.replace(b"PACK-01",b"PACK-02",1))

    def test_prediction_heading_width_identity_and_type(self):
        doc = s.decode(self.raw("DD0001",14))
        changes = [
            lambda d:d["fields"].reverse(),
            lambda d:d["fields"].__setitem__(1,"interface"),
            lambda d:d["observations"].pop(),
            lambda d:d["observations"][0].pop(),
            lambda d:d["observations"].__setitem__(1,d["observations"][0]),
            lambda d:d.update(measured=0),
            lambda d:d["observations"][0].__setitem__(1,False),
            lambda d:d["observations"][0].__setitem__(3,"1e-1"),
            lambda d:d["observations"][0].__setitem__(3,0.250),
        ]
        for n,change in enumerate(changes):
            bad = deepcopy(doc)
            change(bad)
            with self.subTest(case=n), self.assertRaises(ValueError):
                self.project("DD0001", json.dumps(bad).encode())

    def test_frequency_membership_and_measurement_dimension(self):
        altered = deepcopy(self.by_id["004"])
        altered["predictions"][0]["tone_hz"] = 44
        check = self.catalog["contracts"]["CTR-ANA-VER-01@01"]["membership"]
        with self.assertRaisesRegex(ValueError,"outside permitted"):
            s.check_membership(check, altered)
        ref = deepcopy(self.catalog["selectors"]["DB0001"])
        ref["fields"]["vibration_limit"]["unit"] = "mm"
        with self.assertRaisesRegex(ValueError, "acceleration unit"):
            self.project("DB0001", self.raw("DB0001",15), ref)

    def test_wrong_contract_prior_and_source_role(self):
        receipt = s.historical.verify05.audit(EVIDENCE, PIN)
        def invalid():
            spec = deepcopy(self.catalog)
            return spec, spec["contracts"]["CTR-PRD-FAL-01@01"]["prior"]
        spec, prior = invalid()
        prior["event"] = "EVT-2150-016"
        with self.assertRaisesRegex(ValueError, "earlier plan"):
            s._project(EVIDENCE, receipt, spec)
        spec, prior = invalid()
        spec["selectors"]["PB0001"]["role"] = "Support drawing"
        with self.assertRaisesRegex(ValueError, "role or revision"):
            s._project(EVIDENCE, receipt, spec)
        spec, prior = invalid()
        del spec["contracts"]["CTR-ANA-VER-01@01"]
        with self.assertRaisesRegex(ValueError, "contract revision"):
            s._project(EVIDENCE, receipt, spec)
        spec, prior = invalid()
        spec["contracts"]["CTR-ANA-VER-01@01"]["current"].append("DB0001")
        with self.assertRaisesRegex(ValueError, "duplicate target"):
            s._project(EVIDENCE, receipt, spec)

    def test_do_not_guess_lot(self):
        raw = self.raw("PLAN_PA0001", 48).replace(b"Synthetic lot ",b"Alternative lot ")
        with self.assertRaisesRegex(ValueError, "prefix"):
            self.project("PLAN_PA0001",raw)


if __name__ == "__main__":
    unittest.main()
