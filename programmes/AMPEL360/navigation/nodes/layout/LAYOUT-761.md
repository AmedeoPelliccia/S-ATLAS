[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 761 · G1

`AMPEL360/LAYOUT-761`

A rejected · B rejected · C rejected

### G1 layout

`1001111101` from R01 to R10. Ribs present · R01, R04, R05, R06, R07, R08, R10. Mass **165.925 g**. Cost index **212.224**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.44914904 | 0.10085096 | 88.78718 | 1 | access |
| B | Rejected | 0.44914904 | 0.20085096 | 88.78718 | 1 | access |
| C | Rejected | 0.51652139 | 0.03347861 | 102.10526 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `05bbbd27c14121e6f7f62214733ab3d62d2d64ff4d00554633d6ac2bfbd5a03e`
- C · `fce382fc339b9d0c74240ec71de8331d736e67050147e56667f99d78893fcb94`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
