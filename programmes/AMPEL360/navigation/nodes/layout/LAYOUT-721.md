[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 721 · G1

`AMPEL360/LAYOUT-721`

A rejected · B rejected · C rejected

### G1 layout

`1000101101` from R01 to R10. Ribs present · R01, R05, R07, R08, R10. Mass **156.288 g**. Cost index **183.460**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.84051565 | -0.29051565 | 232.93530 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.84051565 | -0.19051565 | 232.93530 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.96659300 | -0.41659300 | 267.87559 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `da9d73e982b6c09fc04aff38ee11eb3b257badb32891482b6ce894a9233f8265`
- C · `1eadd882fa4ab472150d8405c5e45f1269e666f33b2697fdc4f7562ce0081955`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
