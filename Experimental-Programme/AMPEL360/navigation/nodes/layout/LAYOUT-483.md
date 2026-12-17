[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 483 · G1

`AMPEL360/LAYOUT-483`

A rejected · B rejected · C rejected

### G1 layout

`1100011110` from R01 to R10. Ribs present · R01, R02, R06, R07, R08, R09. Mass **162.166 g**. Cost index **194.281**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.76047947 | -0.21047947 | 232.91052 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.76047947 | -0.11047947 | 232.91052 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.87455139 | -0.32455139 | 267.84710 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `003d76ef1f2dcf3b8e2fe17bb97271f56a1905dcdc59d3e9e21d8167bc0d072b`
- C · `2dd3c8803e02ccf9969c06e4f796e524c5bda0c4f7003d3d263f1db5c265c382`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
