[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 242 · G1

`AMPEL360/LAYOUT-242`

A rejected · B rejected · C rejected

### G1 layout

`0100111100` from R01 to R10. Ribs present · R02, R05, R06, R07, R08. Mass **159.348 g**. Cost index **174.449**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.16284913 | -0.61284913 | 298.85091 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.16284913 | -0.51284913 | 298.85091 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.33727650 | -0.78727650 | 343.67855 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `5b2dd3d69c27b98f7028f12abd434fde79973fbfd85cbc81f83fa3bd611877cd`
- C · `4df0f450f6cb7fc13c04f5211156dbfde8381c89241e0d715ab4d7ad6399b8e2`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
