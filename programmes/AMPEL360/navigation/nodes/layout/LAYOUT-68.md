[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 68 · G1

`AMPEL360/LAYOUT-68`

A rejected · B rejected · C rejected

### G1 layout

`0010001000` from R01 to R10. Ribs present · R03, R07. Mass **145.858 g**. Cost index **139.681**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.42194862 | -0.87194862 | 302.81806 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.42194862 | -0.77194862 | 302.81806 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.63524091 | -1.08524091 | 348.24077 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6709bb0b3dcc754d34eefcb78247043e87b5eb4c93b2972f3584e3759e1dd1f0`
- C · `cece76497f0fc3d505dcabb38b81a0761be656a78b29d9451d19d3870937d4af`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
