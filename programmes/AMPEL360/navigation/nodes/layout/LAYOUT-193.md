[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 193 · G1

`AMPEL360/LAYOUT-193`

A rejected · B rejected · C rejected

### G1 layout

`1000001100` from R01 to R10. Ribs present · R01, R07, R08. Mass **150.151 g**. Cost index **153.471**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.94015957 | -1.39015957 | 345.60936 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.94015957 | -1.29015957 | 345.60936 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.23118351 | -1.68118351 | 397.45077 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `3df3d8c349e3e66f53958425e68de1f4cdb73b33fed1eedfede5d5d9f8ae396a`
- C · `3ec00330bc2938ed6ab1cca80cb91d1e315f1581845b5f1ec63e5d16270cca4a`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
