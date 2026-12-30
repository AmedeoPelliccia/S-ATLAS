[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 500 · G1

`AMPEL360/LAYOUT-500`

A rejected · B rejected · C rejected

### G1 layout

`0010111110` from R01 to R10. Ribs present · R03, R05, R06, R07, R08, R09. Mass **158.984 g**. Cost index **205.213**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.58777314 | -0.03777314 | 250.07174 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.58777314 | 0.06222686 | 250.07174 | 1 | nominal stress, access |
| C | Rejected | 0.67593911 | -0.12593911 | 287.58251 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c9044e11d82b54a0df4f1da5267715b3c9a7429f3ddfcd0358bdbbaa1963cfe0`
- C · `d746372191da85ecc94f96fd5a8b0b19602d054d031177d7f3938b8cf2d61ff5`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
