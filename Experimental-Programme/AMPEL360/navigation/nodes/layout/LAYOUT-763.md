[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 763 · G1

`AMPEL360/LAYOUT-763`

A rejected · B rejected · C rejected

### G1 layout

`1101111101` from R01 to R10. Ribs present · R01, R02, R04, R05, R06, R07, R08, R10. Mass **171.506 g**. Cost index **226.852**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.43594971 | 0.11405029 | 73.01291 | 1 | access |
| B | Rejected | 0.43594971 | 0.21405029 | 73.01291 | 1 | access |
| C | Rejected | 0.50134216 | 0.04865784 | 83.96485 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ea68121db0024f0787c923d7d38323d3cf0676bb471c13e9f75670f4dd964e67`
- C · `25baf7c527553f6d287d5f4e8beae2cdab3436bfdedef34cac41a6d6a552a626`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
