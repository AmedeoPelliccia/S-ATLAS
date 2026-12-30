[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 752 · G1

`AMPEL360/LAYOUT-752`

A rejected · B rejected · C rejected

### G1 layout

`0000111101` from R01 to R10. Ribs present · R05, R06, R07, R08, R10. Mass **157.098 g**. Cost index **171.487**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.18982142 | -0.63982142 | 319.54430 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.18982142 | -0.53982142 | 319.54430 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.36829463 | -0.81829463 | 367.47594 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ee624a2abb9104c02da3f2f32949068f2c09eb44a4b466b686851b31446be362`
- C · `04495a0f2931d913ca189e1916ee173609bdfda86c8c93df39f9b4294bc8c000`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
