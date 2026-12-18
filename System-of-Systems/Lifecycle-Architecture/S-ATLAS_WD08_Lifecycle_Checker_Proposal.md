# S-ATLAS · A lifecycle business rules checker

**Design proposal for WD08 · 17 December 2026 · Open for review**

[Lifecycle architecture](README.md) · [Part 6 · Executable skills](S-ATLAS_WD08_Part_6_Engineering_Intelligence.md) · [WD07 technical specification](../Technical-Specification/S-ATLAS_Technical_Specification_WD07.md)

A receiver needs to know which work can proceed, which evidence is missing and which decision belongs to another role. A checker should answer all three questions for the exact configuration in hand.

**Proposed requirement.** For each intended use, the programme shall define the evidence sources, permitted operations, applicable rules, receiving task and accountable authority. When an input changes, the checker shall identify the affected work and justify each reused finding. Incremental evaluation shall reproduce the findings of a complete evaluation under the same frozen inputs and rules. A learned model may propose an interpretation. Its output shall remain distinguishable from an authoritative fact, an executed check and a disposition.

## 1. What S-ATLAS adds

S1000D Issue 7, Chapter 7.9, §§2.1–2.2 describes translating BREX rules for the checker, applying them to content and checking relevant rules throughout a layered hierarchy. The two steps describe processing. They do not fix the number of databases, gates or software components.

In S-ATLAS the same source revision can serve several tasks. A design engineer may need a geometry representation, a station technician a work instruction and a delegated authority the evidence supporting a decision. A separate assessment binds each use to the applicable source revisions, circumstances and permissions.

The unit of specialisation is the **receiving task within a lifecycle activity**. A programme can implement the same contract with deterministic tools, learned specialists or a combination. A single shared model with task-specific tools and views is a reasonable starting point. Separate weights require evidence that they improve the intended task.

Issue 7 is the informative source for this discussion. Each programme must identify its adopted issue and the decision register that applies to its deliverables. This reference leaves that choice open.

## 2. Configure the receiving task

| Component | Task and boundary |
| --- | --- |
| Orchestrator | Resolve the contract, recipient, KAM revisions, TCNs and applicability. Freeze the required gates, source permissions and tools before invoking a specialist. Record every attempt. |
| Memory | Resolve authoritative KAMs in the domain SSOT and bindings in the configuration register. Retrieve prior alternatives and outcomes from the CLDB with provenance and access restrictions. Consult the CSDB for authorised publication objects. Index entries carry no approval authority. |
| Specialist agent | Use an authorised model or engineering tool for a bounded task. Return a proposed claim, exact references, assumptions and unresolved questions. Abstain when the evidence cannot resolve a claim. |
| Validator | Resolve the proposed operands against controlled sources. Run the fixed L-BREX checks and relevant engineering checks. Preserve separate missing, invalid and failed findings. A missing mandatory input cannot be replaced by model confidence. |
| Accountable role | Accept or hold a delivery, assess the engineering result or issue a scoped disposition according to recorded delegation. Each act has its own record. |

Where agents disagree, retain both claims and compare their source evidence. Refer unresolved interpretation to the named owner. A majority of model responses cannot establish a controlled fact.

### Examples by activity

Each row names a candidate specialist task. The third column describes an independent test for the receiving role. The programme decides where a learned model earns its cost.

| Activity | Candidate assistance | Independent control or evidence |
| --- | --- | --- |
| CPT · Concept | Identify unstated operating conditions in a need | Owner confirms mission scope and unresolved assumptions. |
| REQ · Requirements | Propose measurable criteria and trace links | Verify each target, unit, condition and revision against the approved requirement. |
| ARC · Architecture | Identify likely interface dependencies | Check occurrence, allocation and interface identity in the system model. |
| DES · Design | Suggest the applicable geometry view and attachment references | Resolve the exact occurrence, datums, export settings and load path independently of assembly membership. |
| ANA · Analysis | Flag inconsistent model assumptions or loads | Reproduce the input mapping and check results with the agreed solver or reference case. |
| VER · Verification | Distinguish predictions, observations and gaps in coverage | Reconcile method, article, sensor, metric and limits before comparing values. |
| CMP · Compliance review | Assemble evidence for each claim and identify gaps | The responsible reviewer verifies applicability, accepted method and unresolved findings. |
| REL · Release | Summarise affected items and scope restrictions | Verify the signer's delegation and the exact disposition. The agent cannot grant release. |
| MFG · Industrialisation | Propose planning dependencies and inspection characteristics | Compare the plan with the effective definition and permitted use. |
| PRD · Production | Reconcile work records and highlight deviations | Check serial, lot, route, inspection evidence and deviations against the plan. |
| FAL · Assembly | Flag disagreement between planned and recorded installations | Resolve occurrence, actual work and remaining inspection prerequisites. |
| PUB · Publication intake | Propose affected claims and editorial objects | Check source bindings, effectivity and rights. Record intake separately from publication release. |

## 3. Treat three kinds of change separately

1. **Memory.** When retention is permitted, index the new event and its context. Retain the distinction between an approved source, a rejected alternative and an unresolved suggestion.
2. **Evaluation.** Follow the affected dependencies from a changed rule, KAM revision, selector, tool or context to its users. Check both former and newly applicable scopes. Retain the reason for reuse. If the dependency record is incomplete, expand the check to the full relevant population or withhold the use. Preserve existing receipts.
3. **Learning.** Curate eligible examples offline under a separate training authorisation. An engineering decision alone does not authorise training. Evaluate a candidate model against the previous version before any change in service. Keep the approved model fixed during a run.

**Replay boundary.** Freeze exact model output, cited sources, retrieval results, model and prompt versions, tool settings, evidence, selection and policy. Recheck a saved proposal without generating it again. A new inference receives a new attempt identity. If the product definition or use changes, apply the CEP and TCN rules in WD07 §4.2.

## 4. Size and train against the actual task

Start with the least costly implementation that can meet the task criteria. Compare the deterministic baseline, shared model with controlled retrieval, and a specialised model or adapter on the same held-out cases. Set thresholds before testing. Measure missed prohibitions, unsupported claims, recall of distinct findings, correctness of evidence links, successful work by the receiver, review minutes, latency and resource consumption. Report each task separately.

Use the evidence class, controlled references, correct reasoning for each finding, permissible next action and adjudication as distinct labels. Label a valid adverse prediction separately from its receipt. Keep unresolved proposals out of the verified labels. Group retries, corrections and close configuration relatives together when splitting training and evaluation. Reserve later changes and independent configurations for testing. Check earlier tasks for regression and retain a rollback path.

The WD07 synthetic cases support conformance and regression tests. They provide no estimate of the training volume or model size required for operational use.

## 5. Test the dependency selection

For a proposed rule revision with unchanged gate membership, find each attempt that used the rule. Re-evaluate the selected attempts and retain the prior results for the others. Compare that combined set against a complete run using the revised policy. Equality must include every finding and its evidence. A hold may persist while its reasons change.

As a negative control, retain an outdated finding for a case that stays on hold. The comparison must detect the stale reason even if every final state agrees. The [module and API proposal](S-ATLAS_WD08_Lifecycle_Modules_and_APIs.md) describes how the lifecycle task constrains the use of those results.

## References

S1000D Issue 7, Chapter 7.9, data module `S1000D-A-30-20-0000-00A-024G-D`, §§2.1–2.2. S-ATLAS WD07 §§4.2, 5.3, 6.5–6.8 and 8.1–8.3. The proposal develops SAT-DP-023, 024, 026, 028 and 031–034. No programme decision is closed by this note.
