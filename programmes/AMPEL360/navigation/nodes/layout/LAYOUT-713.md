[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 713 · G1

`AMPEL360/LAYOUT-713`

A rejected · B rejected · C rejected

### G1 layout

`1001001101` from R01 to R10. Ribs present · R01, R04, R07, R08, R10. Mass **158.615 g**. Cost index **172.973**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.80103982 | -0.25103982 | 237.98257 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.80103982 | -0.15103982 | 237.98257 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.92119579 | -0.37119579 | 273.67995 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `93bbf3f2d605fedc25ec15bac49431bced24af92aa7ad2fd86e34a5bca46bd1e`
- C · `4acbfe054ea20a31de44f8bd5f2422ad5972eaee98f701a5d614b8100b3a4517`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
