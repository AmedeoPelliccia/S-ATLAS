# S-ATLAS · Common Latent Database

**CLDB 0.1.0 · Reference implementation · 16 December 2026**  
**AGES** stands for *Artificial General Evolutive System*. The first implementation tests the information objects, relationships and five reactivation rules from the S-ATLAS README v5 against the synthetic cooling pack mounting bracket (SNS 21-50).

A candidate is stable across analyses. Its physical response depends on a context. Its assessment also depends on a rule and comparison population. A change to any of these can alter the decision. An analytical scenario is separate from the product configuration history.

[Read the validation report](../../docs/S-ATLAS_CLDB_v0.1.0.md) · [PDF edition](S-ATLAS_CLDB_v0.1.0.pdf)

## Run locally

Extract the complete archive. Use Python 3.10+ and SQLite 3.38+ with JSON functions. The recorded run used CPython 3.13.2 and SQLite 3.45.3 on Windows. The standard library suffices. Commands assume the extracted directory is current. No server, network or installation is required.

```sh
python ages_cldb.py inspect
python ages_cldb.py history --id 869
python ages_cldb.py review --scenario C
python validate.py
```

The packaged database is CLDB_21-50_v0.1.0.sqlite. The application opens it read-only for inspection. To create a separate working snapshot and test the event inbox, select a new filename.

```sh
python ages_cldb.py build --db trial.sqlite
python ages_cldb.py apply --db trial.sqlite --event events/D.json
python ages_cldb.py scan --db trial.sqlite --folder events
python ages_cldb.py inspect --db trial.sqlite
python ages_cldb.py scan --db trial.sqlite --folder events
```

Build initialises an empty database from the DDL and evaluates A, B and C. D triggers one new review. The first scan then processes E and F. Replay of existing notifications returns REPLAY. The second scan should return REPLAY for all six. Scan makes one pass in filename order. A dependent event that arrives first is held until its parent exists and the event is re-delivered. The process ends after each command. No background service runs.

To use SQL directly, open the snapshot read-only and run queries.sql. CLDB_schema_v0.1.0.sql creates an **empty** structure in a fresh database. Use the Python build command for an executable profile with populated identities and evidence. The DDL sets foreign keys and recursive triggers for its own connection. Enable both on every subsequent writing connection.

## Design contract

The authoritative data for this experiment are frozen model, plan, policy, event snapshots and solver revisions. The local index is disposable. Retain the source material, the input lock, event history and the evidence of any real authority decision outside the index. New revisions never erase the old explanation. Production publication records would remain under the control of the CSDB (Common Source Data Base). There is no live engineering, PLM or CSDB connector.

| Object | Tables | Identity and relationship |
| --- | --- | --- |
| Scope and source | scope, source_revision, dependency | System, SNS, applicability and reviewer. Dependencies connect a scope to each immutable input, policy, solver, evaluator or schema revision. |
| Candidate | candidate | Composite key of scope and local ID. The G1 design key preserves the ten rib choices. R01 is the leftmost printed bit and has value 1. |
| Physical context | physical_context | Hash of scope, applicability, units, model digest, solver digest and load multiplier. The G1 model includes processing assumptions. This deliberately conservative key may recompute more than strictly necessary. |
| Response | response | One row per scope, context and candidate. The digest covers all three and the computed quantities. Its reuse is independent of the tip threshold. |
| Criteria and population | assessment_rule, population, member | The rule digest binds thresholds, objectives, access criteria and evaluator. The population digest binds the sorted candidate set within a scope. Population and rule are distinct from physics. |
| Trigger and provenance | change_event, delivery, gate_log | The parent revision must exist in the same scope. The canonical event hash excludes transport identity. An alternate delivery may refer to the same event. Failed gates leave a reason and a digest. |
| Evaluation | evaluation | One run per accepted scenario binds exactly one context, one rule and one population to an event. |
| Assessment | assessment, dominance | One verdict per member. Composite foreign keys enforce context, membership and candidate links. Strict dominance links each better feasible option to each worse one. |
| Proposal | proposal, subject | One proposed review per affected evaluation, with one subject per entering or departing layout and a reviewer role. A proposal always has zero write-back. |
| Authority references | configuration_ref, disposition_ref, transition_ref | Reserved for externally governed records. An accepted disposition, separate external evidence, predecessor, successor, effective date and applicability are required for a transition. All three tables are empty in the pilot. |

The reusable concepts are implemented as SQLite STRICT tables. The current driver supports one profile and one scope per database. The projection bracket assumes exactly the metrics of G1. Other systems need a versioned profile, units, eligibility checks and evaluator. The six views are trace, change_set, reactivated, scenario_summary, review_queue and bracket. The dictionary and foreign key exports in reports describe all columns and composite relationships.

### Five rules in operation

1. **Identify.** A delivery supplies a message ID and a complete revision. A valid event is scoped by applicability, model revision and parent. A transaction uses BEGIN IMMEDIATE. Two concurrent deliveries cannot commit duplicate proposals. An identical semantic replay with different formatting of numeric values is recognised. A changed payload reusing a registered message or revision is held.
2. **Check.** Verify the local delegation, dependencies, input digests, units, model, population, parent and cached evidence. Reject ambiguous JSON. Missing, stale, unauthorised or contradictory evidence yields HOLD and a logged reason. Unrelated scopes yield OUT_OF_SCOPE. No assessment is committed on a failed gate.
3. **Reuse or solve.** A known physical key permits reuse of its 1,024 responses. A new supported load factor invokes the local independent frame solver. A new material, solver or model revision outside the locked study requires requalification of the input set and a separate build. Changing the source file in place stops processing.
4. **Reassess.** Test displacement, nominal stress and access before minimising mass and a dimensionless cost index. Compare all eligible pairs. Ties are retained. The whole front is rebuilt even when only the population changes.
5. **Route.** Compare front membership with the parent. REACTIVATED means previously rejected or dominated. NEW_OPTION means newly in the comparison. LOST_SUPPORT marks a former front member that leaves it while still in the population. REMOVED marks a former front member excluded from the population. Any entry or departure yields PROPOSED. An unchanged front yields NO_ACTION and retains the new evidence. This pilot tracks the set of trade-offs. A production programme would separately monitor changes in margins, operational limits and existing claims even for an unchanged front.

The first run yields REFERENCE. Event replay is idempotent. HOLD requires resolving the recorded problem before retrying. A status of PROPOSED is a request for review. Review routing ends at a local queue, with no external message, approval or product update.

### Event contract

Use events/D.json as an example. The exact envelope fields are message_id and change. IDs for scenario, revision and delivery are bounded strings. Change carries scope, applicability, scenario, parent, old_revision, new_revision, model_revision, units, tip_mm, stress_MPa, load_factor and exclude. Exclusion is a sorted, unique list of local IDs. Only A may lack a parent. Revision labels identify analytical inputs, never aircraft baselines.

The demonstration policy permits the G1 model only, nominal stress threshold 140 MPa, a displacement limit from 0.400 to 0.650 mm and a load factor from 1.00 to 1.15. It allows up to 1,024 candidates. These are local experimental boundaries chosen for the tests. They do not establish aircraft limits. To try another case, copy D outside the original events directory, give it new message, scenario and revision IDs, then vary the threshold, load factor or comparison set inside those boundaries and use apply on a working copy.

## Evidence and validation

The original experiment AGES-21-50-001 is the comparison target. The build reads the original model and plan, local policy and event notifications. It does not import historical verdicts or the former SQLite index. The test suite compares freshly calculated results to the archived outputs, including every exclusion reason and dominance witnesses for the reactivated designs.

| Case | Intervention relative to A | Response task | Feasible / front | Review |
| --- | --- | --- | --- | --- |
| A | 0.550 mm, 100% loads | Solve | 107 / 19 | Reference |
| B | 0.650 mm | Reuse | 108 / 20 | 341 returns |
| C | Loads at 115% | Solve | 38 / 5 | 869, 921, 918, 937 and 922 return. All 19 prior front members lose support. |
| D | Exclude 597 only | Reuse | 106 / 19 | 405 replaces 597 |
| E | 0.400 mm | Reuse | 0 / 0 | All 19 lose support, no entrant |
| F | 0.551 mm | Reuse | 107 / 19 | No change to front membership |

Only A, B and C are in the packaged snapshot. D, E and F are new counterfactual tests run in temporary copies. In D the front size is unchanged although its membership changes. This is why a count alone is insufficient.

- **reports/validation.json** lists 50 checks, numerical tolerances, reconstruction digest and additional scenario results. Use python validate.py --json for a fresh report on stdout. Tests mutate temporary databases only.
- **reports/assessments.csv** contains the 3,072 assessments with evidence digests. **delta.csv** records all 75 verdict changes. **review_queue.csv** records the 25 subjects requiring review. Fifty dominated layouts become infeasible in C without leaving the original front, since they were never on it.
- **reports/proposal_B.json** and **proposal_C.json** bind each subject to previous and new responses, verdicts, decision rules, populations, source hashes and prior front dominators. The proposal hash is an integrity aid.
- **evidence/results/** and **reference/** are a subset of the archived evidence. The old SHA256.txt lists the original experiment, including items outside this package. The manifest at the root covers this CLDB package. The English AGES archive has its own manifest for the translated README, generator and report. The input archive SHA-256 was eb6de63d5b3efa070d05ad5b4e242fd7e4625de1cbc19ad9ab24388826b70deb.
- **oracle.py** independently assembles the synthetic planar beam model and uses banded Cholesky. No original solver code is imported. Run python oracle.py evidence for a separate numerical comparison. Check tolerances by quantity in the JSON report. Reproducing the logical digest requires identical numeric results and file bytes. Keep original line endings and encoding.

## Limits of the demonstration

This release validates data relationships, review logic and numerical agreement under the original assumptions. It does not verify physical behaviour, production suitability, aircraft performance or certification. The QAOA experiment is outside the present validation. Selection uses the complete enumerated family.

SHA-256 detects drift relative to the retained lock. It does not authenticate the publisher. The application role is a local simulation. SQLite triggers, read-only connections and the application authorizer are not a security boundary against a file owner. Real deployment requires authenticated identities, protected evidence, source-specific access policy, externally signed decisions, event retention, controlled migration and verification of the deployed tools. The reserved authority tables describe an interface. No live authority import or autonomous ratification is implemented.

