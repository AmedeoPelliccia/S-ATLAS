[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 132 · G1

`AMPEL360/LAYOUT-132`

A rejected · B rejected · C rejected

### G1 layout

`0010000100` from R01 to R10. Ribs present · R03, R08. Mass **147.369 g**. Cost index **129.663**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.37698593 | -0.82698593 | 298.30553 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.37698593 | -0.72698593 | 298.30553 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.58353382 | -1.03353382 | 343.05136 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `80b0d656747a3ec0ab24e860333359a5aaa8ddbb28a7fff443d9ef554df3bb90`
- C · `d4c4d9a802a2d7a67ec31a171e4be7755a7a97981a96517abddf0f01238f963b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
