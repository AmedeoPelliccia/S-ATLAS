[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 572 · G1

`AMPEL360/LAYOUT-572`

A rejected · B rejected · C rejected

### G1 layout

`0011110001` from R01 to R10. Ribs present · R03, R04, R05, R06, R10. Mass **159.256 g**. Cost index **178.390**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.96356408 | -0.41356408 | 238.61276 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.96356408 | -0.31356408 | 238.61276 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.10809869 | -0.55809869 | 274.40467 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `3b685efa9c7524bcef50dd0b2e1474efd1da3cd89400e2fa6c485cba0cddcbc3`
- C · `7af3ad78b89e249f7ac5ecd64da2c6dedc0318c5b76088aaa35a469321a2bc85`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
