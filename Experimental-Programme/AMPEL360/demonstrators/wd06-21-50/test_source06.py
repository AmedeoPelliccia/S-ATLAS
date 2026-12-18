"""Replay and tamper tests for the WD05 to WD06 fact adapter."""
from hashlib import sha256
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from source06 import WD05, load_verified


# Independent test expectation. Never derive the expected digest from the copy under test.
PIN = "d1e1b2e3ba6be3e2ef4072f2bc6494f58d2923b9e89fe1f537e357fb4cbf6a4a"
EVIDENCE = WD05 / "evidence"


def inventory():
    return {f.relative_to(EVIDENCE): sha256(f.read_bytes()).hexdigest()
            for f in EVIDENCE.rglob("*") if f.is_file()}


class SourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        before = inventory()
        cls.rows = load_verified(PIN)
        if inventory() != before:
            raise AssertionError("Replay changed the source evidence")

    def test_append_order_selection_correction_and_retry(self):
        rows = self.rows
        self.assertEqual([r["seq"] for r in rows], list(range(1, 17)))
        self.assertEqual([r["event"] for r in rows],
                         [f"EVT-2150-{n:03}" for n in (5, 6, 7, 1, 2, 8, 4, 9, 10, 11, 12, 13, 14, 15, 16, 3)])
        self.assertEqual(len({r["cepc"] for r in rows}), 15)
        held, corrected, retry = rows[3], rows[4], rows[-1]
        self.assertEqual((held["receipt_verdict"], corrected["receipt_verdict"]), ("HELD", "ACCEPTED"))
        self.assertEqual(held["bom_interfaces"], ["CAB-STD", "CAB-STD"])
        self.assertEqual(corrected["bom_interfaces"], ["CAB-ISO", "CAB-ISO"])
        self.assertEqual(held["interface"], corrected["interface"])
        self.assertEqual(corrected["corrects"], held["cepc"])
        self.assertTrue(corrected["correction_valid"])
        self.assertTrue(set(held["tcns"]).isdisjoint(corrected["tcns"]))
        for key in ("kamc", "rev"):
            self.assertEqual(held["sources"]["PB0001"][key], corrected["sources"]["PB0001"][key])
        self.assertNotEqual(held["sources"]["PB0001"]["files"], corrected["sources"]["PB0001"]["files"])
        self.assertEqual(retry["retry_of"], corrected["event"])
        self.assertTrue(retry["retry_same"])
        self.assertFalse(retry["duplicate_effect"])
        for key in ("cepc", "tcns", "sources"):
            self.assertEqual(retry[key], corrected[key])
        self.assertNotEqual(retry["receipt_sha256"], corrected["receipt_sha256"])

    def test_disposition_is_bound_to_four_deliveries_and_one_installation(self):
        raw = (EVIDENCE / "disposition/BH0002.json").read_bytes()
        body = json.loads(raw)["body"]
        self.assertEqual(body["signer"], "AUTH-01")
        self.assertEqual(body["compliance_entry"], self.rows[9]["receipt_sha256"])
        scoped = [r for r in self.rows if "BH0002" in r["sources"]]
        self.assertEqual([r["seq"] for r in scoped], [11, 12, 13, 15])
        for r in scoped:
            self.assertEqual(r["disposition_sha256"], sha256(raw).hexdigest())
            self.assertEqual(r["sources"]["BH0002"]["files"]["BH0002.json"], body["record_sha256"])
            self.assertEqual((r["decision"], r["authority_msn"], r["authority_serial"]),
                             ("SIMULATION_ONLY", "004", "BRK-004"))
            self.assertFalse(r["authority_manufacturing"])
            self.assertFalse(r["authority_publication"])
        fal = scoped[-1]
        self.assertEqual((fal["install_msn"], fal["asbuilt_serial"]), ("004", "BRK-004"))
        self.assertEqual((fal["nha"], fal["load_receiver"]), ("ASSY-2150-02", "XBM-5300-02"))
        self.assertFalse(fal["receipt_release"])

    def test_wrong_anchor(self):
        with self.assertRaisesRegex(ValueError, "external anchor mismatch"):
            load_verified("0" * 64)

    def check_altered_copy(self, relative_path, old, new, error):
        """Keep the original sealed evidence intact even if a test fails."""
        before = inventory()
        self.addCleanup(lambda: self.assertEqual(inventory(), before))
        with tempfile.TemporaryDirectory() as tmp:
            snapshot = shutil.copytree(EVIDENCE, Path(tmp) / "evidence")
            item = snapshot / relative_path
            raw = item.read_bytes()
            self.assertEqual(raw.count(old), 1)
            changed = raw.replace(old, new)
            self.assertEqual(len(changed), len(raw))
            self.assertEqual(sum(a != b for a, b in zip(raw, changed)), 1)
            item.write_bytes(changed)
            with self.assertRaisesRegex(ValueError, error):
                load_verified(PIN, root=snapshot)

    def test_step_byte_change_invalidates_dispatch(self):
        self.check_altered_copy("payloads/TCN-AMPEL360-0000000001/TB0001.step",
                                b"SIM-2150-597", b"SIM-2150-598", "signed context")

    def test_signed_receipt_timestamp_change(self):
        self.check_altered_copy("receipts/EVT-2150-001.json", b"2026-12-17T12:04:15Z",
                                b"2026-12-17T12:04:16Z", "invalid signature")

    def test_signed_disposition_cannot_extend_to_another_msn(self):
        self.check_altered_copy("disposition/BH0002.json", b'"msn":"004"',
                                b'"msn":"005"', "invalid signature")


if __name__ == "__main__":
    unittest.main()
