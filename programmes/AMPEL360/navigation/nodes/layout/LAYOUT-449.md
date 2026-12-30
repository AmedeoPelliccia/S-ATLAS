[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 449 · G1

`AMPEL360/LAYOUT-449`

A rejected · B rejected · C rejected

### G1 layout

`1000001110` from R01 to R10. Ribs present · R01, R07, R08, R09. Mass **152.081 g**. Cost index **169.226**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.60253990 | -1.05253990 | 352.04531 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.60253990 | -0.95253990 | 352.04531 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.84292089 | -1.29292089 | 404.85210 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `a2db8da3c2d8d98b25415120cf671bb6c9514211913f95ca1dcc9d85f7a029d5`
- C · `4c6ad83b601bf9f3bc1222d5e9ce0c73aa7eaae60d47db2c7a949c0336c116cc`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
