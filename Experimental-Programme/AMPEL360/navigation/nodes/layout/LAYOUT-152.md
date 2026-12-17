[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 152 · G1

`AMPEL360/LAYOUT-152`

A rejected · B rejected · C rejected

### G1 layout

`0001100100` from R01 to R10. Ribs present · R04, R05, R08. Mass **152.020 g**. Cost index **140.686**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.05655587 | -0.50655587 | 305.99949 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.05655587 | -0.40655587 | 305.99949 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.21503925 | -0.66503925 | 351.89941 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `a763f190e9d0ea758ffbfdef13668d98567b23fd3e69d9fc7dfb23c4d280f4db`
- C · `78b95db1c52b8d1203ddcc089243a30aad5082934d1ba397cef582753aca9347`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
