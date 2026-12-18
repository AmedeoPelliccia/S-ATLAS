# AMPEL360 · AGES and the 21-50 pack support

**AGES 0.1.0 · Synthetic example · 17 December 2026**

[AMPEL360](../../README.md) · [Programme-independent ontology](../../../../System-of-Systems/AGES-OWL/README.md) · [CLDB](../cldb/README.md) · [WD05](../wd05-21-50/README.md) · [WD07](../wd07-21-50/README.md) · [WD08](../wd08-21-50/README.md)

Open [ages-21-50.owl](ages-21-50.owl) in an OWL editor such as Protégé. Follow `option-341`, `assessment-B-341` and `review-B` to see why a previously rejected alternative merits a new review. This offline file contains the core vocabulary and 105 named individuals. It has its own ontology IRI and no network imports.

## Reconsider a candidate

| Candidate | Earlier context A | Changed context | What AGES retains |
| --- | --- | --- | --- |
| 341 | Predicted tip displacement 0.555789 mm exceeds 0.550 mm. | B raises the limit to 0.650 mm with the same physical context. | The same response is reused. The alternative joins the Pareto front. |
| 869 | The solution is feasible but dominated by competing alternatives. | C raises the load by 15% with the 0.550 mm limit unchanged. | A different response is computed. The predicted displacement is 0.549400 mm and the alternative joins the Pareto front. |

The examples display rounded values. The graph preserves the original decimal strings as decimal values from the CLDB 0.1.0 trace. A, B and C are analytical scenarios. The extract covers all six reactivated alternatives and their prior assessments, out of the larger study. There are two proposals, one per changed scenario.

## Separate receipt from design judgement

The receiver accepts a single prediction report covering both layouts and interfaces. For layout 597 the predicted upper RMS acceleration is 0.388123 m/s² at 54 Hz on CAB-STD and 0.201951 m/s² at 45 Hz on CAB-ISO. Relative to the 0.250 m/s² limit, the margins are −0.138123 and +0.048049 m/s². Both conditions appear in the same report. They do not form a chronological sequence of aircraft configurations.

Disposition BH0002 applies only to simulation for the specified installation on MSN 004. Four different TCNs identify its four uses. The receipt and deployment rights remain independent. The AGES history query returns no ratified aircraft transition in this example. The separate [fictitious bench fixture](../../../../System-of-Systems/AGES-OWL/tests/transition-fixture.ttl) supplies a positive control.

## Reproduce the results

Use a separate Python 3.11+ environment with SQLite 3.38+ and JSON functions. Run these commands from the repository root. Once the dependencies are installed, all queries and checks run offline.

```sh
python -m pip install -r System-of-Systems/AGES-OWL/requirements.txt
python -B Experimental-Programme/AMPEL360/demonstrators/ages-21-50/verify.py
```

The [validator](verify.py) includes the seven independent bench controls and seven additional mutations of the demonstration graph. Those mutations test autonomous writing, a mismatched alternative, invalid reuse, treating CLDB as a source of authority, a simulated release, a lost diagnostic and a duplicate TCN. Use `--quick` to skip the 14 deliberate errors.

| Query | Expected result |
| --- | --- |
| [01 · Reconsideration](queries/01-reconsider.rq) | Six candidates, one reused response and five recalculations |
| [02 · Receipt and design](queries/02-receipt-and-design.rq) | One accepted report with two different numerical outcomes for layout 597 |
| [03 · Transfer identity](queries/03-transfers.rq) | Four TCNs for BH0002 revision 01 |
| [04 · Rule findings](queries/04-findings.rq) | Two HOLD results. The proposed rule adds the missing review reference to the interface discrepancy. |
| [05 · Configuration history](../../../../System-of-Systems/AGES-OWL/queries/05-configuration-history.rq) | Zero transitions on the 21-50 graph, one on the isolated test bench |
| [06 · Inference](queries/06-inferred.rq) | Six reconsidered alternatives after OWL RL expansion |
| [07 · PLCS review](../../../../System-of-Systems/AGES-OWL/queries/07-plcs-review.rq) | Nine candidate mappings in the separate bridge graph |

Run queries 01–05 on [the four data graphs](examples/) or the combined file. Query 06 requires OWL RL inference over the schema and data. Query 07 reads [the optional PLCS module](../../../../System-of-Systems/AGES-OWL/plcs/ages-plcs.owl) as RDF without resolving imports. The [local regression shapes](tests/checks.ttl) check the findings for this specific example.

## What the checks establish

- The [CLDB extract](fixtures/cldb-extract.json) records the source SQLite digest and selected rows from `reactivated`, `proposal` and `trace`. The validator compares the extract with the [repository database](../cldb/CLDB_21-50_v0.1.0.sqlite) in read-only mode. The full population ranking remains the responsibility of the original study.
- The [WD05 extract](fixtures/wd05-extract.json) identifies four payloads plus the disposition metadata. The validator compares the selected files and digests with [WD05 evidence](../wd05-21-50/evidence/). Its graph covers selected bindings only. Use the [WD05 instructions](../wd05-21-50/README.md) for signature and checkpoint verification.
- The [rule runs](examples/checks.ttl) bind event 001 to the [WD07 repository report](../wd07-21-50/report07.json) and the [proposed policy](../wd07-21-50/impact07.json). The repository adapter reads WD05 and WD06 as sibling directories. Its implementation digest differs from the standalone review archive, so this projection uses the repository event digest. The validator replays both LB-006 checks with the WD07 interpreter. The original signed WD05 receipt remains unchanged.

These examples demonstrate reassessment and traceability. No model was trained, no aircraft change was ratified and no release was issued.
