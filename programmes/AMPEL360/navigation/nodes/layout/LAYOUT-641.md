[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 641 · G1

`AMPEL360/LAYOUT-641`

A rejected · B rejected · C rejected

### G1 layout

`1000000101` from R01 to R10. Ribs present · R01, R08, R10. Mass **151.107 g**. Cost index **138.093**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.69749525 | -1.14749525 | 357.89466 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.69749525 | -1.04749525 | 357.89466 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.95211954 | -1.40211954 | 411.57886 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `a7ae32a189e55ccd72262033fd61082dcc0fa1f82d7fe131935f98dd8675f2df`
- C · `a7311fa554dfb421831ef4e4baad242810e5fc4ff95b5ec1b4cb6e3fe2b81100`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
