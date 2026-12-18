# 21-50 receiver tasks and verification coverage

[WD08 studies](README.md) · [Receiver contracts](receiver_contracts.json) · [Checker](receiver08.py) · [Controls](test_receiver08.py)

**Synthetic review, revision 01.** Event 009 delivered enough information to plan the analysis. It did not establish that a physical article was tested. The WD05 receipt stays `ACCEPTED` and the WD07 receipt screen stays `BASE · PASS`. This study records a separate `HOLD` on using those inputs to close a verification claim.

## Reproduce the comparison

Run from this directory with the Python standard library.

```sh
python -B receiver08.py
python -B -m unittest -v test_receiver08
```

The first command prints the compared digests, counts and coverage matrix as JSON. It uses the repository test anchor in [pilots08.py](pilots08.py). Independent assurance requires authenticating the anchor, code and overlay separately. An unknown binding, changed digest or unsupported plan stops the comparison. A stopped run gives no clearance.

## What the receiving team can use

The [overlay](receiver_contracts.json) extends the [14 WD07 routes](../wd07-21-50/contracts.json) by contract ID and revision. It uses the role, extract, operation and next use in [WD07 §5.3](../../../../System-of-Systems/Technical-Specification/S-ATLAS_Technical_Specification_WD07.md#53-what-the-recipient-does-next). The named files describe this fixture. Their presence does not establish that every field needed by each professional is usable.

| Decision | Data in the overlay | Check |
| --- | --- | --- |
| Receive a package | `receipt`, `conditional_receipt`, `allowed_queries` | Apply ordered additions to the fixed route gates. Changes include removed fields for prefix tests. Two triggers for the same gate add it once. |
| Act on the result | `actions`, `on_pass` | A hold or block takes precedence. A successful retry links to the original receipt. Otherwise use the route action. Mark hypothetical queries separately. |
| Compare a numerical result | `engineering`, `separate_engineering` | Assess the ANA predictions separately from receipt. Keep the CLDB extract and synthetic humidity examples outside the delivery routes. |
| Review the plan | `supplement`, `PLAN_COVERAGE` | Check the additional 004/009 obligation after the historical comparison. No change to signed receipts, rule counts or the WD07 report. |

The checker rebuilds and byte-compares the pinned report before using its verified facts. It selects gates and actions independently of WD07 routing, then uses the **same** L-BREX interpreter. All 16 attempts, 38 counterfactuals and 16 engineering cases match on gate order, outcome, rule results and actions, including 335 rule checks. This tests routing equivalence for one edition. It does not independently validate the interpreter or execute all 14 engineering tasks.

## What the verification planner can claim

Events 004 and 009 must first pass the [criterion join](pilots08.py) for the same revision, digest and scope, `CUSTOM · MSNs 004–005 · study only`. Three files in 009 are read by their own TCN, rehashed against the authenticated projection and checked for source identity before use.

| Input | Evidence | Consequence |
| --- | --- | --- |
| [BQ0001, TCN 0029](../wd05-21-50/evidence/payloads/TCN-AMPEL360-0000000029/BQ0001.json) | Compare every upper response to the limit for 31 single frequencies per option. Article, plan approval and calibration are pending. | The analytical method can be planned. Physical verification stays open. |
| [DB0001, TCN 0031](../wd05-21-50/evidence/payloads/TCN-AMPEL360-0000000031/DB0001.json) | REQ-COMF-21-50-001, 45 through 75 Hz at FLOOR-P01-Z, 5 N RMS with an amplitude factor of 1.10, unweighted vertical acceleration RMS, upper limit 0.250 m/s² | Match the criterion and enumerate expected tones for each reported option. |
| [DB0002, TCN 0030](../wd05-21-50/evidence/payloads/TCN-AMPEL360-0000000030/DB0002.json) | Physical qualification is explicitly false. | Illustrative loads provide no physical credit. |
| Event 004, DD0001 | Four predicted governing responses, one per interface and layout pair. The measured flag is false. | The matrix checks the four expected pairs and lists the other 30 tones per option without individual rows in this delivery. It makes no inference about whether those calculations were run elsewhere. |

`planning = MATCH` concerns the declared plan and shared criterion. Full per-tone evidence remains `NOT_DEMONSTRATED`. The two MSNs identify the study scope. Neither identifies a tested article. The article and approved physical method remain null. The planner must request the supporting tone records and refer the article, method, test plan approval, calibration and physical results to the test authority. An altered status requires a separately reviewed contract revision. This checker has no physical acceptance or release path.
