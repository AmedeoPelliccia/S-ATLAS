[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 157 · G1

`AMPEL360/LAYOUT-157`

A rejected · B rejected · C rejected

### G1 layout

`1011100100` from R01 to R10. Ribs present · R01, R03, R04, R05, R08. Mass **159.002 g**. Cost index **196.724**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.90603790 | -0.35603790 | 305.90804 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.90603790 | -0.25603790 | 305.90804 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.04194358 | -0.49194358 | 351.79425 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `013e1940cf5b8c29cb958d70b28e5f56a2e3b6ca3253da1d3e689fd41a589271`
- C · `1b12113760ee4cf72768fbc90045a2eef1d73b57cfaf17aaee48585bd58eb7fb`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
