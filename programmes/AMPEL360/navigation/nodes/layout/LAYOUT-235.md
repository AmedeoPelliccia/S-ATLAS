[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 235 · G1

`AMPEL360/LAYOUT-235`

A rejected · B rejected · C rejected

### G1 layout

`1101011100` from R01 to R10. Ribs present · R01, R02, R04, R06, R07, R08. Mass **165.370 g**. Cost index **190.363**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.85773592 | -0.30773592 | 296.04559 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.85773592 | -0.20773592 | 296.04559 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.98639630 | -0.43639630 | 340.45243 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `8d43f59d3426bf3ac96671b8538a07786783517cac43afa959989c0ebfbaa24f`
- C · `a2fda42fda6f8deda6f66b63beb951833df99d824a9837b3d2cff55417701c48`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
