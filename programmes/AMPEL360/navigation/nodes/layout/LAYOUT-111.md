[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 111 · G1

`AMPEL360/LAYOUT-111`

A rejected · B rejected · C rejected

### G1 layout

`1111011000` from R01 to R10. Ribs present · R01, R02, R03, R04, R06, R07. Mass **164.771 g**. Cost index **211.974**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.91295607 | -0.36295607 | 310.26871 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.91295607 | -0.26295607 | 310.26871 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.04989948 | -0.49989948 | 356.80902 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d3a20d3a7202e06a727920037d7e35a5ac8510408054cfb9985fe39640b78375`
- C · `64a8d7760a981fe4fa9d75d94d1b899643a892d53e4bd6cd8574951d7d8cb904`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
