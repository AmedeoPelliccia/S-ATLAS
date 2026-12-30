[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 227 · G1

`AMPEL360/LAYOUT-227`

A rejected · B rejected · C rejected

### G1 layout

`1100011100` from R01 to R10. Ribs present · R01, R02, R06, R07, R08. Mass **160.237 g**. Cost index **178.527**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.16923669 | -0.61923669 | 297.95565 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.16923669 | -0.51923669 | 297.95565 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.34462219 | -0.79462219 | 342.64899 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `0c550c3bc9415dc509192b54cc9ffe729530fabf9f79b320198996fc21b1dfed`
- C · `88474e667c33fd4a0dca2d5926df1751fec4a8f43de70919822964149e53d535`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
