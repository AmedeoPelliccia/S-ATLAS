[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 223 · G1

`AMPEL360/LAYOUT-223`

A rejected · B rejected · C rejected

### G1 layout

`1111101100` from R01 to R10. Ribs present · R01, R02, R03, R04, R05, R07, R08. Mass **166.958 g**. Cost index **234.396**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.83244388 | -0.28244388 | 296.37052 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.83244388 | -0.18244388 | 296.37052 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 0.95731046 | -0.40731046 | 340.82609 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `daf2b034f7db0e0eb2ac30cd50533acc11c8ee205ddeabb9891be68c14e02258`
- C · `72878d6af03314328c48df3709cb3e5d9c7779d801e907f63f1534d28412071b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
