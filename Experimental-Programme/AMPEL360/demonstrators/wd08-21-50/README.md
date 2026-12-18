# AMPEL360 · 21-50 pack support

**WD08 experiments · 17 December 2026 · Synthetic data for review only**

[AMPEL360](../../README.md) · [WD07 evidence](../wd07-21-50/README.md) · [Lifecycle architecture](../../../../System-of-Systems/Lifecycle-Architecture/README.md)

## From accepted inputs to a usable result

- [Receiver tasks and verification coverage](RECEIVER.md) declares the receiving roles, inputs, gates and actions for all 14 contracts. It checks which parts of the verification plan events 004 and 009 can support.
- [Deflection margin](QUANTITIES.md) tests how a proposed guard changes the use of a positive margin. It preserves the recorded WD07 comparison.
- [Compare the earlier review archive](../README.md#why-the-wd07-digests-differ-from-the-review-archive) to distinguish a change of source location from a change of evidence.

## Criterion comparison

The [modules and APIs proposal](../../../../System-of-Systems/Lifecycle-Architecture/S-ATLAS_WD08_Lifecycle_Modules_and_APIs.md) groups the [14 WD07 contracts](../wd07-21-50/contracts.json) into four local subcycles. The comparison tests one prerequisite for joint use in **S-ATLAS AP-02**.

At VER, events 004 and 009 deliver the same criterion through different contracts. Their source asset, revision and file digest agree. Their TCNs differ because the same KAM participates in two distinct CEPs.

| Event | Incoming contract | Source | TCN suffix | Receiving use |
| --- | --- | --- | --- | --- |
| 004 | CTR-ANA-VER-01 | DB0001@01 | 0015 | Review the predicted response against the criterion used in analysis. |
| 009 | CTR-REQ-VER-01 | DB0001@01 | 0031 | Establish required verification coverage independently of the analysis. |

If a new coverage package cited revision 02, the receiver would need a documented compatibility decision or an updated analysis. The old receipts would stay intact. The pilot checks strict identity as one prerequisite for joint use. An equal digest alone cannot establish that the sensor, method, occurrence and full coverage are suitable.

The agreed scope is `CUSTOM · MSNs 004–005 · study only`. The two packages end in `000003` and `000008`. Both link to `KAM-AMPEL360-00-21-50-0100-DB0001`. The comparison returns `CRITERION_MATCH`. The counterexamples change copies of projected facts in memory. They have no new signature. Missing inputs, wrong use, mismatched revisions, an absent criterion and scope changes all hold the task. This test makes no finding on the physical performance of the bracket.

## Selective replay

See the [checker proposal](../../../../System-of-Systems/Lifecycle-Architecture/S-ATLAS_WD08_Lifecycle_Checker_Proposal.md) for the distinction between retained knowledge, re-evaluation and learning.

The following pilot uses the AMPEL360 WD07 pre-freeze package. It changes one rule in memory. It does not train a model or exercise a live agent.

A proposed revision of `LB-006` asks for a second review reference for the bill of materials. With unchanged gate membership, the existing rule-to-event links select five attempts on DES → ANA, REL → MFG and MFG → FAL. For this fixture only, that set also matches the direct users of `PB0001`.

| Observation | Result |
| --- | --- |
| Re-evaluation after the baseline is available | 5 of 16 attempts and 27 of 62 rule checks |
| Comparison against a separate complete run | Same states and complete per-rule results for all 16 attempts |
| Changed states | 4 attempts, covering 3 distinct packages because event 003 retries 002 |
| Unchanged state with a new finding | Event 001 remains on hold. The parts list says `CAB-STD` while the interface says `CAB-ISO`. The new rule also finds `bom_review_ref` missing. |
| Negative control | Deliberately reusing the stale result for 001 passes all 16 status comparisons. Comparing the complete findings detects the error. |

The full run and baseline are controls, excluded from the incremental count. Counts measure avoided rule evaluations in the second pass. They do not measure speed, energy savings or model accuracy. The test does not establish transitive coverage for new rules or changed gate membership.

## Reproduce both experiments

Use Python 3.11 or later with the [WD05 dependency](../wd05-21-50/requirements.txt) installed. From the repository root, run

```sh
cd Experimental-Programme/AMPEL360/demonstrators/wd08-21-50
python -B -m unittest -v
```

The [tests](test_pilots08.py) use [the two pilot functions](pilots08.py) and rebuild the [WD07 report](../wd07-21-50/report07.json) from the WD05 test anchor. They compare the result byte for byte before running the experiments. The proposed profile comes from the [WD07 change study](../wd07-21-50/impact07.json). Authenticate the anchor and verification code independently before relying on them.

The tests run locally in memory. They implement no Lifecycle API service, issue no new receipt and grant no release.
