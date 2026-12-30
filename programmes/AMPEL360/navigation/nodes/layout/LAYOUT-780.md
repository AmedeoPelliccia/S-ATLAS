[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 780 · G1

`AMPEL360/LAYOUT-780`

A rejected · B rejected · C rejected

### G1 layout

`0011000011` from R01 to R10. Ribs present · R03, R04, R09, R10. Mass **153.876 g**. Cost index **158.892**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.68914156 | -1.13914156 | 380.22382 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.68914156 | -1.03914156 | 380.22382 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.94251279 | -1.39251279 | 437.25740 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d6cf24cd0365109c7a67741703e07330af85cb2c25f6451fc1ebf48c1b88a090`
- C · `f47fb3771401b7c42f5044ca2289d5f6046938a4ce707eb319b703a3f8ce9951`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
