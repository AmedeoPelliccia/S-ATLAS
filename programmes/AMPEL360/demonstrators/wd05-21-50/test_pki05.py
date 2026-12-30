"""Offline tests of the WD05 test trust boundary. Run python -B -m unittest test_pki05."""
import copy
import json
import unittest
from datetime import datetime, timedelta, timezone

from cryptography import x509
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

import pki05 as pki


AT = datetime(2026, 12, 17, 12, tzinfo=timezone.utc)
MESSAGE = b"S-ATLAS/WD05/TEST-RECEIPT\0example"
ROSTER = {"R1": ("receipt", "ANA"), "R2": ("receipt", "PUB"),
          "A1": ("disposition", "BH0002"), "W1": ("checkpoint", "21-50")}


class FixturePKI(unittest.TestCase):
    def setUp(self):
        self.trust, self.keys = pki.issue(ROSTER, AT)
        self.pin = pki.root_pin(self.trust)
        self.sig = pki.sign(self.keys, self.trust, "R1", MESSAGE)

    def check(self, **overrides):
        params = dict(trust=self.trust, trusted_root_hex=self.pin, purpose="receipt",
                      scope="ANA", message=MESSAGE, sig=self.sig, at=AT)
        params.update(overrides)
        return pki.verify(**params)

    def test_roundtrip_and_public_key(self):
        trust = json.loads(json.dumps(self.trust))
        proof = json.loads(json.dumps(self.sig))
        self.assertEqual(self.check(trust=trust, sig=proof), "R1")
        # Also validate detached bytes outside the profile wrapper.
        leaf = x509.load_der_x509_certificate(pki._bytes(trust["leaves"]["R1"]))
        leaf.public_key().verify(pki._bytes(proof["signature"]), MESSAGE)
        self.assertEqual(set(self.keys), set(ROSTER))
        self.assertEqual(len({entry["name"] for entry in trust["policy"]["assignments"].values()}),
                         len(ROSTER))

    def test_wrong_payload_and_corrupt_signature(self):
        with self.assertRaisesRegex(ValueError, "invalid signature"):
            self.check(message=MESSAGE + b"\n")
        with self.assertRaisesRegex(ValueError, "invalid signature"):
            self.check(sig=dict(self.sig, signature=pki._b64(bytes(64))))

    def test_purpose_and_destination(self):
        with self.assertRaisesRegex(ValueError, "unauthorised"):
            self.check(purpose="disposition", scope="BH0002")
        with self.assertRaisesRegex(ValueError, "unauthorised"):
            self.check(scope="PUB")
        with self.assertRaisesRegex(ValueError, "unauthorised"):
            self.check(purpose="checkpoint", scope="21-50")

    def test_valid_receiver_cannot_issue_disposition(self):
        msg = b"S-ATLAS/WD05/TEST-DISPOSITION\0example"
        for signer in ("R1", "A1"):
            proof = pki.sign(self.keys, self.trust, signer, msg)
            args = dict(purpose="disposition", scope="BH0002", message=msg, sig=proof)
            if signer == "A1":
                self.assertEqual(self.check(**args), signer)
            else:
                with self.assertRaisesRegex(ValueError, "unauthorised"):
                    self.check(**args)

    def test_root_substitution_even_with_a_valid_new_chain(self):
        replacement, keys = pki.issue(ROSTER, AT)
        proof = pki.sign(keys, replacement, "R1", MESSAGE)
        with self.assertRaisesRegex(ValueError, "untrusted root"):
            self.check(trust=replacement, sig=proof)

    def test_rewritten_grant_or_status(self):
        other = copy.deepcopy(self.trust)
        other["policy"]["assignments"]["R1"]["scope"] = "PUB"
        with self.assertRaisesRegex(ValueError, "invalid signature"):
            self.check(trust=other, scope="PUB")
        self.trust["policy"]["next_update"] = "2126-12-17T12:00:00Z"
        with self.assertRaisesRegex(ValueError, "invalid signature"):
            self.check()

    def test_validly_signed_revocation_and_attempted_erasure(self):
        trust, keys = pki.issue(ROSTER, AT, revoked=["R1"])
        proof = pki.sign(keys, trust, "R1", MESSAGE)
        params = dict(trust=trust, trusted_root_hex=pki.root_pin(trust), sig=proof)
        with self.assertRaisesRegex(ValueError, "revoked signer"):
            self.check(**params)
        trust["policy"]["revoked"] = []
        with self.assertRaisesRegex(ValueError, "invalid signature"):
            self.check(**params)

    def test_freshness_bounds(self):
        self.assertEqual(self.check(at=AT - timedelta(minutes=5)), "R1")
        for delta in [timedelta(minutes=-6), timedelta(days=1)]:
            with self.assertRaisesRegex(ValueError, "stale"):
                self.check(at=AT + delta)
        with self.assertRaisesRegex(ValueError, "certificate validity"):
            self.check(at=AT + timedelta(days=366))
        with self.assertRaisesRegex(ValueError, "UTC"):
            self.check(at=AT.replace(tzinfo=None))

    def test_leaf_substitution(self):
        self.trust["leaves"]["R1"] = self.trust["leaves"]["R2"]
        with self.assertRaisesRegex(ValueError, "fingerprint"):
            self.check()

    def test_invalid_key_binding(self):
        with self.assertRaisesRegex(ValueError, "wrong key"):
            pki.sign(dict(self.keys, R1=self.keys["A1"]), self.trust, "R1", MESSAGE)
        with self.assertRaisesRegex(ValueError, "fingerprint"):
            self.check(sig=dict(self.sig, fingerprint="0" * 64))

    def test_malformed_envelopes(self):
        for proof in (None, {}, dict(self.sig, extra=True), dict(self.sig, signature="..."),
                      dict(self.sig, signer="unknown")):
            with self.assertRaises(ValueError):
                self.check(sig=proof)

    def test_certificate_expiry_and_issuer(self):
        root = pki._cert(self.trust["root"])
        leaf = pki._cert(self.trust["leaves"]["R1"])
        with self.assertRaisesRegex(ValueError, "certificate validity"):
            pki._check_cert(leaf, root, leaf.subject, AT + timedelta(days=31), False)
        other, _ = pki.issue(ROSTER, AT)
        with self.assertRaises(pki.InvalidSignature):
            pki._check_cert(leaf, pki._cert(other["root"]), leaf.subject, AT, False)

    def test_forbidden_ca_and_unknown_critical_extension(self):
        root_key = Ed25519PrivateKey.generate()
        root = pki._certificate(root_key, root_key, pki._subject(pki.ROOT_NAME), AT, True)
        with self.assertRaisesRegex(ValueError, "extension or usage"):
            pki._check_cert(root, root, root.subject, AT, False)
        leaf_key = Ed25519PrivateKey.generate()
        subject = pki._subject("Test person", "R1")
        builder = (x509.CertificateBuilder().subject_name(subject).issuer_name(root.subject)
                   .public_key(leaf_key.public_key()).serial_number(7654)
                   .not_valid_before(AT - timedelta(minutes=5))
                   .not_valid_after(AT + timedelta(days=1)))
        for ext, critical in pki._extensions(leaf_key.public_key(), root_key.public_key(), False):
            builder = builder.add_extension(ext, critical)
        extra = x509.UnrecognizedExtension(x509.ObjectIdentifier("2.25.12345"), b"\x05\x00")
        leaf = builder.add_extension(extra, True).sign(root_key, algorithm=None)
        with self.assertRaisesRegex(ValueError, "extension or usage"):
            pki._check_cert(leaf, root, subject, AT, False)


if __name__ == "__main__":
    unittest.main()
