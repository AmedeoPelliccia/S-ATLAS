[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 429 · G1

`AMPEL360/LAYOUT-429`

A rejected · B rejected · C rejected

### G1 layout

`1011010110` from R01 to R10. Ribs present · R01, R03, R04, R06, R08, R09. Mass **162.630 g**. Cost index **198.083**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.47991203 | 0.07008797 | 98.70320 | 1 | access |
| B | Rejected | 0.47991203 | 0.17008797 | 98.70320 | 1 | access |
| C | Rejected | 0.55189883 | -0.00189883 | 113.50868 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `fa3956f46927d1cb1d00198c92ddd24efd41a53f9b061988739625414106eb70`
- C · `e541c3dba7360a0d3f51cd32057982f762d8167e3c553f44ad45bb6fb877a717`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
