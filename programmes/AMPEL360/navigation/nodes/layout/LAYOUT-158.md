[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 158 · G1

`AMPEL360/LAYOUT-158`

A rejected · B rejected · C rejected

### G1 layout

`0111100100` from R01 to R10. Ribs present · R02, R03, R04, R05, R08. Mass **160.888 g**. Cost index **180.950**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.90389509 | -0.35389509 | 305.86355 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.90389509 | -0.25389509 | 305.86355 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.03947936 | -0.48947936 | 351.74308 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `5743a9bf09df7c468902cc0b0b12a3cfcc2129e1a5c00abdc5e00da361473cbf`
- C · `3be143b9b20afdb96f9671fa3c1dfbd6eb5f696f23a3e1381515e720578978d9`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
