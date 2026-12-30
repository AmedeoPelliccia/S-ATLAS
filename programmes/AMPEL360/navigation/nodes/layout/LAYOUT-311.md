[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 311 · G1

`AMPEL360/LAYOUT-311`

A rejected · B rejected · C rejected

### G1 layout

`1110110010` from R01 to R10. Ribs present · R01, R02, R03, R05, R06, R09. Mass **161.997 g**. Cost index **214.171**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.83808544 | -0.28808544 | 243.18304 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.83808544 | -0.18808544 | 243.18304 | 0 | tip deflection, nominal stress |
| C | Rejected | 0.96379826 | -0.41379826 | 279.66050 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c37e15d208eecde9a1501cf98c67259444c70bf452dbf425ad8bebf7d5369d6c`
- C · `455f3f68fcf2a1b4c6fb3982c28ab5628a25b72b58919d2d7ed520c34c876ed8`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
