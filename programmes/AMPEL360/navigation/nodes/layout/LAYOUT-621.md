[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 621 · G1

`AMPEL360/LAYOUT-621`

A rejected · B rejected · C rejected

### G1 layout

`1011011001` from R01 to R10. Ribs present · R01, R03, R04, R06, R07, R10. Mass **162.521 g**. Cost index **202.512**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.48570604 | 0.06429396 | 93.45254 | 1 | access |
| B | Rejected | 0.48570604 | 0.16429396 | 93.45254 | 1 | access |
| C | Rejected | 0.55856195 | -0.00856195 | 107.47043 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `01daaba6baf00912994e6c202dba272f4c43d59eea6e700b6b5ac3dcd0089820`
- C · `e66d93e419c931ae75dc2ae934b980dbf0c8aeee6beae9c04c7c06079ae4acee`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
