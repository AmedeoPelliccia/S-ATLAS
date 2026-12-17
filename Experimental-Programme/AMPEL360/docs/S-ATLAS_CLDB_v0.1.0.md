[Report index](REPORTS.md) · [PDF edition](S-ATLAS_CLDB_v0.1.0.pdf)

# S-ATLAS / AGES · CLDB 0.1.0

**Schema and validation results for 21-50**

SNS 21-50 / G1 · Synthetic study · 16 December 2026

## 01 · Results — When a previous choice becomes useful again

The Common Latent Database (CLDB) preserves links between alternatives, calculations and the reasons for a choice. AGES uses these links to propose a review when the context changes.

### Validation outcome · 50 checks passed

The new engine reconstructed the three Pareto fronts from experiment `AGES-21-50-001`. All 3,072 verdicts, including reasons for rejection, match the archive. Two proposals await review. **No configuration transition has been ratified.**

### The same 1,024 brackets in three scenarios

| Case | Limit | Loads | Feasible | Pareto | Lightest layout (ID / mass) |
|:---|---:|---:|---:|---:|---:|
| A | 0.550 mm | 100% | 107 | 19 | 597 / 155.689 g |
| B | 0.650 mm | 100% | 108 | 20 | 341 / 154.287 g |
| C | 0.550 mm | 115% | 38 | 5 | 869 / 159.318 g |

The Pareto front comprises the feasible configurations for which reducing mass requires an increase in the cost index, or vice versa. B and C are independent variations of A.

### Two reasons to reopen an assessment

**B · The threshold changes. Reuse the physical responses.**

Layout 341 has a displacement of 0.55579 mm. It exceeded the previous limit by 0.00579 mm. Under the hypothetical 0.650 mm limit, it becomes the lightest feasible layout. The purpose of varying the threshold was to test the sensitivity of the result.

**C · The loads change. Recalculate all responses.**

A 15% load increase rules out all 19 solutions on the former front. Five previously dominated alternatives take their place. The lightest is 869, with a nominal displacement margin of just 0.00060 mm.

### Why had 869 been set aside?

In A, 21 alternatives were at least as good on both objectives and better on at least one. Eleven of them were on the front. Under the new loads, 869 becomes the lightest of the 38 feasible layouts. Its geometry remains unchanged.

### Why keep negative results?

Had the database retained only the winners in A, it could not have identified any of the five solutions on the new front. The CLDB preserves previous results together with the conditions under which they were valid.

> This synthetic study uses a planar frame. Cost and access are assumptions. Validation covers the schema and numerical reproducibility. Manufacturability and airworthiness remain open questions.

## 02 · Information model — Which data can change a decision?

The product configuration and the history of the alternatives follow separate paths. A review proposal can link them. Changing the product requires an authorised decision.

### Assessment dependencies

```mermaid
flowchart TD
    G["Alternative and geometry"] --> R["Physical response"]
    C["Physical context"] --> R
    R --> V["Assessment"]
    A["Rule and population"] --> V
```

| Object | Contents | Depends on |
|:---|:---|:---|
| Alternative | ID and geometry | — |
| Physical context | Loads, model, units | — |
| Rule and population | Constraints, objectives and candidate set | — |
| Physical response | Result and evidence digest | Alternative and physical context |
| Assessment | Rejected, dominated or on the Pareto front | Physical response, rule and population |

### Schema relationships

| Object | Relationship in the schema | Verified example |
|:---|:---|:---|
| Event | `change_event` links the new revision, parent and scope. | B and C derive from A. These are study scenarios, with no change to any aircraft. |
| Geometry and response | `candidate` and `physical_context` identify each `response`. | Two physical contexts yield 2,048 responses. B reuses the responses from A. |
| Rule and candidate set | `assessment_rule` and `population` remain independent. | A and C share a rule. D changes only the population. |
| Assessment | `assessment` references the response and comparison group. | `dominance` retains all 7,672 dominance relationships across the three scenarios. |
| Proposal | `proposal` and `subject` link the review to the alternatives. | B proposes one addition. C proposes five additions and flags 19 removals. |
| Product history | `disposition_ref` and `transition_ref` point to external authorities. | The configuration, decision and transition tables are empty. |

### Boundary between the CLDB and the CSDB

The CLDB indexes experience and references to controlled data. The Common Source Data Base (CSDB) governs publication objects. The prototype uses local files and does not write to engineering or publication systems.

## 03 · Reactivation — How AGES reopens a decision

AGES stands for Artificial General Evolutive System. In version 0.1.0, an operator starts a scan. AGES then processes local events autonomously up to the point of proposing a review.

1. **Identify the change.** Compare scope, applicability and the previous revision. Receiving the same event twice produces a single proposal even if the message ID changes.
2. **Check the evidence.** Verify the role, sources, digests, units and delegated limits. If data are ambiguous or missing, suspend the assessment and record the reason. Unrelated events remain outside the scope.
3. **Decide whether to reuse or recalculate.** A threshold change alone leaves responses valid. A new load factor within the permitted range triggers recalculation. An unregistered material revision requires a check.
4. **Compare the alternatives again.** Apply the constraints and rebuild dominance relationships over the entire eligible set. If both objectives are equal, neither solution dominates the other.
5. **Prepare the review.** Retain both verdicts. If front membership changes, prepare a proposal for the reviewer. Otherwise record why no proposal is needed.

### Three further tests relative to scenario A

| Variation | Feasible / front | Observed response |
|:---|---:|:---|
| **D** Exclude 597 | 106 / 19 | 405 joins and 597 leaves. The front changes membership while retaining the same number of points. |
| **E** Limit of 0.400 mm | 0 / 0 | All 19 solutions lose their supporting evidence. Review starts even without replacements. |
| **F** Limit of 0.551 mm | 107 / 19 | The front remains unchanged. The system records `NO_ACTION` without duplicating a proposal. |

### Explicit limitation of the rule

The pilot uses front membership as its review criterion. An actual programme must also monitor shrinking margins and the validity of tests, even when every alternative retains its position.

## 04 · Evidence — How to verify the result

A second solver assembles the frame using an independent formulation and solves the three load cases. The comparison with the archive takes place after calculation and covers every ID.

### Maximum difference across 2,048 responses

| Quantity | Maximum absolute difference | Comparison tolerance |
|:---|---:|---:|
| Mass | 2.84e-14 g | 1e-09 g |
| Cost index | 5.68e-14 | 1e-09 |
| Displacement | 8.31e-13 mm | 1e-08 mm |
| Nominal stress | 1.06e-10 MPa | 1e-06 MPa |
| Blocked openings | 0 | 0 |

These tolerances apply only to numerical comparisons. Manufacturing tolerances are outside this test. All verdicts and reasons for rejection match the original study.

### Repeatable checks

1. **Integrity and reconstruction.** The test rebuilds the database in a temporary directory and compares logical table digests. It checks foreign keys, altered responses, incomplete events and concurrent replays.
2. **Suspension and recovery.** A simulated interruption rolls back partial writes and records the reason. When processing resumes, the event produces exactly one proposal. The reader rejects write attempts.
3. **Retrievable results.** The CSV files report 3,072 assessments, 75 status changes and 25 items for review. The two JSON proposals link results to criteria, sources and competing alternatives.

### Reproducing the results from the extracted package

Open [demonstrators/cldb](../demonstrators/cldb/) in the programme directory and run the following commands.

```bash
python ages_cldb.py history --id 869
python ages_cldb.py review --scenario C
python validate.py
```

Use Python 3.10+ and SQLite 3.38+ with JSON functions. See the [CLDB guide](../demonstrators/cldb/README.md) for full instructions. Digests identify changes relative to the stored data. Production use requires authenticated identities and protected sources.
