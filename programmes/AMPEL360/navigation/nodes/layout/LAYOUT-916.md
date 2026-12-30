[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 916 · G1

`AMPEL360/LAYOUT-916`

A rejected · B rejected · C rejected

### G1 layout

`0010100111` from R01 to R10. Ribs present · R03, R05, R08, R09, R10. Mass **155.435 g**. Cost index **176.906**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.61860598 | -0.06860598 | 249.20324 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.61860598 | 0.03139402 | 249.20324 | 0 | nominal stress |
| C | Rejected | 0.71139687 | -0.16139687 | 286.58373 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `19f9e2a2d80a9031825a3527fd9f41d65dc3a9154124648a1f1f913c4d55bcbe`
- C · `08496b55ae710647d1f4e1157143d551c1c3279289ab4a35140f4a2a36118208`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
