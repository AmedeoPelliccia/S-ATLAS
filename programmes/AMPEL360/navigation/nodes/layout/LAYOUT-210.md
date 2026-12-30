[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 210 · G1

`AMPEL360/LAYOUT-210`

A rejected · B rejected · C rejected

### G1 layout

`0100101100` from R01 to R10. Ribs present · R02, R05, R07, R08. Mass **154.843 g**. Cost index **160.021**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.22174973 | -0.67174973 | 298.25218 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.22174973 | -0.57174973 | 298.25218 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.40501219 | -0.85501219 | 342.99001 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `bd930f6552ffb11372f07865c24666c313fc4efe3a7c1e5e62f98d4066a43cdc`
- C · `65b9b291ad6fc768636c82a383b429b317ef2a01769ee5cc2d428daef2b94501`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
