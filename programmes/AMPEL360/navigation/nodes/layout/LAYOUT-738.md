[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 738 · G1

`AMPEL360/LAYOUT-738`

A rejected · B rejected · C rejected

### G1 layout

`0100011101` from R01 to R10. Ribs present · R02, R06, R07, R08, R10. Mass **159.874 g**. Cost index **155.791**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.80705889 | -0.25705889 | 235.92429 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.80705889 | -0.15705889 | 235.92429 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.92811772 | -0.37811772 | 271.31293 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `91ef805f07d1e92437509558f22b2f5964176afb1bbbd0a62d46666bd027c1e7`
- C · `316c8309c56c8340f4472d3bc564e3d1ed83be9cf3d0642c9f736d5fe5bb0c20`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
