[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 172 · G1

`AMPEL360/LAYOUT-172`

A rejected · B rejected · C rejected

### G1 layout

`0011010100` from R01 to R10. Ribs present · R03, R04, R06, R08. Mass **157.007 g**. Cost index **153.427**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.03608975 | -0.48608975 | 306.14129 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.03608975 | -0.38608975 | 306.14129 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.19150321 | -0.64150321 | 352.06248 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `dc79d72763b717e8b5cf6ae3e6a9db3db6b5c0bb093dcc2bd621d1893219fdfc`
- C · `aa4ec4ee2a6438f28970342c861c12d2ef5be8efd669d3f2e29d8286605606b2`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
