[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 708 · G1

`AMPEL360/LAYOUT-708`

A rejected · B rejected · C rejected

### G1 layout

`0010001101` from R01 to R10. Ribs present · R03, R07, R08, R10. Mass **153.076 g**. Cost index **157.872**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.93466025 | -0.38466025 | 243.48081 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.93466025 | -0.28466025 | 243.48081 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.07485928 | -0.52485928 | 280.00293 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `617aa38552fd16bb4157b9878ea7dee273d20f29234fbc88b051886a7e0f39c6`
- C · `da4082cb718dd1f78670a97bf6d816a64282211dd1888f260304d309a1f3df91`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
