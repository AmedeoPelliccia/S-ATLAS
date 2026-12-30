[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 465 · G1

`AMPEL360/LAYOUT-465`

A rejected · B rejected · C rejected

### G1 layout

`1000101110` from R01 to R10. Ribs present · R01, R05, R07, R08, R09. Mass **154.886 g**. Cost index **191.549**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.83013936 | -0.28013936 | 232.64816 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.83013936 | -0.18013936 | 232.64816 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.95466026 | -0.40466026 | 267.54538 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `0fe897186c1646c03de9e6f5bdabcd6ca63b4f2d0c47db6c945d167515bf26e5`
- C · `dc53a8004d6de5ab49a2df05d2c60982dcf6fa03660ad2e13dc4e602f2742524`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
