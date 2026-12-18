"""Read-only checks on the two synthetic X21 installations and in-memory changes."""
import json
import unittest
from xml.etree import ElementTree as ET

from dm_projection import ACT, PCT, CURRENT, X21, project


class Projection(unittest.TestCase):
    def setUp(self):
        self.a, self.b = project("003"), project("004")
        self.name = self.b["filename"]
        self.raw = (CURRENT / self.name).read_bytes()

    def alter(self, old, new, name=None):
        target = name or self.name
        data = (CURRENT / target).read_bytes()
        self.assertIn(old, data)
        result = project("004", {target: data.replace(old, new, 1)})
        self.assertFalse(result["valid"])
        self.assertFalse(result["digest_ok"])
        self.assertIn("BYTES: " + target, result["findings"])
        return result

    def test_exact_drafts(self):
        for result, diff, bracket, receiver, matches in (
                (self.a, "A", "SIM-2150-682", "cooling pack mounting frame", True),
                (self.b, "B", "SIM-2150-597", "cabin floor crossbeam", False)):
            self.assertTrue(result["valid"], result["findings"])
            self.assertEqual(result["dmc"], f"DMC-AMPEL360-{diff}-21-50-0100-00A-040A-A")
            self.assertEqual((result["issue"], result["language"], result["qa"]),
                             ("000-02", "EN-US", "unverified"))
            self.assertEqual(result["bracket"], bracket)
            self.assertEqual(result["receiver"], receiver)
            self.assertIs(result["nha_is_receiver"], matches)
            self.assertEqual(result["sentence"], result["expected_sentence"])
            self.assertEqual(len(result["trace"]), 10)
            self.assertTrue(all(t["origin"] == "file" and t["sha256"] == t["expected_sha256"]
                                for t in result["trace"]))
            json.dumps(result, allow_nan=False)

    def test_wrong_load_receiver_is_detected_separately_from_digest(self):
        result = self.alter(b"to the cabin floor crossbeam.", b"to the NHA.")
        self.assertTrue(result["identity_ok"] and result["applicability_ok"] and result["evidence_ok"])
        self.assertFalse(result["wording_ok"])
        self.assertEqual(result["sentence"], self.a["sentence"])
        self.assertEqual(result["expected_sentence"], self.b["sentence"])
        self.assertEqual(project("004"), self.b)

    def test_wrong_bracket_or_support(self):
        for old, new in ((b"SIM-2150-597", b"SIM-2150-682"), (b"support SUP-L", b"support SUP-I")):
            self.assertFalse(self.alter(old, new)["wording_ok"])

    def test_wrong_serial_and_ambiguous_product(self):
        other = (CURRENT / self.a["filename"]).read_bytes()
        wrong = project("004", {self.name: other})
        self.assertFalse(wrong["identity_ok"] or wrong["applicability_ok"])
        for old, new in ((b'"004"', b'"009"'), (b'"005"', b'"004"')):
            self.assertFalse(self.alter(old, new, PCT)["applicability_ok"])

    def test_act_pct_reference_and_predicate(self):
        self.assertFalse(self.alter(b'id="series"', b'id="other"', ACT)["applicability_ok"])
        self.assertFalse(self.alter(b'infoCode="00P"', b'infoCode="001"', ACT)["identity_ok"])
        self.assertFalse(self.alter(b'infoCode="00W"', b'infoCode="001"', PCT)["identity_ok"])
        self.assertFalse(self.alter(b'andOr="and"', b'andOr="or"')["applicability_ok"])
        self.assertFalse(self.alter(b'Values="CAB-ISO"', b'Values="CAB-STD"')["applicability_ok"])

    def test_prior_issue_and_false_release(self):
        prior = (X21 / "prior" / self.name.replace("000-02", "000-01")).read_bytes()
        self.assertFalse(project("004", {self.name: prior})["identity_ok"])
        for old, new in ((b'countryIsoCode="US"', b'countryIsoCode="GB"'),
                         (b'inWork="02"', b'inWork="00"'), (b"unverified", b"firstVerification")):
            self.assertFalse(self.alter(old, new)["identity_ok"])

    def test_source_revision_and_draft_authority(self):
        for name in ("plm_CUSTOM", "stress_CUSTOM", "catalog_CUSTOM", "disposition_CUSTOM", "stack_L"):
            path = X21 / "sources" / (name + ".json")
            data = json.loads(path.read_bytes())
            data["revision"] = "99"
            result = project("004", {path.name: json.dumps(data).encode()})
            self.assertFalse(result["evidence_ok"])
            self.assertFalse(result["valid"])

    def test_duplicate_assert_and_broken_xml(self):
        root = ET.fromstring(self.raw)
        expr = root.find(".//evaluate")
        expr.append(expr[0])
        for bad in (ET.tostring(root), b"", b"<dmodule>", b"\xff"):
            self.assertFalse(project("004", {self.name: bad})["valid"])

    def test_closed_inputs(self):
        for msn in ("001", "4", 4, None):
            with self.assertRaises(ValueError):
                project(msn)
        for override in ({"../outside": b""}, {ACT: 5}, {self.a["filename"]: self.raw}):
            with self.assertRaises(ValueError):
                project("004", override)


if __name__ == "__main__":
    unittest.main()
