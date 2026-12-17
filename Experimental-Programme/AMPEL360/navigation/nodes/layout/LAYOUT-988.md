[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 988 · G1

`AMPEL360/LAYOUT-988`

A rejected · B rejected · C rejected

### G1 layout

`0011101111` from R01 to R10. Ribs present · R03, R04, R05, R07, R08, R09, R10. Mass **162.943 g**. Cost index **215.786**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.53614147 | 0.01385853 | 237.27994 | 2 | nominal stress, access |
| B | Rejected | 0.53614147 | 0.11385853 | 237.27994 | 2 | nominal stress, access |
| C | Rejected | 0.61656269 | -0.06656269 | 272.87193 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `62da4ac950215ba75ab4200a021449517e50433af6da1b786ff61937b1887a34`
- C · `11ef3d22f5df8cb1dfb23468106ddc9dd7a5cc446cbeda71984de9f7a9d41c19`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
