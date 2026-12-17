[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 217 · G1

`AMPEL360/LAYOUT-217`

A rejected · B rejected · C rejected

### G1 layout

`1001101100` from R01 to R10. Ribs present · R01, R04, R05, R07, R08. Mass **158.089 g**. Cost index **190.131**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.86373055 | -0.31373055 | 296.58209 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.86373055 | -0.21373055 | 296.58209 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.99329014 | -0.44329014 | 341.06940 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `bbd6c7220d0b798a2d2cc4b6158f082c78c893976073ab0c42b7ebb88df1c3c5`
- C · `6e1ed57959fc555cf02d21847b2a6d05f5871e215c903775f13ad602ad22c6e7`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
