[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 762 · G1

`AMPEL360/LAYOUT-762`

A rejected · B rejected · C rejected

### G1 layout

`0101111101` from R01 to R10. Ribs present · R02, R04, R05, R06, R07, R08, R10. Mass **167.812 g**. Cost index **193.951**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.45524607 | 0.09475393 | 90.63613 | 1 | access |
| B | Rejected | 0.45524607 | 0.19475393 | 90.63613 | 1 | access |
| C | Rejected | 0.52353298 | 0.02646702 | 104.23155 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `8460e14adba90ccc833008452ca1f4831dda43b6fa5a4ec0695f33c73fb04534`
- C · `cd765f53ac14132ae583639824d9b50f3bf6e715ef54dae13b7b70523e0bfe2c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
