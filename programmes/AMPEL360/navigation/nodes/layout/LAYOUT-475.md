[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 475 · G1

`AMPEL360/LAYOUT-475`

A rejected · B rejected · C rejected

### G1 layout

`1101101110` from R01 to R10. Ribs present · R01, R02, R04, R05, R07, R08, R09. Mass **165.600 g**. Cost index **220.513**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.45226068 | 0.09773932 | 93.53828 | 1 | access |
| B | Rejected | 0.45226068 | 0.19773932 | 93.53828 | 1 | access |
| C | Rejected | 0.52009979 | 0.02990021 | 107.56902 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `3af80f8aea48aecf8844abcab391173b733d443b1a7285cb5196da875b570817`
- C · `d9b599f993490114c7350c547d52a8f49ac434cf391e62959912589b720c94f8`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
