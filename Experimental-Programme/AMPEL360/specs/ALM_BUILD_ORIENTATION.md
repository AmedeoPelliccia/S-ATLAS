# Proposed build-orientation exchange test

[AMPEL360](../README.md) · [Reproduction guide](../docs/REPRODUCE.md)

**Status** · Research specification. The 1,024-layout study concerns a discrete frame. It has no additive-manufacturing process qualification.

## Topology optimisation for Additive Layer Manufacturing (ALM)

Start with a conventionally manufactured bracket. Freeze the attachment interfaces, keep-out zones and load cases. Use a density-based topology optimiser to explore load paths, then reconstruct the candidate in CAD. Check minimum feature size, build orientation, support removal, machining allowances and access for inspection.

**Compare the finished installations.** Include fasteners and any local reinforcement in installed mass. Account for sacrificial supports, rejected builds and post-processing in production waste, energy and cost. Reanalyse the finished geometry using material properties appropriate to the process and orientation. Report the lowest verified mass found within the stated search space, together with open test and qualification needs.

A [published bracket study](https://www.mdpi.com/2076-3417/13/24/13218) illustrates numerical and physical comparison. [EASA CM-S-008, Issue 04](https://www.easa.europa.eu/sites/default/files/dfu/cm-s-008_issue-04_final-tracked.pdf) provides context for assessing the manufacturing process and application.

## Proposed exchange test for build orientation

Link each candidate to its load cases, material and process revisions, solver settings, CAD geometry, verification evidence and decision record. Change the build orientation while holding nominal geometry constant. The system should flag affected material assumptions, fatigue evidence and inspection plans, follow dependencies into publication planning and leave unrelated cabin-control records unchanged.

| Case | Expected receiver action |
| --- | --- |
| Same orientation and complete evidence | Resolve geometry and manufacturing revisions and keep the evidence in scope |
| New orientation, same nominal geometry | Identify affected properties, analyses, test evidence and dependent records for review |
| Independent cabin-control record | Preserve revision and applicability if its dependencies remain unchanged |

Retain the build coordinate frame, transformation to the part, process specification, material batch, post-processing, support strategy and evidence for the relevant loading directions. Repeat the comparison against the finished installation using the [lifecycle objectives](../docs/SUSTAINABILITY_AND_MDO.md).
