[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 966 · G1

`AMPEL360/LAYOUT-966`

A rejected · B rejected · C rejected

### G1 layout

`0110001111` from R01 to R10. Ribs present · R02, R03, R07, R08, R09, R10. Mass **160.586 g**. Cost index **190.754**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.77658282 | -0.22658282 | 246.20506 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.77658282 | -0.12658282 | 246.20506 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.89307024 | -0.34307024 | 283.13582 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `4abab4092fc7c9c0b40aced7918fcc94dcd2607329968e157b284083e57f0cf1`
- C · `796f6ed734baa77ce0d525316ba3b6c2c43ac1adc726e36a16f56deac68fac50`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
