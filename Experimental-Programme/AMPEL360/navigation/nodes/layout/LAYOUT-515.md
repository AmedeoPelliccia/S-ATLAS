[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 515 · G1

`AMPEL360/LAYOUT-515`

A rejected · B rejected · C rejected

### G1 layout

`1100000001` from R01 to R10. Ribs present · R01, R02, R10. Mass **152.802 g**. Cost index **146.194**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.70913958 | -2.15913958 | 472.31354 | 0 | tip deflection, nominal stress |
| B | Rejected | 2.70913958 | -2.05913958 | 472.31354 | 0 | tip deflection, nominal stress |
| C | Rejected | 3.11551052 | -2.56551052 | 543.16057 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `0f425b4054711bc7b720811e5d613159081a16f0bc68675caa4e07e25dfb106c`
- C · `7a5621584b86af867493d8955d2642293dfa102e19f00e84479ed91fb7ae92c6`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
