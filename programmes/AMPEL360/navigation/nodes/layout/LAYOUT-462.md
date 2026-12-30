[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 462 · G1

`AMPEL360/LAYOUT-462`

A rejected · B rejected · C rejected

### G1 layout

`0111001110` from R01 to R10. Ribs present · R02, R03, R04, R07, R08, R09. Mass **162.388 g**. Cost index **192.425**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.74783152 | -0.19783152 | 235.91829 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.74783152 | -0.09783152 | 235.91829 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 0.86000625 | -0.31000625 | 271.30604 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `4c96bbfb3f39d5036c3c42c0f0e5f29314c492c00a7cd87e2762d4f28e750f5a`
- C · `e70d93db1c42c43d7d14db5b5c4e03f4229972a55012364cee0cf7761fe3ccf2`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
