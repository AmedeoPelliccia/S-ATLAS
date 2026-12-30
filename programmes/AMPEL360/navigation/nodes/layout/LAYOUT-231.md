[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 231 · G1

`AMPEL360/LAYOUT-231`

A rejected · B rejected · C rejected

### G1 layout

`1110011100` from R01 to R10. Ribs present · R01, R02, R03, R06, R07, R08. Mass **163.525 g**. Cost index **206.664**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.85093058 | -0.30093058 | 296.23539 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.85093058 | -0.20093058 | 296.23539 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.97857017 | -0.42857017 | 340.67069 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `7b4b9998ce96812f10884e8cc537579080e64c6a7d4446158f388e22356adeb0`
- C · `6963258f4aa9097104df46a0f488aec982e5d29138e44f3149710034088dc0aa`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
