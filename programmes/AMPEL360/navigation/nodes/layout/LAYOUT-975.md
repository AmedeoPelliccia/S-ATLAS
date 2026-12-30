[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 975 · G1

`AMPEL360/LAYOUT-975`

A rejected · B rejected · C rejected

### G1 layout

`1111001111` from R01 to R10. Ribs present · R01, R02, R03, R04, R07, R08, R09, R10. Mass **169.413 g**. Cost index **236.992**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.71004665 | -0.16004665 | 233.95718 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.71004665 | -0.06004665 | 233.95718 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 0.81655364 | -0.26655364 | 269.05076 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d0107d176e9be2907d99f351d980dfe47fdc535ce09bfc6ecd28ed664c568eab`
- C · `b3a808abd0bd70403e3f674df5aa3cb8b0340b8a91d3f2eb2f0bc87db9308ec3`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
