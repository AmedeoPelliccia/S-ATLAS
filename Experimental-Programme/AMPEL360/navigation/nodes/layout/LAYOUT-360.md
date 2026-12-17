[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 360 · G1

`AMPEL360/LAYOUT-360`

A rejected · B rejected · C rejected

### G1 layout

`0001011010` from R01 to R10. Ribs present · R04, R06, R07, R09. Mass **154.137 g**. Cost index **149.562**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.65443437 | -0.10443437 | 246.74431 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.65443437 | -0.00443437 | 246.74431 | 0 | tip deflection, nominal stress |
| C | Rejected | 0.75259953 | -0.20259953 | 283.75595 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `2941134ca66133e4c55a4fd16b9ae3b7fe81fec2c0456f9d2caa439036df41c2`
- C · `7fb8183c2dfec60381f8ecd97cf636545e4b3012dc3b47eabc3ed2e8c8d86f86`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
