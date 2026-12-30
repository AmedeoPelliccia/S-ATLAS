[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 900 · G1

`AMPEL360/LAYOUT-900`

A rejected · B rejected · C rejected

### G1 layout

`0010000111` from R01 to R10. Ribs present · R03, R08, R09, R10. Mass **152.630 g**. Cost index **154.582**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.95520019 | -0.40520019 | 242.99603 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.95520019 | -0.30520019 | 242.99603 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.09848022 | -0.54848022 | 279.44544 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `665ee5c46c59bd63495e1cae4a8747f09963a0cf03bbdd6c6043c4677f39bc33`
- C · `b4fd5e55feb10c07b3bef4b14b80ddc4fb622880ed4b9d8f7bd3a0e1794c6e59`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
