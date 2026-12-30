"""S-ATLAS WD05. Small, offline X.509 profile for a synthetic replay.

The verifier needs an independent root fingerprint and an explicit evaluation
time. It accepts a single direct issuer and a signed, short-lived test policy.
It does not implement a general PKIX path builder, OCSP, a CRL or trusted time.
"""
import base64
import hashlib
import json
import re
from datetime import datetime, timedelta, timezone

from cryptography import x509
from cryptography.exceptions import InvalidSignature, UnsupportedAlgorithm
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from cryptography.hazmat.primitives.serialization import Encoding
from cryptography.x509.oid import NameOID, SignatureAlgorithmOID


PROFILE = "S-ATLAS-WD05-TEST-1"
# UUID-derived OID reserved here for this example's document signatures.
DOCUMENT_EKU = x509.ObjectIdentifier("2.25.321099710671713921952973647456864295487")
ROOT_NAME = "S-ATLAS WD05 Test Root"
WINDOW = timedelta(hours=24, minutes=5)


def _require(ok, reason):
    if not ok:
        raise ValueError(reason)


def _fields(obj, names):
    _require(isinstance(obj, dict) and set(obj) == set(names.split()), "PKI fields")


def _utc(at):
    _require(isinstance(at, datetime) and at.utcoffset() == timedelta(0), "UTC time required")
    return at.astimezone(timezone.utc)


def _stamp(at):
    return at.strftime("%Y-%m-%dT%H:%M:%SZ")


def _time(stamp):
    value = datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    _require(_stamp(value) == stamp, "PKI time encoding")
    return value


def _b64(data):
    return base64.b64encode(data).decode("ascii")


def _bytes(text):
    raw = base64.b64decode(text, validate=True)
    _require(_b64(raw) == text, "PKI base64 encoding")
    return raw


def _cert(text):
    raw = _bytes(text)
    cert = x509.load_der_x509_certificate(raw)
    _require(cert.public_bytes(Encoding.DER) == raw, "certificate encoding")
    return cert


def _fp(cert):
    return cert.fingerprint(hashes.SHA256()).hex()


def root_pin(trust):
    """Derive a pin at issuance. Compare against an independently retained pin at audit."""
    return _fp(_cert(trust["root"]))


def _policy_bytes(policy):
    data = json.dumps(policy, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return b"S-ATLAS/WD05/PKI-POLICY\0" + data.encode("utf-8")


def _subject(name, signer=None):
    attributes = [x509.NameAttribute(NameOID.ORGANIZATION_NAME, "S-ATLAS TEST ONLY"),
                  x509.NameAttribute(NameOID.COMMON_NAME, name)]
    if signer is not None:
        attributes.append(x509.NameAttribute(NameOID.USER_ID, signer))
    return x509.Name(attributes)


def _key_id(key):
    return hashlib.sha256(key.public_bytes_raw()).digest()


def _extensions(public, issuer, ca):
    # Exact allow-list shared by issuer and verifier, including criticality.
    yield x509.BasicConstraints(ca=ca, path_length=0 if ca else None), True
    yield x509.KeyUsage(digital_signature=True, content_commitment=False, key_encipherment=False,
                        data_encipherment=False, key_agreement=False, key_cert_sign=ca,
                        crl_sign=False, encipher_only=False, decipher_only=False), True
    yield x509.SubjectKeyIdentifier(_key_id(public)), False
    yield x509.AuthorityKeyIdentifier(_key_id(issuer), None, None), False
    if not ca:
        yield x509.ExtendedKeyUsage([DOCUMENT_EKU]), True


def _certificate(key, authority, name, at, ca):
    builder = (x509.CertificateBuilder().subject_name(name).issuer_name(_subject(ROOT_NAME))
               .serial_number(x509.random_serial_number()).public_key(key.public_key())
               .not_valid_before(at - timedelta(days=1))
               .not_valid_after(at + timedelta(days=365 if ca else 30)))
    for extension, critical in _extensions(key.public_key(), authority.public_key(), ca):
        builder = builder.add_extension(extension, critical)
    return builder.sign(authority, algorithm=None)


def _identity(index):
    given = "Lina Teo Sara Noel Mina Erik Ada Bruno Ria Paolo Nora Ivo".split()
    family = "Aster Vega Marin Leoni".split()
    return f"{given[index % len(given)]} {family[(index // len(given)) % len(family)]} (test {index + 1:02d})"


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def issue(permissions, at, *, revoked=()):
    """Issue a fresh test hierarchy. Optional revoked signer IDs exercise a negative test."""
    at = _utc(at).replace(microsecond=0)
    revoked = set(revoked)
    _require(permissions and revoked <= set(permissions), "invalid roster")
    root_key = Ed25519PrivateKey.generate()
    root = _certificate(root_key, root_key, _subject(ROOT_NAME), at, True)
    keys, leaves, assignments = {}, {}, {}
    for index, signer in enumerate(sorted(permissions)):
        purpose, scope = permissions[signer]
        _require(_text(signer) and signer.isascii() and signer.isprintable(), "invalid signer ID")
        _require(_text(purpose) and _text(scope), "invalid grant")
        name = _identity(index)
        key = Ed25519PrivateKey.generate()
        cert = _certificate(key, root_key, _subject(name, signer), at, False)
        keys[signer] = key
        leaves[signer] = _b64(cert.public_bytes(Encoding.DER))
        assignments[signer] = dict(name=name, fingerprint=_fp(cert), purpose=purpose, scope=scope)
    policy = dict(profile=PROFILE, issued_at=_stamp(at - timedelta(minutes=5)),
                  next_update=_stamp(at + timedelta(days=1)), assignments=assignments,
                  revoked=sorted({assignments[s]["fingerprint"] for s in revoked}))
    trust = dict(root=_b64(root.public_bytes(Encoding.DER)), leaves=leaves, policy=policy,
                 policy_signature=_b64(root_key.sign(_policy_bytes(policy))))
    # The root key is never returned. Leaf private objects stay in the issuer process.
    return trust, keys


def sign(keys, trust, signer, message):
    """Sign the caller's exact bytes. The caller supplies the document context."""
    cert = _cert(trust["leaves"][signer])
    key = keys[signer]
    _require(isinstance(message, bytes), "bytes required")
    _require(key.public_key().public_bytes_raw() == cert.public_key().public_bytes_raw(), "wrong key")
    return dict(signer=signer, fingerprint=_fp(cert), signature=_b64(key.sign(message)))


def _check_cert(cert, parent, subject, at, ca):
    _require(cert.version == x509.Version.v3 and cert.subject == subject, "certificate identity")
    _require(cert.not_valid_before_utc <= at <= cert.not_valid_after_utc, "certificate validity")
    _require(isinstance(cert.public_key(), Ed25519PublicKey)
             and cert.signature_algorithm_oid == SignatureAlgorithmOID.ED25519, "certificate algorithm")
    cert.verify_directly_issued_by(parent)
    expected = {e.oid: (e, critical) for e, critical in _extensions(cert.public_key(), parent.public_key(), ca)}
    actual = {e.oid: (e.value, e.critical) for e in cert.extensions}
    _require(actual == expected, "certificate extension or usage")


def _verify(trust, trusted_root_hex, purpose, scope, message, sig, at):
    at = _utc(at)
    _fields(trust, "root leaves policy policy_signature")
    _fields(sig, "signer fingerprint signature")
    _require(isinstance(message, bytes), "bytes required")
    root = _cert(trust["root"])
    _require(_fp(root) == trusted_root_hex, "untrusted root")
    _check_cert(root, root, _subject(ROOT_NAME), at, True)
    policy = trust["policy"]
    _fields(policy, "profile issued_at next_update assignments revoked")
    root.public_key().verify(_bytes(trust["policy_signature"]), _policy_bytes(policy))
    _require(policy["profile"] == PROFILE, "unrecognised PKI profile")
    start, end = _time(policy["issued_at"]), _time(policy["next_update"])
    _require(start <= at < end and end - start <= WINDOW, "policy or revocation status stale")
    _require(isinstance(policy["revoked"], list) and all(
        re.fullmatch("[0-9a-f]{64}", fp) for fp in policy["revoked"]), "invalid revocation list")
    signer = sig["signer"]
    _require(_text(signer) and signer.isascii() and signer.isprintable(), "invalid signer")
    _require(set(trust["leaves"]) == set(policy["assignments"]), "incomplete roster")
    grant = policy["assignments"][signer]
    _fields(grant, "name fingerprint purpose scope")
    _require(_text(purpose) and _text(scope) and grant["purpose"] == purpose
             and grant["scope"] == scope, "unauthorised purpose or scope")
    leaf = _cert(trust["leaves"][signer])
    fingerprint = _fp(leaf)
    _require(sig["fingerprint"] == fingerprint == grant["fingerprint"], "signer fingerprint mismatch")
    _require(fingerprint not in policy["revoked"], "revoked signer")
    _check_cert(leaf, root, _subject(grant["name"], signer), at, False)
    _require(_key_id(leaf.public_key()) != _key_id(root.public_key()), "issuer key reused")
    leaf.public_key().verify(_bytes(sig["signature"]), message)
    return signer


def verify(trust, trusted_root_hex, purpose, scope, message, sig, at):
    """Return the authenticated signer or fail with ValueError. Caller chooses purpose and scope."""
    try:
        return _verify(trust, trusted_root_hex, purpose, scope, message, sig, at)
    except InvalidSignature as exc:
        raise ValueError("invalid signature on certificate, policy or document") from exc
    except (KeyError, TypeError, AttributeError, OverflowError, UnsupportedAlgorithm,
            x509.DuplicateExtension, x509.UnsupportedGeneralNameType) as exc:
        raise ValueError("malformed PKI evidence") from exc
