[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 396 · G1

`AMPEL360/LAYOUT-396`

A rejected · B rejected · C rejected

### G1 layout

`0011000110` from R01 to R10. Ribs present · R03, R04, R08, R09. Mass **154.431 g**. Cost index **158.753**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.89489733 | -0.34489733 | 235.46072 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.89489733 | -0.24489733 | 235.46072 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.02913193 | -0.47913193 | 270.77982 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `42d133ff0a618e49fcf29969426da1e47a1aff6bb0b05cee71115822122f4ea0`
- C · `84b8ec87a74e2eea55ece7ee79b272a88d262588bf5696e5a8b76691939eef5c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
