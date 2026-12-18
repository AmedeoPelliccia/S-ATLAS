# AMPEL360 · 21-50 pack support

**WD07 application note · Synthetic engineering evidence · 17 December 2026**

[Review guide](../README.md) · [Explorer](AMPEL360_21-50_LBREX_WD07.html) · [Cases](case_index.csv) · [Coverage](rule_coverage.csv) · [Evidence report](report07.json)

## Read one exchange three ways

Open the HTML file locally with JavaScript enabled. Select `EVT-2150-004`, then `RMS-CAB-STD-597`. The two entries have different subjects.

| Question | Evidence | Result |
| --- | --- | --- |
| Did the receiver take the package? | WD05 signed receipt for the analysis sent to verification | ACCEPTED |
| Does the package identify the work as prediction and match the observation context? | WD07 checks LB-018 and LB-019 | PASS |
| Does the predicted upper RMS acceleration for the standard cabin case meet its limit? | LB-022, layout 597, 54 Hz, 0.388123 m/s² against 0.250 m/s² | OUTSIDE · HOLD |

For the isolated cabin case, the reported upper RMS value for layout 597 is 0.201951 m/s² at 45 Hz. The margin is +0.048049 m/s². For the standard case the margin is −0.138123 m/s². These figures describe a vertical RMS response per tone. They do not measure a waveform peak or establish overall cabin comfort. This review reads the recorded results without rerunning the solver.

In the [archived static study](legacy/README.md), the same layout moves from 0.5487423596267665 mm at load factor 1 to 0.6310537135707817 mm at 1.15. The displacement limit is 0.550 mm. Preserve the two predictions and their conditions when reopening the decision. The unsigned study and the WD05 exchanges have separate provenance.

## Check the distinction between incomplete and prohibited

| Scenario | WD07 result | Reason to inspect |
| --- | --- | --- |
| CF-23 and CF-24 | HOLD | A missing aircraft number or a null component serial leaves the scope unresolved. |
| CF-25 | BLOCK | The missing aircraft number remains visible. An independent serial contradiction establishes the block. |
| CF-26 | BLOCK | The scenario describes a prediction as measured data. |
| CF-29 to CF-31 and CF-38 | HOLD | Lot, serial, inspection plan or drawing revision disagrees with the reference. |
| CF-32 | BLOCK | Identity checks alone cannot substantiate physical conformity. |
| CF-34 and CF-35 | HOLD then BLOCK | Both lack a reviewer. The second also requests a prohibited direct write. |
| BAND-07 | HOLD · UNASSESSED | The value is inside the arithmetic interval but comes from a different measurement plane. |

The eight BAND cases use a **synthetic 40–60 %RH interval** to test both inclusive endpoints, decimal precision and comparability. The [21-50 handoff](https://github.com/AmedeoPelliccia/S-ATLAS/blob/f6791c4ddaf53d6ec09f4f2bde05f02e9a31fcbb/Experimental-Programme/AMPEL360/specs/X21_COOLING_HANDOFF.md) calls for a declared tolerance. It provides no numerical humidity band for this test. Never import these endpoints as aircraft requirements.

## Which tests use the new operators?

The historical comparison keeps all 25 programme rules unchanged. The [interpreter tests](../../../../System-of-Systems/Lifecycle-Business-Rules/test_engine07.py) use separate synthetic rules for fail-closed invalid operands, inclusive lower limits, variable bands and conflicts between gates. The [integration tests](test_replay07.py) run the quantitative examples printed in the specification. The [adapter tests](test_source07.py) check its two selector examples against the actual catalogue and verified inputs. These tests add no aircraft requirements or receipt attempts.

## Trace the evidence

Read the [selector guide](SELECTORS.md), [catalogue](selectors.json), [contracts](contracts.json) and [rules](lbrex.json) together. The adapter verifies the WD05 snapshot before projecting facts. For event 015 the STATION gate compares the production record with the earlier plan in event 013. A successful match remains within the simulated inspection scope. Source verification failures stop the run. Omitted operands in a valid test context follow the rule's explicit missing-evidence policy.

| Population | Count | Outcome |
| --- | ---: | --- |
| Historical receipt attempts | 16 | 15 PASS, 1 HOLD. All original receipt classes are preserved. |
| [Counterfactuals](vectors.json) | 38 | 3 PASS, 19 HOLD, 16 BLOCK. The first 22 reproduce WD06 outcomes. |
| Engineering assessments | 16 | 8 WITHIN, 5 OUTSIDE, 3 UNASSESSED across four RMS, four displacement and eight [band cases](band_tests.json). |

The 70 cases execute 335 checks. Each of the 25 rules has a non-passing example. LB-014 and LB-016 have no passing example in this corpus. The [coverage table](rule_coverage.csv) identifies examples by rule and result. Import the [case table](case_index.csv) as UTF-8 text to preserve every decimal place. For the full evidence and exact decimal strings use the JSON report.

There are 15 distinct deliveries under 14 contracts. Six use BASE alone, covering CPT → REQ, REQ → ARC, ARC → DES, DES → ANA (contract 02), REQ → VER and VER → CMP. A common check alone establishes no discipline-specific adequacy. STEP and Python payloads are integrity checked. This pilot does not parse their geometry, execute the exchanged script or interpret S1000D XML.

## What each recipient can do with the evidence

Read this table alongside Sections 3.2, 5.3 and 8.1 of the [technical specification](../../../../System-of-Systems/Technical-Specification/S-ATLAS_Technical_Specification_WD07.md). Event numbers abbreviate `EVT-2150-nnn`. The table identifies expected work in the receiving environment. Replay checks selected data and rules. It does not execute shop work or create a new authority decision.

| Role and transfer | Inputs in the archived package | Processing and retained result | Limit on the next use |
| --- | --- | --- | --- |
| Verification engineer · 004 | `DD0001@01` upper response and `DB0001@01` criterion for `FLOOR-P01-Z` | Select `CAB-STD`, layout 597, 54 Hz. Subtract the recorded upper response from 0.250 m/s². Retain the margin of −0.138123 m/s² and the model reference. | Supply an adverse prediction for review. Physical verification stays open. |
| Configuration authority · 011 to 012 | `QC0002@01` open finding, change request and configuration evidence | Resolve the separate `CAB-ISO` case. Trace the existing disposition `BH0002@01` to `CR-002`, aircraft 004 and bracket `BRK-004`. | `SIMULATION_ONLY` allows the scoped planning study. It grants no manufacturing or publication release. |
| Station technician · 013 and 015 | `WT0002@01` and `QC0003@01`, matched to `BQ0002@01` and `TC0001@01` | Reconcile `BRK-004`, `LOT-004`, the drawing and plan. Carry `IDENTITY_MATCH` into the simulated station record. | Inspection measurements remain absent. A discrepancy goes to production quality. |
| Technical data engineer · 016 | `QC0004@01`, the installation record and `BH0002@01` | Keep `RECORDS_MATCH` together with `physical_check=false`. Identify claims for editorial review and their source bindings. | Limit the CSDB intake to the affected occurrence and evidence available. No data module is released. |

The same disposition `BH0002@01` participates in several deliveries. Its TCN ends in `0041` for event 012, `0051` for 013, `0056` for 014 and `0067` for 016. Each recipient can trace the unchanged decision and its exact use. A new delivery cannot expand the decision’s scope.

## Reopen a decision without rewriting it

The [AGES impact study](impact07.json) tests a hypothetical additional review reference for the bill of materials under LB-006. Five historical attempts are selected. Four would change result across three distinct packages. The fifth stays held, eleven attempts lie outside the selection and no records are updated. The earlier rejection remains available with its original justification.

Use the [reproduction commands](../README.md#verify-the-repository-edition) to check the [replay](replay07.py), [impact study](impact07.py) and [CSV indexes](indexes07.py). The offline viewer carries no signing or approval function.
