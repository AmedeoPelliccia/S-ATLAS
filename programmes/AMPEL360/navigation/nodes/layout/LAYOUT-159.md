[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 159 · G1

`AMPEL360/LAYOUT-159`

A rejected · B rejected · C rejected

### G1 layout

`1111100100` from R01 to R10. Ribs present · R01, R02, R03, R04, R05, R08. Mass **164.583 g**. Cost index **213.852**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.89063460 | -0.34063460 | 305.90055 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.89063460 | -0.24063460 | 305.90055 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.02422979 | -0.47422979 | 351.78563 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `34e42b86bd24143ce20dd8b737bf740f35d0ed6fee5607cfa8f3dc34bf0abb9b`
- C · `eb44799083fbad1aa979de8eff708482107b9af7c1b12abaa4300f7c44e9c277`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
