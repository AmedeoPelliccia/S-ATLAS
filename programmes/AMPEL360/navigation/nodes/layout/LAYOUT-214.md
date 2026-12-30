[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 214 · G1

`AMPEL360/LAYOUT-214`

A rejected · B rejected · C rejected

### G1 layout

`0110101100` from R01 to R10. Ribs present · R02, R03, R05, R07, R08. Mass **158.131 g**. Cost index **185.658**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.87669481 | -0.32669481 | 296.35166 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.87669481 | -0.22669481 | 296.35166 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.00819903 | -0.45819903 | 340.80441 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `4253e7e8b22ff086a67706b680968c0d50011e0cb1fc6ddf11bcca08502532cb`
- C · `fe77d3d0d649121c239474be779ce05c1e96baabbdab243193ffb29203274b22`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
