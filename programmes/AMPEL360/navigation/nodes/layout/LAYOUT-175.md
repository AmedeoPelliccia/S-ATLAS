[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 175 · G1

`AMPEL360/LAYOUT-175`

A rejected · B rejected · C rejected

### G1 layout

`1111010100` from R01 to R10. Ribs present · R01, R02, R03, R04, R06, R08. Mass **166.282 g**. Cost index **199.456**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.90237160 | -0.35237160 | 306.29703 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.90237160 | -0.25237160 | 306.29703 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.03772734 | -0.48772734 | 352.24159 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b689ab2ead6d655d7dc8591724284c7c10f745bb87f7ec68ec0a6852dc98385d`
- C · `3c24ef87114affbdbbf48139044813217cd207cb9f827ea2029ddc1be62a5a93`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
