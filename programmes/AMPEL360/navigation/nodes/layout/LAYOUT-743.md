[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 743 · G1

`AMPEL360/LAYOUT-743`

A rejected · B rejected · C rejected

### G1 layout

`1110011101` from R01 to R10. Ribs present · R01, R02, R03, R06, R07, R08, R10. Mass **166.856 g**. Cost index **214.329**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.45929588 | 0.09070412 | 73.72566 | 1 | access |
| B | Rejected | 0.45929588 | 0.19070412 | 73.72566 | 1 | access |
| C | Rejected | 0.52819027 | 0.02180973 | 84.78451 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `cfc2b5ad275a61260d2c9a4e402ec20923eda7a151ea6a56556445c4e23795e6`
- C · `89d17f4e849038ff76f9022265197e27aa28eecff6fd69dde06b06a3d54586c0`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
