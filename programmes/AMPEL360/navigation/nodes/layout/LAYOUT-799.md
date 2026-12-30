[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 799 · G1

`AMPEL360/LAYOUT-799`

A rejected · B rejected · C rejected

### G1 layout

`1111100011` from R01 to R10. Ribs present · R01, R02, R03, R04, R05, R09, R10. Mass **165.957 g**. Cost index **227.245**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.81371864 | -0.26371864 | 247.91186 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.81371864 | -0.16371864 | 247.91186 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.93577643 | -0.38577643 | 285.09864 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ab04dc778b04650738850a034d77f434ca871e640ff63b8daf4128daf0829050`
- C · `4a46d56e9794304502ff1368299bf463faafc64ddae1876f15b134e32657d9d6`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
