[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 696 · G1

`AMPEL360/LAYOUT-696`

A rejected · B rejected · C rejected

### G1 layout

`0001110101` from R01 to R10. Ribs present · R04, R05, R06, R08, R10. Mass **159.855 g**. Cost index **157.779**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.62435789 | -0.07435789 | 247.62016 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.62435789 | 0.02564211 | 247.62016 | 0 | nominal stress |
| C | Rejected | 0.71801157 | -0.16801157 | 284.76319 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e7086f78984e8605abdbd0b9a1d4707b87d31430200403db7fb5a6a46b347263`
- C · `26c85c28901aaaf39e4b11bea202bd1c1631e1ae9722e4d917abef9eab1cf829`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
