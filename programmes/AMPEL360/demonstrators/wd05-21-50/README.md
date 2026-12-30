# S-ATLAS WD05 · Verifiable handoffs for the 21-50 bracket

[Technical specification](../../../../System-of-Systems/Technical-Specification/S-ATLAS_Technical_Specification_WD05.md) · [Application note](AMPEL360_21-50_Application_Note_WD05.md) · [Offline reader](AMPEL360_21-50_Register_WD05.html) · [Payload guide](PAYLOADS.md)

**Start with [event 001](../../navigation/nodes/event/EVT-2150-001.md).** A named receiver signs a hold because the delivered bill of materials selects CAB-STD for a CUSTOM study. [Event 002](../../navigation/nodes/event/EVT-2150-002.md) accepts a corrected package. [Event 003](../../navigation/nodes/event/EVT-2150-003.md) reuses that package in a later attempt. The original hold remains visible. A separate authority signs the [simulation-only configuration decision](../../navigation/nodes/evidence/WD05-BH0002.md). The [FAL evidence](../../navigation/nodes/event/EVT-2150-016.md) reaches editorial review without releasing any publication.

The [signed checkpoint](../../navigation/nodes/evidence/WD05-CHECKPOINT.md) records the final size, head and Merkle root of each journal.

## Check the supplied snapshot

Use a trusted copy of the verifier. Obtain the expected SHA-256 of `evidence/anchor.json` from a separately retained record. The value printed below is a convenience copy of the value supplied with this run. A separate, authenticated custodian is needed to establish freshness and resist replacement of the complete evidence set.

Use Python 3.11 or later with an approved version of the cryptography package. The test environment used Python 3.13.2, cryptography 46.0.3 and SQLite 3.45.3. After the dependency is available, all checks work offline. In a clean environment with approved package sources, run these commands from the extracted directory.

```sh
python -m pip install -r requirements.txt
python verify05.py --anchor-sha256 d1e1b2e3ba6be3e2ef4072f2bc6494f58d2923b9e89fe1f537e357fb4cbf6a4a
```

Only a verified snapshot exits with status 0. A missing required argument or a failure returns a non-zero status. Use `--json` to obtain the verified receipt and checkpoint summary. The HTML file can be opened locally without Python. It displays the snapshot captured at build time and performs no fresh cryptographic validation.

## Read the evidence

| Path | Content |
| --- | --- |
| `register04.json` and `verify04.py` | Original registration fixture and its 16 metadata defect tests. The original events have been replayed under test identities. No signature is attributed to the historical authors. |
| `evidence/payloads/<TCN>/` | Exact delivered representations. These include three geometry/STEP pairs and two exporter/metadata pairs. Never execute an unreviewed delivery. |
| `evidence/register05.sqlite` | Read-only audit snapshot with SSOT tables, rebuilt CLDB projection, signed evidence and one CSDB intake. Integrity applies to the logical records and files. SQLite page layout may vary. |
| `evidence/receipts/` | 16 signed envelopes. Sequence follows the replay order. The original event suffixes are stable identifiers. |
| `evidence/disposition/BH0002.json` | Authority-signed envelope over the decision, digest of the decision payload, supporting digests, limits and preceding compliance entry. |
| `evidence/checkpoints/` and `evidence/proofs.json` | Two signed checkpoints, 31 inclusion paths and two consistency paths. |
| `evidence/trust.json` | Test root and 13 directly issued X.509 certificates in DER Base64, plus the test root's signed authorisation and status policy. |
| `evidence/anchor.json` | Commitment to the root pin, trust snapshot, source fixture and final signed checkpoint. Retain its fingerprint separately. |
| `journal05.py`, `pki05.py`, `merkle05.py`, `verify05.py` | Shared record construction, role checks, tree primitives and an offline verifier. |
| `create05.py`, `payloads05.py` | Generate a distinct synthetic case. Keys are transient. No supplied private key or network service is needed. |
| `explorer05.py` and `explorer05.template.html` | The static view builder accepts the fixture with profile WD05 and the verified summary. |
| `test_*.py` | Regression suite, including isolated byte changes, scope changes, rollback, invalid paths and signer substitution. |

## Reproduce the checks

```sh
python -B -m unittest -v
python verify04.py
```

The 28 unit tests generate temporary test credentials and a separate synthetic run. The signature checks use the stated test clock and a root-signed, short-lived test policy. The tests exercise each payload individually and never change the delivered evidence. The WD04 script checks inherited identifiers, correction and replay semantics. Its manifest digests describe the predecessor metadata fixture only.

To experiment with a new run, choose a directory that does not exist.

```sh
python create05.py new-evidence
```

Keep its new fingerprint outside that directory. Use `python verify05.py --evidence new-evidence --anchor-sha256 NEW_PIN` with that fingerprint. A new run can have the same KAM identities, payload bytes and decisions while credentials, signatures and roots differ.

## Assurance boundary

The prototype checks integrity against the supplied reference and the authority rules of a closed test roster. It does not provide production key isolation, hardware signing, a public or enterprise trust service, timestamp tokens, online revocation services, continuous append controls or an external witness. Real deployment requires those controls to be selected under a programme policy. There is no assurance that unrecorded actions occurred or that a signer made a correct engineering judgement. The design has no consensus protocol, token or distributed ledger.
