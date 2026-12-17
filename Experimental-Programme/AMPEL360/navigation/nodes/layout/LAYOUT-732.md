[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 732 · G1

`AMPEL360/LAYOUT-732`

A rejected · B rejected · C rejected

### G1 layout

`0011101101` from R01 to R10. Ribs present · R03, R04, R05, R07, R08, R10. Mass **161.014 g**. Cost index **196.032**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.57709245 | -0.02709245 | 237.21401 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.57709245 | 0.07290755 | 237.21401 | 2 | nominal stress, access |
| C | Rejected | 0.66365632 | -0.11365632 | 272.79611 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `056aeb5068bea4b34f34f089c54ad047433262da789e307b522beb0d6bcf7bb3`
- C · `e6705798451426098084c8ac40a667de15528acddd997a7fd675b095818a92eb`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
