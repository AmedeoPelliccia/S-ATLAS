[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 831 · G1

`AMPEL360/LAYOUT-831`

A rejected · B rejected · C rejected

### G1 layout

`1111110011` from R01 to R10. Ribs present · R01, R02, R03, R04, R05, R06, R09, R10. Mass **170.461 g**. Cost index **241.673**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.74446124 | -0.19446124 | 234.78619 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.74446124 | -0.09446124 | 234.78619 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.85613043 | -0.30613043 | 270.00412 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `da4db26214064c5172b1527ad9cb969f85010c1d76bb8ca406798826d2c6fb39`
- C · `16fb1bcf052d634a7e7d60b99d7ec738d874027647585c7b35b526d8bc77e161`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
