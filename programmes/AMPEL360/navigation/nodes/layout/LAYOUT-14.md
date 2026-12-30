[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 14 · G1

`AMPEL360/LAYOUT-14`

A rejected · B rejected · C rejected

### G1 layout

`0111000000` from R01 to R10. Ribs present · R02, R03, R04. Mass **154.197 g**. Cost index **149.601**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.86939882 | -2.31939882 | 532.71152 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 2.86939882 | -2.21939882 | 532.71152 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 3.29980864 | -2.74980864 | 612.61824 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c19c6a045b3e1cfa7c034488de5da13d11d598c16b50d11125d3d30158f32354`
- C · `45a956f9484a6d628df284ea5027070b93fa87463c9d391bc3409ffdb7dda250`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
