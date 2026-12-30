"""Negative tests on an isolated fresh run. The supplied snapshot is never edited."""
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from create05 import create
from journal05 import (D, J, ZERO, START, authenticate, canon, header, parse, pki, seal)
from verify05 import audit


class ReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.folder = Path(cls.temp.name) / "run"
        cls.run_report = create(cls.folder)
        cls.pin = cls.run_report["anchor"]

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def altered(self, name, mutate, reason=None):
        path = self.folder / name
        original = path.read_bytes()
        try:
            path.write_bytes(mutate(original))
            with self.assertRaisesRegex(ValueError, reason or "."):
                audit(self.folder, self.pin)
        finally:
            path.write_bytes(original)

    def test_population_retry_and_correction(self):
        r = audit(self.folder, self.pin)
        self.assertEqual((r["files"],r["unique_files"],r["inclusion_proofs"],r["consistency_proofs"]),
                         (72,38,31,2))
        receipts = {e["event"][-3:]: e for e in r["receipts"]}
        self.assertEqual(len(receipts),16)
        a,b,c = (receipts[f"{i:03d}"] for i in [1,2,3])
        self.assertEqual([a["verdict"],b["verdict"],c["verdict"]],["HELD","ACCEPTED","ACCEPTED"])
        self.assertNotEqual(a["dispatch_hash"],b["dispatch_hash"])
        self.assertEqual(b["dispatch_hash"],c["dispatch_hash"])
        self.assertNotEqual(b["entry_hash"],c["entry_hash"])
        self.assertEqual(c["retry_of"],b["event"])
        self.assertTrue(all(not e["publication_release"] for e in r["receipts"]))
        self.assertEqual(r["disposition"]["decision"], "SIMULATION_ONLY")

    def test_every_payload_mutated_in_isolation(self):
        files = [p for p in (self.folder/"payloads").rglob("*") if p.is_file()]
        self.assertEqual(len(files),72)
        for file in files:
            with self.subTest(path=file.relative_to(self.folder)):
                self.altered(file, lambda b:b+b" ")

    def test_tampered_previous_hash_and_deleted_tail(self):
        cases = [
            ("UPDATE ssot_dispatch SET prev_hash=? WHERE seq=4", (ZERO,), D),
            ("UPDATE ssot_journal SET prev_hash=? WHERE seq=3", (ZERO,), J),
            ("UPDATE ssot_dispatch SET manifest='{}' WHERE seq=9", (), D),
            ("UPDATE ssot_journal SET seq=100 WHERE seq=3", (), J),
            ("DELETE FROM ssot_journal WHERE seq=16", (), J),
            ("UPDATE ssot_journal SET result='ACCEPTED' WHERE result='HELD'", (), J),
            ("UPDATE cldb_cep SET intake='ACCEPTED' WHERE intake='HELD'", (), "cldb_cep"),
            ("UPDATE ssot_disposition SET sha256=?", (ZERO,), "ssot_disposition"),
            ("UPDATE csdb_intake SET msn='005'", (), "csdb_intake")]
        path = self.folder/"register05.sqlite"
        original = path.read_bytes()
        for statement, values, table in cases:
            with self.subTest(statement=statement):
                db = sqlite3.connect(path)
                try:
                    self.assertEqual(db.execute(statement,values).rowcount,1)
                    db.commit()
                    db.close()
                    with self.assertRaisesRegex(ValueError,table):
                        audit(self.folder,self.pin)
                finally:
                    db.close()
                    path.write_bytes(original)

    def test_receipt_flip_and_replay(self):
        first = "receipts/EVT-2150-001.json"
        later = "receipts/EVT-2150-002.json"
        self.altered(first, lambda b:b.replace(b'"HELD"',b'"ACCEPTED"'), "signature")
        self.altered(later, lambda _: (self.folder/first).read_bytes(), "signed context")

    def test_disposition_scope_change(self):
        self.altered("disposition/BH0002.json", lambda b:b.replace(b'"004"',b'"005"'), "signature")

    def test_untrusted_root_or_policy(self):
        with self.assertRaisesRegex(ValueError, "external anchor mismatch"):
            audit(self.folder, ZERO)
        def reassign(raw):
            trust = parse(raw)
            trust["policy"]["assignments"]["R-ANA"]["purpose"] = "disposition"
            return canon(trust)
        self.altered("trust.json", reassign, "trust substitution")

    def test_binding_and_revocation_are_distinct_from_key_possession(self):
        for revoked, reason in [((), "unauthorised"), (("AUTH",), "revoked")]:
            roster = {"R-ANA":("receipt","ANA"), "AUTH":("disposition","SIMULATION")}
            trust,keys = pki.issue(roster,START,revoked=revoked)
            expected = header(trust,"AUTH","disposition","SIMULATION",1)
            forged = dict(expected, signer="R-ANA") if not revoked else expected
            signed = seal(forged,trust,keys)
            with self.assertRaisesRegex(ValueError, reason):
                authenticate(signed,expected,trust,pki.root_pin(trust))

    def test_proof_corruption(self):
        for key in ["inclusion","consistency"]:
            def flip(raw):
                obj = parse(raw)
                proof = obj[D][key]
                if key=="inclusion":
                    proof = proof[0]
                proof[0] = ZERO
                return canon(obj)
            self.altered("proofs.json",flip,key + " proof")

    def test_rollback_to_genuinely_signed_checkpoint(self):
        self.altered("checkpoints/latest.json",lambda _: (self.folder/"checkpoints/first.json").read_bytes(),
                     "checkpoint rollback")

    def test_canonicalisation(self):
        self.assertEqual(canon({"b":"Å","a":True}), '{"a":true,"b":"Å"}'.encode())
        for raw in [b'{"a":1,"a":2}',b'{"a": 1}',b'{"a":1.0}',b'{"a":9007199254740992}']:
            with self.assertRaises(ValueError):
                parse(raw)


if __name__ == "__main__":
    unittest.main()
