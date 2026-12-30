[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 198 · G1

`AMPEL360/LAYOUT-198`

A rejected · B rejected · C rejected

### G1 layout

`0110001100` from R01 to R10. Ribs present · R02, R03, R07, R08. Mass **155.326 g**. Cost index **163.335**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.15828456 | -0.60828456 | 286.75142 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.15828456 | -0.50828456 | 286.75142 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.33202724 | -0.78202724 | 329.76413 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `2d5f00501fef49bcb7d67820d8c54201be3f42cf7533f695790b27cbe7f26d6e`
- C · `abb30dbae6357caeff534e1eb26d7e69a0f5ada56d86b5a8af348f09b261adb6`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
