# Lifecycle architecture

**Two design proposals for WD08 · 17 December 2026**

[System of Systems](../readme.md) · [WD07 technical specification](../Technical-Specification/S-ATLAS_Technical_Specification_WD07.md) · [Decision points](../Lifecycle-Business-Rules/S-ATLAS_Lifecycle_Decision_Points_WD07.csv)

Which evidence does the receiving team need before it can act? A stage profile defines the information the team can use. A subcycle protocol connects the activities. The receiving task determines which rules must run together.

| Proposal | Review question | Repeatable test |
| --- | --- | --- |
| [Lifecycle modules, protocols and APIs](S-ATLAS_WD08_Lifecycle_Modules_and_APIs.md) | Can two accepted inputs be used together? | [Compare a criterion across two deliveries](S-ATLAS_WD08_Lifecycle_Modules_and_APIs.md#4-check-a-shared-criterion) |
| [A lifecycle business rules checker](S-ATLAS_WD08_Lifecycle_Checker_Proposal.md) | Which findings can the team reuse after a policy change? | [Compare selective and complete replay](S-ATLAS_WD08_Lifecycle_Checker_Proposal.md#5-test-the-dependency-selection) |

The two notes extend the discussion in WD07. No programme decision is closed here. The test scripts work on a synthetic fixture. Operational services, model training and release decisions remain outside the scope of these proposals.
