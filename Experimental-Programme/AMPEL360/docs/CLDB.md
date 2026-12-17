# CLDB 0.1.0 and the engineering review queue

[AMPEL360](../README.md) · [Reproduction guide](REPRODUCE.md)

## CLDB schema

**CLDB v0.1.0** implements the decision model in SQLite for one synthetic bracket family, `21-50/G1`. The [SQL schema](../demonstrators/cldb/CLDB_schema_v0.1.0.sql) creates an empty database with **20 tables, 6 views and 45 triggers**. The [reference package](../demonstrators/cldb/README.md) includes the populated database, Python code, event files, evidence, data dictionary and tests.

### Information objects and relationships

The schema separates four identities. **Which design? Under which physical conditions? Against which criteria? Compared with which alternatives?** A physical response depends on the first two. A verdict depends on all four. This is why a change to the set of available parts can reopen a decision without requiring another structural calculation.

| Information object | SQLite tables | Relationship enforced or recorded |
| --- | --- | --- |
| Scope and provenance | `scope`, `source_revision`, `dependency` | Bind the system, SNS, applicability and reviewer role to the source revisions used for analysis. |
| Candidate | `candidate` | Preserve a design identity within its scope. Layout 869 retains its rib pattern across scenarios. |
| Physical context and response | `physical_context`, `response` | Bind each result to a candidate, model and solver revisions, units and loads. A and B share one context. |
| Criteria | `assessment_rule` | Record constraints, objectives and evaluator revision. A and C share the same rule despite different loads. |
| Comparison population | `population`, `member` | Identify exactly which alternatives participate in the comparison. Eligibility can change independently of the measured or calculated values. |
| Event and delivery | `change_event`, `delivery`, `gate_log` | Link a change to its parent revision, distinguish repeated deliveries and record why processing stopped. |
| Assessment and comparison | `evaluation`, `assessment`, `dominance` | Bind an event to its context, rule and population. Retain each verdict, failed constraint and pairwise dominance relationship. |
| Review | `proposal`, `subject` | Group all layouts entering or leaving a scenario’s front into one review proposal. |
| Configuration history | `configuration_ref`, `disposition_ref`, `transition_ref` | Reserve references to external configuration records, authority decisions and ratified transitions. All three tables are empty in this pilot. |

The `trace` view connects a verdict to its evidence. `change_set` shows differences from the parent scenario and `reactivated` selects previously rejected or dominated layouts that now reach the front. `scenario_summary`, `review_queue` and `bracket` expose counts, review items and engineering quantities. The package includes example queries in [queries.sql](../demonstrators/cldb/queries.sql).

### Rules for autonomous reactivation

A user starts a local scan or supplies one event. AGES then processes the event within the study policy. The pilot has no background monitor, live CSDB connection or approval service.

1. **Identify the change.** Match scope, applicability and parent revision. A repeated event returns `REPLAY` without duplicating a proposal. An unrelated scope returns `OUT_OF_SCOPE`.
2. **Check the evidence.** Verify the local role, source revisions, fingerprints, units and delegated limits. Missing, conflicting or inaccessible evidence leads to `HOLD` with a recorded reason.
3. **Reuse or recalculate.** A known context permits `REUSE`. A new load factor within the permitted range triggers `SOLVE`. An unregistered change to material data, the model or the solver blocks reuse pending review.
4. **Reassess the population.** Apply mandatory constraints, then compare every feasible pair. Retain tied candidates. Rebuild the Pareto front even when only the comparison population changes.
5. **Route the result.** Preserve both assessments. Any change in front membership produces a `PROPOSED` review, including the loss of every prior candidate. An unchanged front yields `NO_ACTION` with a recorded reason.

This policy detects changes in **membership**, even when the number of points stays constant. A deployed programme would also need to track shrinking margins and the validity of existing claims when the same candidates remain on the front. Local roles and file fingerprints support the experiment. Production use requires authenticated authorities and protected evidence.

## Validation and boundary cases



**50 of 50 checks passed** for [CLDB v0.1.0](../demonstrators/cldb/README.md). An independent implementation of the planar frame solver recomputed the responses from the original model and load cases. The archived verdicts served only as a check on the new assessments. All **2,048 physical responses** agreed within numerical tolerances. All **3,072 verdicts**, rejection reasons and three ordered Pareto fronts matched the original experiment. The resulting index records **7,672 pairwise dominance relationships**.

**Why did 75 verdict changes produce only two proposals?** AGES groups review items by change event. Of the 75 changes, 25 affected front membership. The other 50 involved layouts that went from dominated to infeasible in C. Their assessments remain available for future review.

| Event | Verdicts changed | Layouts entering the front | Layouts leaving the front | Review items |
| --- | ---: | ---: | ---: | ---: |
| A → B | 1 | 1 | 0 | 1 |
| A → C | 74 | 5 | 19 | 24 |
| **Total** | **75** | **6** | **19** | **25** |

Both proposals remain `PROPOSED` with `write_back = 0`. No product baseline or publication was changed. The [validation report in Italian](S-ATLAS_CLDB_v0.1.0.md) gives the measured discrepancies and tolerances. The package includes the individual checks in [reports/validation.json](../demonstrators/cldb/reports/validation.json).

### Three additional tests of the decision rules

The packaged snapshot contains A, B and C. The following tests each start from A on working copies. They illustrate three different reasons to open or withhold a review.

| Case | Single change from A | Feasible / front | Expected and observed result |
| --- | --- | ---: | --- |
| D | Remove layout 597 from the comparison | 106 / 19 | Layout 405 replaces 597 without a new solve. The front still has 19 members. AGES opens a review. |
| E | Tighten the tip limit to 0.400 mm | 0 / 0 | All 19 prior front members lose support. AGES opens a review even though it has no replacement to offer. |
| F | Set the tip limit to 0.551 mm | 107 / 19 | The same 19 layouts remain on the front. AGES records `NO_ACTION`. |

The checks also cover duplicate deliveries, stale inputs, invalid units, altered cached values, interrupted calculations and attempts to write authority records. They establish numerical consistency and review behaviour for the synthetic study. Aircraft qualification, real supplier exchanges and the separate QAOA performance comparison fall outside this validation.

## A conditional prediction for reconsideration

The [read-only SQL projection](../experiments/21-50-windows/windows.sql) uses only A. Assume that the population, access checks, objective ordering and model are fixed. Scale every static load by the same factor λ between 1.00 and 1.15. For each of the 107 initially feasible layouts, define its upper limit U as the smaller of the displacement limit divided by initial displacement and the stress limit divided by initial stress. Define L as the greatest U among all its initial dominators, or zero when none exists.

**The layout belongs to the front precisely when L < λ ≤ U within this domain.** At the lower boundary the last dominator still qualifies. Once that dominator fails, a formerly dominated candidate can enter if it still meets the constraints. The [107 intervals](../experiments/21-50-windows/derived/windows.csv) include empty intervals. The [221 recalculated fronts](../experiments/21-50-windows/derived/sweep.csv) agree with the projection.

The implication for AGES is to preserve the **reason for exclusion**, the evidence supporting that reason and the conditions under which it should be checked again. The 921 case needs the identities of prior dominators. The 597 vibration case needs the response at all 31 required tones. Evidence that is sufficient for one question may fail to answer a different one.

This projection is a separate research result. CLDB 0.1.0 still requests a new solve for changed loads. Changing an objective, material, eligibility rule or comparison population invalidates the shortcut. For example, relaxing the displacement limit in B brings layout 341 back into contention from outside the 107. A production system would also need uncertainty bounds and a policy for margin erosion.
