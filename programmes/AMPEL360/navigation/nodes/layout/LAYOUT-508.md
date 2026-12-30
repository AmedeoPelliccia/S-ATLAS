[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 508 · G1

`AMPEL360/LAYOUT-508`

A rejected · B rejected · C rejected

### G1 layout

`0011111110` from R01 to R10. Ribs present · R03, R04, R05, R06, R07, R08, R09. Mass **164.116 g**. Cost index **221.049**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.54186828 | 0.00813172 | 236.98804 | 2 | nominal stress, access |
| B | Rejected | 0.54186828 | 0.10813172 | 236.98804 | 2 | nominal stress, access |
| C | Rejected | 0.62314852 | -0.07314852 | 272.53624 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `22ba73816d6df1cdf8df1a36037bfe7de1925dd894dabe93cf6211753184f9cd`
- C · `4c8730250cc41e1858bcdba4e49843ee581eb19833413ab7f347ed4660b70ddd`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
