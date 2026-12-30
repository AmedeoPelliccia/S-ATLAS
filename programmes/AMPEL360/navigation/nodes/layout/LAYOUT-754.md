[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 754 · G1

`AMPEL360/LAYOUT-754`

A rejected · B rejected · C rejected

### G1 layout

`0100111101` from R01 to R10. Ribs present · R02, R05, R06, R07, R08, R10. Mass **162.679 g**. Cost index **182.114**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.75769388 | -0.20769388 | 234.50069 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.75769388 | -0.10769388 | 234.50069 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.87134796 | -0.32134796 | 269.67579 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `56d2b4377c7ac6e9666fa66f3584fb42f89e6a3762073b9ecc0a7a6b0d6d2109`
- C · `4faa04adc8e3fe8e0de9f7376d849bdb542e27fee318e3a26aad3d11da90dd84`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
