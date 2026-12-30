[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 220 · G1

`AMPEL360/LAYOUT-220`

A rejected · B rejected · C rejected

### G1 layout

`0011101100` from R01 to R10. Ribs present · R03, R04, R05, R07, R08. Mass **157.683 g**. Cost index **188.367**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.96513991 | -0.41513991 | 296.14996 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.96513991 | -0.31513991 | 296.14996 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 1.10991090 | -0.55991090 | 340.57245 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ee829f7e8a5200b0cb07ddcfdc3e13db6b6aca98b5a4f07671248b7286e820bb`
- C · `5b8b79532f08a6a0044983835583be33cbddf407b47fd914cab13c46ad7431f9`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
