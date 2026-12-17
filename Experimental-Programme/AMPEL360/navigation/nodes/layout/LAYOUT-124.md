[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 124 · G1

`AMPEL360/LAYOUT-124`

A rejected · B rejected · C rejected

### G1 layout

`0011111000` from R01 to R10. Ribs present · R03, R04, R05, R06, R07. Mass **158.301 g**. Cost index **192.268**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.03370003 | -0.48370003 | 310.76468 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.03370003 | -0.38370003 | 310.76468 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.18875503 | -0.63875503 | 357.37938 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e9ee7d1586e2cd28db40175a618d714fc30f0b40835c57824b404914ac13a880`
- C · `fe59540419ac077bb33106b5a4941558dba72780445e2642bfcdf2e96b0ee6d8`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
