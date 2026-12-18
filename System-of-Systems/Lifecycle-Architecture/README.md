# Lifecycle architecture

**Three design proposals for WD08 · 18 December 2026**

[System of Systems](../readme.md) · [WD07 technical specification](../Technical-Specification/S-ATLAS_Technical_Specification_WD07.md) · [Decision points](../Lifecycle-Business-Rules/S-ATLAS_Lifecycle_Decision_Points_WD07.csv)

Start with the [four lifecycle epochs](S-ATLAS_WD08_Lifecycle_Modules_and_APIs.md#11-four-lifecycle-epochs). Which result is the team producing, for which subject and configuration? Which evidence does the receiving team need before it can act? A stage profile defines the information the team can use. A subcycle protocol connects the activities. The receiving task determines which rules must run together.

| Proposal | Review question | Repeatable test |
| --- | --- | --- |
| [Lifecycle modules, protocols and APIs](S-ATLAS_WD08_Lifecycle_Modules_and_APIs.md) | Can two accepted inputs be used together? | [Compare a criterion across two deliveries](S-ATLAS_WD08_Lifecycle_Modules_and_APIs.md#4-check-a-shared-criterion) |
| [A lifecycle business rules checker](S-ATLAS_WD08_Lifecycle_Checker_Proposal.md) | Which findings can the team reuse after a policy change? | [Compare selective and complete replay](S-ATLAS_WD08_Lifecycle_Checker_Proposal.md#5-test-the-dependency-selection) |
| [Part 6 · Engineering Intelligence and Executable Skills](S-ATLAS_WD08_Part_6_Engineering_Intelligence.md) | Can a specialist help create a work product while preserving the original? | [Check the target, actual effect and protected properties](S-ATLAS_WD08_Part_6_Engineering_Intelligence.md#21-proposed-requirements) |

[Part 6](S-ATLAS_WD08_Part_6_Engineering_Intelligence.md) includes a [preview skill schema](preview-skill-0.2.schema.json) for one isolated design operation. Version 0.2 separates the dispatcher, adapter, validator and evidence projection. The [earlier 0.1 schema](preview-skill-0.1.schema.json) remains available for historical profiles. It distinguishes a scripted proposal from a model-backed one. The tool interface remains separate from the permissions and source identifiers controlled by the host.

### Documentation from design to delivery

The [documentation checks](Documentation_Readiness.md) apply the first proposal. Maintenance engineering and technical authoring begin in E1. The first check covers Configuration Zero and the planned first-flight aircraft. The second covers the complete applicable documentation for each individual delivery. [Run the synthetic cases](test_documentation.py) to see how a missing issue, a late change or a document for another aircraft affects the result.

These proposals leave the 34 WD07 decisions open. No operational service, training result or release is claimed.
