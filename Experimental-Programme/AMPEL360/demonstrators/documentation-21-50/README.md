# 21-50 · From the cooling pack support to its Data Module

**WD08 · AMPEL360 · Synthetic replay · 18 December 2026**

[Open the explorer](documentation.html) · [Rule profile](../../../../System-of-Systems/Lifecycle-Business-Rules/documentation_rules.json) · [Plans](plans.json) · [Recorded attempts](report.json) · [Source study](../x21/README.md)

**Both installed configurations have a matching descriptive Data Module. Both modules are unverified.** With the XML as stored, all four documentation checks return HOLD. The rechecks below answer a narrower question. Would the 21-50 evidence pass if the required verification and dispositions were available for the intended purpose?

The two first-flight trials are alternative test articles in separate scenarios. They do not assert two first flights for the programme. The two delivery trials each belong to one MSN and one recipient. No aircraft exists in this demonstration.

## 1. Find the applicable instruction or description

Start with the individual aircraft. Read the [applicability cross-reference table](../x21/output/csdb/current/DMC-AMPEL360-A-00-00-0000-00A-00WA-D_000-01_EN-US.XML) and [product cross-reference table](../x21/output/csdb/current/DMC-AMPEL360-A-00-00-0000-00A-00PA-D_000-02_EN-US.XML). Resolve the serial to its series, mount and cabin. Check the three applicability assertions in the description against that tuple. Match the same support occurrence in the product structure and in the stress record.

| Evidence | MSN 003 | MSN 004 |
| --- | --- | --- |
| Configuration | STD · CAB-STD | CUSTOM · CAB-ISO |
| Bracket and support | SIM-2150-682 · SUP-I | SIM-2150-597 · SUP-L |
| Occurrence | PACK-01-SUPPORT-A | PACK-01-SUPPORT-B |
| Next higher assembly | [Cooling pack mounting frame](../x21/sources/plm_STD.json) | [Cooling pack installation assembly](../x21/sources/plm_CUSTOM.json) |
| First load receiver | [Cooling pack mounting frame](../x21/sources/stress_STD.json) | [Cabin floor crossbeam](../x21/sources/stress_CUSTOM.json) |
| S1000D Issue 6 description | [DMC-AMPEL360-A-21-50-0100-00A-040A-A](../x21/output/csdb/current/DMC-AMPEL360-A-21-50-0100-00A-040A-A_000-02_EN-US.XML) | [DMC-AMPEL360-B-21-50-0100-00A-040A-A](../x21/output/csdb/current/DMC-AMPEL360-B-21-50-0100-00A-040A-A_000-02_EN-US.XML) |
| Issue, language and QA | 000-02 · EN-US · unverified | 000-02 · EN-US · unverified |

**MSN 003** defines the mounting frame as the next higher assembly (NHA) before using the phrase “The support transfers the cooling pack loads to the NHA.”

**MSN 004** requires “The support transfers the cooling pack loads to the cabin floor crossbeam.” The installation assembly is the parent in the product structure. That relationship alone cannot locate the load receiver.

### SNS allocation

The supplied workbook *SNS_21_Environmental_control(1).xlsx* identifies 21-50 Cooling in *AVEE Table 4*, row 8. Its *Register* proposes 21-51 Cooling packs and installation (row 3645) and 21-51-20 Pack attachments and isolation (row 3666). Use the latter as a candidate component grouping for this study. The input does not establish a unique bracket item code. In particular, row 3668 describes a support link. Assigning that item to the bracket would require additional design evidence.

This is a cross-reference to a proposed breakdown. The existing DMCs, occurrences and applicability records keep their original identifiers. Workbook SHA-256 is `54328a5d0ac23d2fcb501c2d302fdf93ff022e789c4160701b4a73fd100e611e`. The replay uses the stored X21 sources and does not require the workbook.

## 2. Compare the attempts

Each event has a separately specified list of required issues in [plans.json](plans.json). The first-flight list covers Configuration Zero, the comparison with the test installation, flight instructions and ground maintenance. The delivery list covers the individual aircraft record, operations, maintenance, parts, wiring, supplier data and continuing airworthiness. Both also require the description and its two applicability tables. The auxiliary document families are simulated index entries, without manual content. This exercise cannot demonstrate whole-aircraft completeness.

| Event | Stored drafts | Deliberate fault with assumed dispositions | Hypothetical recheck |
| --- | --- | --- | --- |
| FIRST_FLIGHT · 003 | HOLD · 916, 918 | Ground maintenance entry missing. HOLD · 912 | Reinstate the required issue. PASS |
| FIRST_FLIGHT · 004 | HOLD · 916, 918 | Comparison points to TEST-A while TEST-B is planned. HOLD · 917 | Reconcile ZERO-A with TEST-B. PASS |
| DELIVERY · 003 | HOLD · 916, 920 | Recipient cannot retrieve the description. HOLD · 914 | Restore and verify access. PASS |
| DELIVERY · 004 | HOLD · 916, 920 | The altered text names the NHA. HOLD · 914, 915 | Restore the correct crossbeam statement and matching payload. PASS |

Numbers refer to L-BREX rule IDs prefixed by `LB-`. The [common policy](../../../../System-of-Systems/Lifecycle-Business-Rules/Guidance.md#documentation-completeness-for-a-specific-use) runs nine rules per attempt. Twelve attempts yield **108 rule evaluations**. The first seven rules are shared. The last two depend on the intended use.

The DRAFT column retains the observed XML and assumes the auxiliary entries are available to isolate the status of the source modules. The next two columns are counterfactual. The host supplies simulated verification and disposition records for the exact bytes, scope and recipient. These records grant no permission, create no issued XML and leave `qualityAssurance/unverified` intact. A passing recheck means `DOCUMENTED` only inside this hypothetical 21-50 case. Aircraft readiness remains `NOT_ASSESSED`.

## 3. Why the false load path matters

The proposed text for the last fault names the next higher assembly. It passes the [recorded Issue 6 schema and structural checks](../x21/checks/false_nha_issue6.json), including 228 applied structural checks. The matching [original screen](../x21/checks/issue6.json) covers the stored descriptions too. These reports cover a subset of Default BREX. The replay looks up the results by filename and SHA-256. It does not execute an XML validator itself.

Two separate findings explain the hold. **LB-914** sees different bytes from the controlled source. **LB-915** independently compares the observed sentence with the engineering projection. Recomputing a digest cannot correct a false load path. The negative control lives in memory. The original XML remains unchanged.

## 4. Reproduce the result

Run from this directory with Python 3.11 or later.

```sh
python -B replay.py
python -B -m unittest -v test_dm_projection test_replay
python -B view.py
```

[The projector](dm_projection.py) checks the frozen X21 sources and the narrow XML patterns in this example. [The replay](replay.py) invokes the [evidence adapter](../../../../System-of-Systems/Lifecycle-Business-Rules/documentation_gate.py) and the existing L-BREX interpreter. Each report entry preserves the plan, attempt ID, record scope, source digests, statement, predicates, findings and outcome. This local review record has no authority to alter any engineering source, CLDB decision or CSDB release.

The default commands compare the stored outputs without writing. After a reviewed change, `python -B replay.py --write` and `python -B view.py --write` refresh only the two derived artefacts. A change to a pinned input requires a separate baseline review.
