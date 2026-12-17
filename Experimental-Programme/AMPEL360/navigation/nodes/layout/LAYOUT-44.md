[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 44 · G1

`AMPEL360/LAYOUT-44`

A rejected · B rejected · C rejected

### G1 layout

`0011010000` from R01 to R10. Ribs present · R03, R04, R06. Mass **153.120 g**. Cost index **146.901**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.97212886 | -1.42212886 | 450.71114 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.97212886 | -1.32212886 | 450.71114 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.26794819 | -1.71794819 | 518.31782 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `05c528676b2a1edd725a65be6054143216e40b0a0adbffe1bcafb4fc3d348420`
- C · `103ace462341f7bb5a5cb97348c7f5db358425309324d0707e42fa108b19731b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
