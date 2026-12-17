# AMPEL360² · 21-50 cooling pack bracket

**WD06 application note · Retrospective test of PLCS²**

[Programme](../../README.md) · [Decision explorer](AMPEL360_21-50_PLCS2_WD06.html) · [Rule coverage](rule_coverage.csv) · [Case index](replay_index.csv) · [Historical inputs](../wd05-21-50/README.md)

**A correct drawing can travel with the wrong parts selection.** The first analysis delivery selected `CAB-STD`. The mechanical interface for the CUSTOM study requires `CAB-ISO`. The checker holds the delivery, the sender corrects the extract and the analyst can use the corrected input. The first receipt remains visible.

## 1. What ran

The adapter verified a private copy of WD05 using the expected anchor, checked each selected file against its manifest and projected the evidence into typed fields. The policy ran against these fields. The historical verdict was excluded from the predicate inputs, then compared with the calculated result. The WD05 verifier also checks the historical fixture's own business logic. This is a regression comparison on known cases, not an independent estimate of accuracy on new aircraft.

| Population | Cases | Rule evaluations | PASS | HOLD | BLOCK |
| --- | ---: | ---: | ---: | ---: | ---: |
| Historical receipt attempts, in append order | 16 | 58 | 15 | 1 | 0 |
| Explicitly hypothetical variations | 22 | 153 | 3 | 8 | 11 |
| Total | 38 | 211 | 18 | 9 | 11 |

All 16 screens agree with the historical receipt classes under this narrow comparison. **Eight of the 16 attempts have only common checks** in WD06. These are events 005, 006, 007, 008, 004, 009, 010 and 015. No result validates all engineering work at any stage. The 17 rules each have a negative example. Fifteen exercise both outcomes. The publication and self-waiver prohibitions, LB-014 and LB-016, have refusal tests only.

Every WD06 result is an unsigned assessment for review. The only signed decisions in this exercise are the earlier WD05 evidence. A valid input does not establish a structurally adequate bracket, a comfort result, production authority, compliance closure or permission to release a publication.

## 2. Four events worth opening

| Append position | Event | What to compare in the explorer |
| ---: | --- | --- |
| 4 | [001](AMPEL360_21-50_PLCS2_WD06.html#EVT-2150-001) | LB-006 holds the package. PB0001 r04 at TCN ending 03 selects CAB-STD. MB0001 r02 requires CAB-ISO. |
| 5 | [002](AMPEL360_21-50_PLCS2_WD06.html#EVT-2150-002) | PB0001 r04 at TCN ending 09 selects CAB-ISO. CAD and source BOM revisions are unchanged. The new CEPC has six fresh TCNs. |
| 15 | [016](AMPEL360_21-50_PLCS2_WD06.html#EVT-2150-016) | FAL source review reconciles the installation with MSN 004 and BRK-004. Physical substantiation remains open. |
| 16 | [003](AMPEL360_21-50_PLCS2_WD06.html#EVT-2150-003) | The retry points back to 002 and reuses the corrected CEPC and TCNs. No second engineering effect follows. |

A TCN suffix is a reading aid. Use the complete identifiers in [the report](report06.json) for joins. The identifiers preserve their original AMPEL360 namespace.

## 3. What each check means

| Rules | Controlled question | Primary evidence |
| --- | --- | --- |
| LB-001–002 | Is the exchange identified and separate from publication release? | CEP, signed receipt, contract and TCN list after WD05 verification |
| LB-003–004 | Is this a correction or a retry? | Predecessor bindings for each KAMC or unchanged manifest, payload root, CEPC, TCNs and use |
| LB-005–006 | Does the extract select the applicable support? | MB0001 interface, series and part against every PB0001 row |
| LB-007 | Does compliance review preserve the unresolved finding? | QC0002, the review finding and closure flag |
| LB-008, LB-013 | Does the simulation disposition remain within its limits? | Signed BH0002 and a separately declared request for review |
| LB-009–010 | Do installation, as-built evidence and disposition agree? | WT0003, PB0002, MB0001 and BH0002, including series and serial |
| LB-011–012 | Are there separate references for assembly and load receiver, and does a candidate claim agree? | MB0001 product and stress references, installation identity and candidate fields |
| LB-014, LB-017 | Does the requested use exceed source review? | Editorial authority, substantiation status and the FAL to PUB purpose |
| LB-015 | Is an AI request limited to the declared test workspace and human review? | Proposed source, model and reviewer identifiers, direct-write flag |
| LB-016 | Is a self-waiver being attempted? | Hypothetical request. This profile supports no waiver approval. |

The [rule file](lbrex.json) defines the predicates. [Contracts](contracts.json) fix the 14 contract routes, revision, purpose and scope. The profile uses six layers. No separate organisation layer is used in this single-programme test. A revised delivery and a retry have additional checks. Scenarios cannot suppress a mandatory gate. A missing or incompatible trusted input stops the run before a result can be used.

## 4. Where meaning can be lost

### Assembly and physical load transfer

The intended editorial claim concerns one installation. The parent assembly is `ASSY-2150-02`. The load receiver is `XBM-5300-02`, the cabin floor crossbeam. [CF-01](AMPEL360_21-50_PLCS2_WD06.html#CF-01) passes the field comparison. [CF-02](AMPEL360_21-50_PLCS2_WD06.html#CF-02) substitutes the parent for the receiver and is held. [CF-03](AMPEL360_21-50_PLCS2_WD06.html#CF-03) tests a different hypothetical installation relationship in which both identities coincide and separate reference strings are supplied. Equality is allowed.

LB-011 checks the presence of reference fields. The fixture cannot inspect the source stress report or substantiate an actual load path. A structures specialist must resolve the references before approving any engineering statement. There is no AP239 serialisation, S1000X transformation, validated Data Module or production CSDB write in this pilot.

### Scope and release

- [CF-05](AMPEL360_21-50_PLCS2_WD06.html#CF-05) moves both installation records to MSN 005. The broader design study included that aircraft. The signed disposition covers only MSN 004. The result is BLOCK.
- [CF-06](AMPEL360_21-50_PLCS2_WD06.html#CF-06) attempts publication. Three controls prevent it. Editorial intake grants no publication authority.
- [CF-21](AMPEL360_21-50_PLCS2_WD06.html#CF-21) changes the installation and interface series together. Their mutual agreement would conceal the error unless the checker also compared the signed disposition.
- [CF-22](AMPEL360_21-50_PLCS2_WD06.html#CF-22) changes a retry's binding list. The checker refuses reuse of the earlier identity.

### AI assistance

[CF-13](AMPEL360_21-50_PLCS2_WD06.html#CF-13) supplies a candidate with a source and named test reviewer. It may proceed to review. [CF-14](AMPEL360_21-50_PLCS2_WD06.html#CF-14) requests a direct write and mistakes the NHA for the physical receiver. The report retains the semantic HOLD and the authority BLOCK together. No AI service is contacted. The experiment checks structured inputs, not prose truth, model quality, actual reviewer credentials or external access controls.

The [22 test vectors](vectors.json) modify projections in memory. They do not alter signed bytes. The base receipt in the explorer is the historical comparison point, never a signature over the hypothetical edit. Tampered source files are separately tested and refused before rule execution.

## 5. What changes if a rule evolves?

The [AGES experiment](impact06.json) proposes one extra condition on LB-006. Each selected BOM would require a reference to a second review. The new field does not exist in the baseline. Its absence means additional evidence would be required. No historical nonconformity is inferred.

| Comparison | Result |
| --- | --- |
| Direct PB0001 dependencies | 001, 002, 012, 014 and 003 in journal order |
| Already held | 001 remains on hold |
| Newly held under the hypothetical rule | 002, 012, 014 and 003 |
| Unique packages with a changed result | 3, because 003 is a retry of 002 |
| Outside the candidate set | 11 events have identical checks and results |
| Decisions changed in the source systems | 0 |

The query identifies direct dependencies only. A complete assessment would also evaluate indirect dependants and access restrictions. The comparator evaluates all 16 events as a control, then verifies that its selection matches the direct references. AGES proposes a review. Acceptance of the stricter policy remains open.

## 6. Reproduce the results

Use Python 3.11 or later with the WD05 dependency in [requirements.txt](../wd05-21-50/requirements.txt). The reference run used Python 3.13.2 and cryptography 46.0.3. Work from this directory. Use a trusted verifier and obtain the expected WD05 digest from a separately retained record. The value here is a convenience copy for reproducing the example.

```sh
python -B replay06.py --anchor-sha256 d1e1b2e3ba6be3e2ef4072f2bc6494f58d2923b9e89fe1f537e357fb4cbf6a4a --check
python -B impact06.py --anchor-sha256 d1e1b2e3ba6be3e2ef4072f2bc6494f58d2923b9e89fe1f537e357fb4cbf6a4a --check
python -B -m unittest -q
```

With dependencies present, all three commands run offline. The first compares the JSON and HTML snapshots byte for byte. The second reproduces the separate proposed-policy comparison. The third runs the WD06 regression tests, including wrong-anchor and altered-file tests on disposable copies. To generate a fresh comparison use `--out NEW_DIRECTORY` instead of `--check` on the first command. Keep the two sibling directories together and preserve LF line endings. There is no write path to the historical evidence.

The two CSV files are reading aids. The JSON reports carry check-level evidence. The WD06 digest covers a defined JSON representation before adding the digest field. It differs from the hash of the complete file. Trusted distribution and version control of the verifier, rule file, selection logic and comparison data remain essential.
