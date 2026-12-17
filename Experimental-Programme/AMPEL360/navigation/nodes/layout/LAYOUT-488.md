[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 488 · G1

`AMPEL360/LAYOUT-488`

A rejected · B rejected · C rejected

### G1 layout

`0001011110` from R01 to R10. Ribs present · R04, R06, R07, R08, R09. Mass **158.024 g**. Cost index **162.588**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.60853265 | -0.05853265 | 246.77178 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.60853265 | 0.04146735 | 246.77178 | 1 | nominal stress, access |
| C | Rejected | 0.69981255 | -0.14981255 | 283.78755 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e0218156f96727a676ca8ecc6135ee0d2a9bf011ccc0ce324b28b7873ef39df1`
- C · `7d0d99ec63a94b4e8c0e46e30765d1e630ebbb2cffcd03b1a8f8ec4f4f383d06`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
