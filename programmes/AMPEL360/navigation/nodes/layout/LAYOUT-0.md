[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 0 · G1

`AMPEL360/LAYOUT-0`

A rejected · B rejected · C rejected

### G1 layout

`0000000000` from R01 to R10. Ribs present · none. Mass **140.195 g**. Cost index **100.000**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 4.67832132 | -4.12832132 | 579.95358 | 0 | tip deflection, nominal stress |
| B | Rejected | 4.67832132 | -4.02832132 | 579.95358 | 0 | tip deflection, nominal stress |
| C | Rejected | 5.38006952 | -4.83006952 | 666.94662 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e4e54077ebb1425d3d5d68cd76341395db60ce7e8e0b456009a061cee230af9e`
- C · `88e57ddcf9c7c5dc010efe2f7a334d9634dcc455b1a45dc7ba8798d974fc2740`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
