[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 348 · G1

`AMPEL360/LAYOUT-348`

A rejected · B rejected · C rejected

### G1 layout

`0011101010` from R01 to R10. Ribs present · R03, R04, R05, R07, R09. Mass **155.725 g**. Cost index **188.595**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.62971134 | -0.07971134 | 237.28094 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.62971134 | 0.02028866 | 237.28094 | 1 | nominal stress, access |
| C | Rejected | 0.72416804 | -0.17416804 | 272.87308 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c1cb0d18be212ce5738446328c67776a203426bbf6107d3435e2bb1961ab21be`
- C · `4305d560d3d109d2fdd69c164682143d2d5d7b9f90623197d8805e32605ba91d`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
