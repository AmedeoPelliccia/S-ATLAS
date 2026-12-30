[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 401 · G1

`AMPEL360/LAYOUT-401`

A rejected · B rejected · C rejected

### G1 layout

`1000100110` from R01 to R10. Ribs present · R01, R05, R08, R09. Mass **152.511 g**. Cost index **171.005**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.84773271 | -0.29773271 | 231.67047 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.84773271 | -0.19773271 | 231.67047 | 0 | tip deflection, nominal stress |
| C | Rejected | 0.97489261 | -0.42489261 | 266.42104 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `443c31acf1a94bbbe77ca9e64615f65fae4d4e6ea174abd6df4dc73496fcd64f`
- C · `b66d2ccf53c14e3ec53d44dd0206950e323cb23ed098de32e47daeaf7d0c1124`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
