[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 606 · G1

`AMPEL360/LAYOUT-606`

A rejected · B rejected · C rejected

### G1 layout

`0111101001` from R01 to R10. Ribs present · R02, R03, R04, R05, R07, R10. Mass **162.708 g**. Cost index **196.133**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.50271939 | 0.04728061 | 93.16374 | 1 | access |
| B | Rejected | 0.50271939 | 0.14728061 | 93.16374 | 1 | access |
| C | Rejected | 0.57812730 | -0.02812730 | 107.13831 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `f64dd4dbc17f48fb9209d3b6cf991f94c07c8689d89e25613ec202a3b38cb9e3`
- C · `2a9311046bd40eb59f970d6948b2d9c98f78b7dbd42734b512f55290e2e2dd81`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
