[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 725 · G1

`AMPEL360/LAYOUT-725`

A rejected · B rejected · C rejected

### G1 layout

`1010101101` from R01 to R10. Ribs present · R01, R03, R05, R07, R08, R10. Mass **159.575 g**. Cost index **206.597**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.50342904 | 0.04657096 | 95.41346 | 1 | access |
| B | Rejected | 0.50342904 | 0.14657096 | 95.41346 | 1 | access |
| C | Rejected | 0.57894339 | -0.02894339 | 109.72548 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `8644e84df4b88071b2fa6a1d9db34b48e60ff5edb6395f92b76dcf9ccb998e26`
- C · `2470f87489452577501aa182d9f801e1cd7874877e0855abc6c9a9a123cdc369`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
