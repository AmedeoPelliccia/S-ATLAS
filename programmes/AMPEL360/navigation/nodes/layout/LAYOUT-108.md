[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 108 · G1

`AMPEL360/LAYOUT-108`

A rejected · B rejected · C rejected

### G1 layout

`0011011000` from R01 to R10. Ribs present · R03, R04, R06, R07. Mass **155.495 g**. Cost index **165.945**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.04748829 | -0.49748829 | 310.09800 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.04748829 | -0.39748829 | 310.09800 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.20461153 | -0.65461153 | 356.61270 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `01d8b24ea44405d55bbd6f4d630a00a24dace54c29887e61986d307b5d580080`
- C · `2c9cc5cabfe473944c54cda6a8ac0078e219892e6faa81e6e9dc0e1754f139ee`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
