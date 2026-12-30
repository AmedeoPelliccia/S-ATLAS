[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 687 · G1

`AMPEL360/LAYOUT-687`

A rejected · B rejected · C rejected

### G1 layout

`1111010101` from R01 to R10. Ribs present · R01, R02, R03, R04, R06, R08, R10. Mass **169.613 g**. Cost index **204.622**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.48506868 | 0.06493132 | 80.00322 | 1 | access |
| B | Rejected | 0.48506868 | 0.16493132 | 80.00322 | 1 | access |
| C | Rejected | 0.55782899 | -0.00782899 | 92.00370 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `914341bb59c917e1ecb461e4402f63de62dae48bf69680488b49691f0da866da`
- C · `7a8ac78c59e140cb5862a8e0d1c9021ba5dd34dcbcf2fde88fa4e4228e44213e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
