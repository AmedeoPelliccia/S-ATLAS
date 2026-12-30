[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 241 · G1

`AMPEL360/LAYOUT-241`

A rejected · B rejected · C rejected

### G1 layout

`1000111100` from R01 to R10. Ribs present · R01, R05, R06, R07, R08. Mass **157.461 g**. Cost index **190.223**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.17784159 | -0.62784159 | 298.91749 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.17784159 | -0.52784159 | 298.91749 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.35451783 | -0.80451783 | 343.75511 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e892ea5db8e29b071dd3a48255a6a4194e6c7df79d75f66b7c54fdb28e6f27a1`
- C · `465398dae804cb1b46b272de345fd300a5aa07b63b7ef5cf5f435294176866a3`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
