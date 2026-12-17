[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 541 · G1

`AMPEL360/LAYOUT-541`

A rejected · B rejected · C rejected

### G1 layout

`1011100001` from R01 to R10. Ribs present · R01, R03, R04, R05, R10. Mass **158.446 g**. Cost index **192.863**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.90553765 | -0.35553765 | 248.71164 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.90553765 | -0.25553765 | 248.71164 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.04136830 | -0.49136830 | 286.01839 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `509b086b5927a64f4dbda984a450142b560bf32155ad522aebbf3d3d641e4aca`
- C · `2e14da4b8d4a3e2bd5b1a3b7f7548d3d414f2a15ddab31c0f734523c309c6645`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
