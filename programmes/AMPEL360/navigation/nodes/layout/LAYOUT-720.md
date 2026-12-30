[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 720 · G1

`AMPEL360/LAYOUT-720`

A rejected · B rejected · C rejected

### G1 layout

`0000101101` from R01 to R10. Ribs present · R05, R07, R08, R10. Mass **152.593 g**. Cost index **157.059**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.27070849 | -0.72070849 | 320.17801 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.27070849 | -0.62070849 | 320.17801 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.46131476 | -0.91131476 | 368.20471 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `076d0ebd37fd7e57ce6a3309ea18f9188953279d82677e994db1ffb188bda7e4`
- C · `2e31a38375c6cd7d63191840daea7b66029564b578def54a8372fb5749e62cb2`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
