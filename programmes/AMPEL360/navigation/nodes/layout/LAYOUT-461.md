[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 461 · G1

`AMPEL360/LAYOUT-461`

A rejected · B rejected · C rejected

### G1 layout

`1011001110` from R01 to R10. Ribs present · R01, R03, R04, R07, R08, R09. Mass **160.501 g**. Cost index **208.199**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.75018431 | -0.20018431 | 234.79654 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.75018431 | -0.10018431 | 234.79654 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 0.86271195 | -0.31271195 | 270.01603 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `4e69b817b4fe9afb6c1db17c7eddd16e61092dd0feacaed942edbed4ac069f3c`
- C · `bbcca16c99e8cfc0b2043f95ff7c227a93d44521b3d5fde420e9f6b068528fdd`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
