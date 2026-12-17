[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 319 · G1

`AMPEL360/LAYOUT-319`

A rejected · B rejected · C rejected

### G1 layout

`1111110010` from R01 to R10. Ribs present · R01, R02, R03, R04, R05, R06, R09. Mass **167.130 g**. Cost index **232.508**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.81770528 | -0.26770528 | 241.15723 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.81770528 | -0.16770528 | 241.15723 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.94036107 | -0.39036107 | 277.33082 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c3aa70317f7e1865bc3b2b21428e4653dc644791e3eca2df1521f521f0b22f9f`
- C · `462d0b14ea0533655fdeba51a1084e74e22665f03e3a1af26fd6bf2896880f19`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
