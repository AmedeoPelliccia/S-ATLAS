[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 284 · G1

`AMPEL360/LAYOUT-284`

A rejected · B rejected · C rejected

### G1 layout

`0011100010` from R01 to R10. Ribs present · R03, R04, R05, R09. Mass **153.350 g**. Cost index **172.051**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.02950837 | -0.47950837 | 239.42092 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.02950837 | -0.37950837 | 239.42092 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.18393462 | -0.63393462 | 275.33406 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `bd5c980481084f2d012b18694d17443708bc1221aceb7e7015d0753b37190267`
- C · `afa616b879be580e069495e4d3342e0edbfb82c0800fad12d65d1321a0c76f78`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
