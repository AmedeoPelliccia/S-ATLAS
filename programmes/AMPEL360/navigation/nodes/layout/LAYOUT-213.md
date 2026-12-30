[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 213 · G1

`AMPEL360/LAYOUT-213`

A rejected · B rejected · C rejected

### G1 layout

`1010101100` from R01 to R10. Ribs present · R01, R03, R05, R07, R08. Mass **156.244 g**. Cost index **198.932**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.89183345 | -0.34183345 | 296.37789 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.89183345 | -0.24183345 | 296.37789 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.02560847 | -0.47560847 | 340.83457 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `486021faf647f067e4f408a9c5647c2567ed3df19cea018ab48933d097c37f79`
- C · `b63061c921890c78b5a87b265d96ea1240ffa358e2a5aa6b4b07c9d59ce1447d`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
