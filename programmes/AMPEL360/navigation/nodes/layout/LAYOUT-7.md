[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 7 · G1

`AMPEL360/LAYOUT-7`

A rejected · B rejected · C rejected

### G1 layout

`1110000000` from R01 to R10. Ribs present · R01, R02, R03. Mass **152.758 g**. Cost index **166.666**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.94828421 | -2.39828421 | 534.65962 | 0 | tip deflection, nominal stress |
| B | Rejected | 2.94828421 | -2.29828421 | 534.65962 | 0 | tip deflection, nominal stress |
| C | Rejected | 3.39052684 | -2.84052684 | 614.85856 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `412231d319485550a83642cdcb35906fead3715d561958836e64965e68fe3e4a`
- C · `3755a61c959a01bc6752ca613fcaa62f4e038253f5dcdeee113deb325c880072`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
