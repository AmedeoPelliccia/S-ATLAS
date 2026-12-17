[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 204 · G1

`AMPEL360/LAYOUT-204`

A rejected · B rejected · C rejected

### G1 layout

`0011001100` from R01 to R10. Ribs present · R03, R04, R07, R08. Mass **154.877 g**. Cost index **163.543**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.19951300 | -0.64951300 | 287.49031 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 1.19951300 | -0.54951300 | 287.49031 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 1.37943995 | -0.82943995 | 330.61386 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `604089b4c70b80d5f758b4c30e5cfb29a24747571c8a2ea462de56135fbd3fa7`
- C · `bb9b74dfa2cc5e5a06814d59e0dd97b0d707128f9601dc70310a1ebb563cba5b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
