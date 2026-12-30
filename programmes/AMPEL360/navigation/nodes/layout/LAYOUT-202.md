[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 202 · G1

`AMPEL360/LAYOUT-202`

A rejected · B rejected · C rejected

### G1 layout

`0101001100` from R01 to R10. Ribs present · R02, R04, R07, R08. Mass **157.171 g**. Cost index **147.034**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.15648808 | -0.60648808 | 287.05959 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.15648808 | -0.50648808 | 287.05959 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.32996129 | -0.77996129 | 330.11853 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `553fe8aca64bdea7c37db2d4ba972c3d213d71e356dbb644467d07bb32eced8a`
- C · `fb79ca5ac337c866ca730c70294b091edfcfbd980face38eabb6c2c9550fa5f5`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
