[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 575 · G1

`AMPEL360/LAYOUT-575`

A rejected · B rejected · C rejected

### G1 layout

`1111110001` from R01 to R10. Ribs present · R01, R02, R03, R04, R05, R06, R10. Mass **168.532 g**. Cost index **224.419**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.81954174 | -0.26954174 | 235.33170 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.81954174 | -0.16954174 | 235.33170 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.94247300 | -0.39247300 | 270.63145 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `9f2109cabec05c7cc67689a19e749e62a90d6c71807ba35848fec3aff29d68fc`
- C · `c1d5eba329adccf5aea1977445caaa1f78b4b11bfffc6fbbdb067a6ce10cfa28`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
