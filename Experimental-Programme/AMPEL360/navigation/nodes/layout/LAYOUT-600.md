[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 600 · G1

`AMPEL360/LAYOUT-600`

A rejected · B rejected · C rejected

### G1 layout

`0001101001` from R01 to R10. Ribs present · R04, R05, R07, R10. Mass **153.840 g**. Cost index **155.869**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.65342046 | -0.10342046 | 247.06348 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.65342046 | -0.00342046 | 247.06348 | 0 | tip deflection, nominal stress |
| C | Rejected | 0.75143352 | -0.20143352 | 284.12300 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `51b434e9d7138b19958472edfb370b44d7e11f5e1ac10f20a51897dbd076ba9f`
- C · `ac66700afb1cf7e387c6246c931e8873cc22552a9284f56cf8613c54a197fdbc`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
