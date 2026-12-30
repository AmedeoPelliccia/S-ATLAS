[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 194 · G1

`AMPEL360/LAYOUT-194`

A rejected · B rejected · C rejected

### G1 layout

`0100001100` from R01 to R10. Ribs present · R02, R07, R08. Mass **152.038 g**. Cost index **137.698**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.91694676 | -1.36694676 | 342.56134 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.91694676 | -1.26694676 | 342.56134 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.20448877 | -1.65448877 | 393.94554 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `942357757754ade097873a7f356ada79835f01548f95010172235314d0d54019`
- C · `9be628c41dc00ad835b3ca0d07ab1414de911eef26274d8ac179905062e7d350`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
