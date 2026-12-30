[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 189 · G1

`AMPEL360/LAYOUT-189`

A rejected · B rejected · C rejected

### G1 layout

`1011110100` from R01 to R10. Ribs present · R01, R03, R04, R05, R06, R08. Mass **163.506 g**. Cost index **211.152**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.88722824 | -0.33722824 | 306.69477 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.88722824 | -0.23722824 | 306.69477 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.02031248 | -0.47031248 | 352.69898 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `f444419f70b6e68d8f66942d00d58b7b6f9af866b0bf7c5bce5216c48f54b03f`
- C · `bd8904537e3a912cbde1eb7cc7bd3b41e8b0e2c047fd2adccc04d3b4e4a54cb8`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
