# S-ATLAS/X21/0.2.0 | Exchange contract

**Status** · Proposed exchange profile for the bracket study in [AMPEL360](../../README.md), Amedeo Pelliccia’s personal implementation of S-ATLAS. Local replay, simulated identities, no operational authority. The JSON messages and SQLite views are specific to this profile. S1000D applies to the resulting XML documents.

## 1. Ownership

| Source or store | Controlled object | Reference in this delivery | Permitted action |
| --- | --- | --- | --- |
| Requirements SSOT | Measurement point, quantity, units, excitation, coverage, limit and allowance | [REQ-COMF-21-50-001](sources/comfort_requirement.json) | Own the rule and its revision. |
| Design / PLM SSOT | Predecessor, ordered modifications, G1 layout and support | [Baseline](sources/baseline.json), [L](sources/stack_L.json), [I](sources/stack_I.json) | Own the physical configuration. Changing either stack changes its identity digest. |
| Configuration management (ENG.CM) | Series definition, objective, serials and cabin interface | [CR-001](sources/cabin_STD.json), [CR-002](sources/cabin_CUSTOM.json) | Request a change for explicit serials. |
| Analysis SSOT (ENG.VV) | Frame evidence, solver inputs, raw transfer results and computed verdict | [G1 anchors](sources/static.json), [model](sources/dynamics.json), [responses](output/engineering/) | Compute, version and retain the evidence for every evaluation. |
| AGES and CLDB | Historical links, exclusion reasons, trigger and recommendation | [Projection](projection.sql), [journal](output/events.jsonl) | Recover and propose. The index is replaceable from the evidence and journal. |
| Simulated external CM authority | Disposition for a single scope and source set | [STD record](sources/disposition_STD.json), [CUSTOM record](sources/disposition_CUSTOM.json) | Authorise a draft for one feasible option. Both records are fixed, independent input fixtures. |
| Editorial CSDB | Draft DM identity, applicability, work version, checksums and history | [Index](output/csdb/index.json) | Create and acknowledge unverified XML drafts. |

**Invariant.** No CLDB event changes an upstream record. Only ENG.CM can submit a DRAFT_REQUEST. A configuration selected for analysis or draft preparation has no release status. A real decision would require identity verification, controlled effectivity, installation evidence, technical review and a separate release process.

## 2. Wire format and replay

The binding is [exchange.schema.json](exchange.schema.json), JSON Schema Draft 2020-12. [exchange.py](exchange.py) implements the domain checks. The simulated transport is UTF-8 JSON Lines with one envelope per line. A complete journal contains 15 envelopes. The simulation always supplies `simulation=true`, `publish=false` and `write_back=false`.

| Field | Semantics |
| --- | --- |
| contract, id, kind | Exact version, immutable event ID within this profile and snapshot and one of seven supported messages. |
| sender, receiver | Closed pair for each kind. An asserted role is a test label. Production authentication is out of scope. |
| series, msns | STD or CUSTOM with an explicit, nonempty set of three-character serials. Leading zeroes matter. |
| sources | Named records with revision and SHA-256 of exact source file bytes. Both stacks remain in the comparison population. Only the selected installation and its verified load receiver populate the description. |
| parents | Prior IDs and body digests. Both are required for every listed link. The root change for each series starts a branch. Reactivation links the branches. |
| payload | Required fields vary by message. Additional properties are forbidden. Evidence and XML links carry relative paths and byte hashes. |
| sha256 | SHA-256 of the UTF-8 encoded envelope without this field, serialised with Python json.dumps, sorted keys, compact separators, ASCII escaping and allow_nan=False. |

There are two digest domains. A file reference hashes the bytes, including whitespace. The rule and physical context hashes use the compact JSON procedure above. The latter covers the ordered array of stack, interface and dynamics model. The static anchor uses the earlier study's stored digest. Versioned code and fixed source files are pinned in [input_lock.json](input_lock.json). These digests detect drift against a trusted copy. They provide no independent authentication or digital signature.

An identical ID and digest return REPLAY without adding a row. A conflicting ID, an unknown parent or an invalid source blocks ingestion. Schema validation checks message shape and roles. The checks in the builder establish domain eligibility. The low-level ingest function alone never dispatches, approves or publishes a document. The verify command regenerates the canonical case, including the parent sequence and all results. This implementation accepts frozen inputs and has no general-purpose external message listener.

## 3. Routing and acceptance

| Message | Route | Preconditions and outcome | Evidence in this run |
| --- | --- | --- | --- |
| CHANGE | ENG.CM → CLDB | Open the baseline, interface, option and disjoint MSN scope. | 001, 008 |
| REACTIVATION | CLDB → ENG.VV | Find exactly one rejected record with matching stack and rule digests and another interface. Link the original evaluation, its disposition and the incoming change. Require a fresh solve. | 009 |
| ASSESSMENT | ENG.VV → CLDB | Check MOD dependencies and G1 keys. Compute every requested tone. Report both passing and failing results with a complete evidence reference. | 002, 003, 010, 011 |
| REVIEW | CLDB → ENG.CM | Both alternatives must be represented. Exclude failures first. Sort feasible options by increasing bracket mass, then stack ID. With none feasible, stop. | 004, 012 |
| DISPOSITION | ENG.CM → CLDB | Check the external fixture, exact scope and digests, including the alternative population. The choice must follow the stated policy. Record all rejections. | 005, 013 |
| DRAFT_REQUEST | ENG.CM → CSDB | Require a matching PASS and disposition with the same scope. Transfer identity, support, interface, load_path and impacted SNS. The receiver verifies the source relations. | 006, 014 |
| RECEIPT | CSDB → CLDB | Return created, retained and historical records with digests, resolved draft identity and unverified status. | 007, 015 |

IDs in this table omit the prefix X21-. Failure to supply valid authority, all tones, the correct source lock or unambiguous effectivity stops the build. The builder stages each snapshot in a temporary directory, then renames it into a new destination. A failed gate leaves no partial destination. A failed *comfort assessment* is a valid result and must remain visible for learning. The editorial step screens the selected candidate, while the journal retains the entire comparison.

## 4. Rules for reuse

1. Preserve the local design key, two ordered modifications, original context, observed response, rule and disposition. G1-1010101001 identifies bracket 597 and G1-0101010101 identifies 682. The mounting support is an additional object for the current study.
2. On CR-002 the profile searches the latent view for L with the same stack and rule digests. A different interface identity is required. There is no trigger from mere passage of time. This profile handles a specific reactivation case. A new rule, altered stack or a new interface revision under the same ID requires separately defined logic.
3. Recompute the vibration response for both options. Reuse the prior static frame evidence only under the explicit G1 assumption in this demonstration. A changed load path on a real installation would also reopen structural substantiation.
4. Insert X21-010 linked to X21-009. X21-002 remains FAIL for CAB-STD after the new PASS for CAB-ISO. A PASS for a heavier option can lead to RESERVE, a different state from a rejection.
5. The CLDB returns a recommendation. ENG.CM checks a separate frozen authority record before the CSDB receives anything. In a live programme the external authority would authenticate its signed decision and bind the actual assessment and evidence hashes. The fixture binds the frozen inputs and checks the computed winner.

The database is an append-only event projection with derived views. Application checks defend the normal writer path. Database triggers prevent routine update, deletion and replacement. They cannot protect against a privileged administrator replacing the database or the trust anchor.

## 5. SAT-X21-NHA-001 — When a load receiver may be called the NHA

An author may identify the load receiver as the next higher assembly (NHA) only when two independently owned records resolve to the same installed occurrence in the same context. This is a proposed S-ATLAS rule for the English description of the pack support. S1000D supplies the XML structure.

The subject is a support occurrence, SUP-I or SUP-L, in a modification stack that also contains a bracket. A bracket layout ID alone supplies neither the parent of the support nor its load receiver.

### Required evidence

| Input | STD, MSN 001–003 | CUSTOM, MSN 004–005 | Meaning |
| --- | --- | --- | --- |
| Configuration register | [Catalogue A](sources/catalog_STD.json) | [Catalogue B](sources/catalog_CUSTOM.json) | Resolve identifiers, revisions, installed occurrences and controlled names in the active scope. |
| PLM product structure | [SIM-PLM-2150-A](sources/plm_STD.json) | [SIM-PLM-2150-B](sources/plm_CUSTOM.json) | `PART_OF` identifies the immediate parent of the support. |
| Structural engineering record | [SIM-STRESS-2150-A](sources/stress_STD.json) | [SIM-STRESS-2150-B](sources/stress_CUSTOM.json) | `TRANSFERS_LOAD_TO` identifies the first direct receiver of the loads described here. |

The structural records are explicit synthetic assertions. Neither the G1 frame solver nor the vibration screen establishes this load path. A real programme would have to provide applicable structural substantiation. This profile covers a single direct recipient for the stated scope. Distributed loads, multiple paths, load cases with different recipients and indirect paths need an extended rule and engineering review.

### Decision procedure

1. Validate the [source records](load_path.schema.json). Require a configuration catalogue, a PLM record and a structural record with the specified owners and status `SIMULATED_ACCEPTED`. Both relations must be direct and refer to `COOLING_PACK_SUPPORT_LOADS`. Check the baseline and revision, series, complete ordered MSN list, stack and revision, cabin and installation station `PACK-01`.
2. Verify that both relations start from the same support occurrence and that the support ID and revision match the selected stack. Resolve each endpoint by item ID, revision and occurrence. An unresolved reference, inconsistent revision, duplicate occurrence, ambiguous name, missing or multiple receivers, wrong evidence owner or incompatible scope causes a **HOLD**. The build returns an error and creates no output snapshot.
3. If both endpoints identify the same installed occurrence, select **NHA**. Introduce the assembly by name before using the abbreviation. When both endpoints are established and distinct, select **NAMED_RECEIVER**. Use only the controlled name of the actual receiver. A shared item ID on two different occurrences is insufficient for NHA.
4. Send the two source IDs, both resolved endpoints, the subject, mode, rule ID and ordered sentences in `DRAFT_REQUEST.payload.load_path`. The envelope lists input revisions and file hashes. The receiver derives the object again from source and verifies its scope against the matching assessment and disposition. It rejects a contradictory message even if its hash has been recomputed.
5. Serialise the statement as ordinary descriptive paragraphs. Keep the evidence in the [trace](output/load_path_trace.json), outside the S1000D XML. Use the CSDB receipt to bind each current revision to its exact bytes. The SQLite view `load_path_trace` resolves every MSN to the two sources, the decision and the DM digest.

Matching endpoints convey no structural classification. The [rule implementation](load_path.py) excludes primary and secondary classifications from the generated wording. The replay compares controlled text at fixed paragraph positions. It does not interpret arbitrary technical English.

### Worked decisions

| Field | STD | CUSTOM |
| --- | --- | --- |
| Support and bracket | SUP-I / 682 | SUP-L / 597 |
| Direct parent | FRM-2150-01 · cooling pack mounting frame | ASSY-2150-02 · cooling pack installation assembly |
| First load receiver | FRM-2150-01 · cooling pack mounting frame | XBM-5300-02 · cabin floor crossbeam |
| Chosen mode | NHA | NAMED_RECEIVER |
| Draft and receipt | X21-006 → X21-007 | X21-014 → X21-015 |

[STD, work 02](output/csdb/current/DMC-AMPEL360-A-21-50-0100-00A-040A-A_000-02_EN-US.XML)

> The cooling pack mounting frame is the next higher assembly (NHA) of the support. The support transfers the cooling pack loads to the NHA.

[CUSTOM, work 02](output/csdb/current/DMC-AMPEL360-B-21-50-0100-00A-040A-A_000-02_EN-US.XML)

> The support transfers the cooling pack loads to the cabin floor crossbeam.

### The deliberate error

Substituting “The support transfers the cooling pack loads to the next higher assembly (NHA).” in the CUSTOM DM produced an [XSD-valid instance](checks/false_nha_issue6.json) that passed the 228 structural Default BREX checks executed on that file. The [independent audit](checks/dm_mutations.json) rejected the assertion. [Readback](checks/verification.json) compared those same XML bytes to the expected statement derived from engineering sources. The negative control lives only in a temporary directory unless explicitly exported. It is excluded from all CSDB directories.

## 6. Editorial handoff

The two 21-50 descriptions advance from 000-01 to 000-02 under their existing DMCs. All five other current files match their 0.1.0 bytes. The two superseded descriptions and the earlier PCT remain in [history](output/csdb/history/). The [previous snapshot index](prior.json) records the prior profile and its receipt digests. The replay uses the same local event numbers within a new profile namespace. Both simulated disposition fixtures advance to revision 02 to bind the new inputs.

The model and project codes are illustrative. Every draft has issue 000, in-work 01 or 02, English US, quality assurance unverified and placeholder enterprise code ZZZZZ. The Default BREX is the sole external DM dependency. References resolve within the selected snapshot. The profile uses only product attributes, so no condition cross-reference table is needed for this example.

| Contract input | Derived XML content | Verification |
| --- | --- | --- |
| SerialNo, series, mountCode, cabinConfig | ACT defines the attributes. PCT maps a serial to a complete tuple. | Exactly one tuple per known serial. Unknown or duplicate MSN blocks resolution. |
| STD / SUP-I / CAB-STD | 21-50 variant A, 040A. Part SIM-2150-682. 21-90 variant A, 042A. | Both DMs require all three predicates. The 21-50 description identifies the matching part and support. |
| CUSTOM / SUP-L / CAB-ISO | 21-50 variant B, 040A. Part SIM-2150-597. 21-90 variant B, 042A. | Only MSN 004 and 005 resolve this pair. |
| Support and cabin interface | Each integrated 21-90 description refers to its own 21-50 module. | Each selected DM reference must close within that serial's set, except for the declared external BREX. |
| Duct routing and outlet geometry | Existing 21-20 description kept unchanged. | Same bytes in both receipts. This is a negative impact control. |
| New series | PCT 000-01 moves into history and 000-02 becomes current. ACT stays unchanged. | Preserve all initial tuples. Retain the PCT DMC. Never load both work versions into the active selection. |

The initial receipt records PCT 000-01 where it was created. To locate those same bytes after CR-002, follow historical_locations in the CSDB index. The draft_trace view inventories created files per receipt. Use applicable_descriptive_dms in the current index to resolve all presently applicable descriptions, including the common 21-20 module.

No rejected standard configuration, engineering margin, change rationale or recommendation becomes a maintenance instruction. This profile stops at descriptive DMs and applicability tables. It does not create a Publication Module, release an IETP or qualify an installation.

## 7. Repeatable evidence

[verify.py](verify.py) aggregates 50 exchange tests, 37 [source and policy tests](test_load_path.py) and 15 [XML mutation tests](test_dm.py). The command checks the stored structural reports against freshly generated file hashes.

The [test suite](test_exchange.py) covers the decision and transport gates. The [independent XML audit](audit_dm.py) reads the XML without importing the generator. It checks project-specific expectations, applicability, referenced modules, part numbers, and previous serials. The [Issue 6 tool](check_s1000d.py) checks local XSDs and a limited subset of Default BREX structural rules. Run instructions and precise limitations are in [README.md](README.md).

