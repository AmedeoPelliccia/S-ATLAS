[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 1001 · G1

`AMPEL360/LAYOUT-1001`

A rejected · B rejected · C rejected

### G1 layout

`1001011111` from R01 to R10. Ribs present · R01, R04, R06, R07, R08, R09, R10. Mass **165.049 g**. Cost index **203.155**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.43940343 | 0.11059657 | 88.45332 | 1 | access |
| B | Rejected | 0.43940343 | 0.21059657 | 88.45332 | 1 | access |
| C | Rejected | 0.50531395 | 0.04468605 | 101.72131 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `9fdf32ef30ad17816ae432acdc7d383e5da81957221d50eeed938eae7e4225d7`
- C · `08ed0c2fea2a1011d8fa751a07478a192bf35f8aea2f9e633109dc88d141f94d`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
