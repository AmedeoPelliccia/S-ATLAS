[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 233 · G1

`AMPEL360/LAYOUT-233`

A rejected · B rejected · C rejected

### G1 layout

`1001011100` from R01 to R10. Ribs present · R01, R04, R06, R07, R08. Mass **159.789 g**. Cost index **175.736**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.87049991 | -0.32049991 | 296.02948 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.87049991 | -0.22049991 | 296.02948 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.00107490 | -0.45107490 | 340.43390 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `128fde4d2ecabe3ecd3b14257b75d81b15bf9210b3faa99102535eac53ada512`
- C · `918cc2bd09267f868340a15611b7d75143e9031f70a4782ec8cc4f671bf45fc1`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
