[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 472 · G1

`AMPEL360/LAYOUT-472`

A rejected · B rejected · C rejected

### G1 layout

`0001101110` from R01 to R10. Ribs present · R04, R05, R07, R08, R09. Mass **156.324 g**. Cost index **176.984**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.59874163 | -0.04874163 | 247.24664 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.59874163 | 0.05125837 | 247.24664 | 1 | nominal stress, access |
| C | Rejected | 0.68855288 | -0.13855288 | 284.33364 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `607c5ab20261c7331c91889e238ebfe2042944934e245b8afa0a58cb37331a96`
- C · `d7cfab883f13e5686f672682f9a0c2cef9346738820737498064f5431a9ee88f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
