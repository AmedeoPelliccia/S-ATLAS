[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 1016 · G1

`AMPEL360/LAYOUT-1016`

A rejected · B rejected · C rejected

### G1 layout

`0001111111` from R01 to R10. Ribs present · R04, R05, R06, R07, R08, R09, R10. Mass **164.160 g**. Cost index **203.077**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.54547636 | 0.00452364 | 247.43452 | 1 | nominal stress, access |
| B | Rejected | 0.54547636 | 0.10452364 | 247.43452 | 1 | nominal stress, access |
| C | Rejected | 0.62729781 | -0.07729781 | 284.54970 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `0a7f3224a69acbec1d9fde16cd2ba6d567d958369d58dee2a29575e261db631b`
- C · `2cbc61df55d2cb542fb66f63cc8e69b939374aa1d3e72acc15fb6a2584c9f119`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
