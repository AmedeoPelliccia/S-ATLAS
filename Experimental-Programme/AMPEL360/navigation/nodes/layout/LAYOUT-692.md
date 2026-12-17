[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 692 · G1

`AMPEL360/LAYOUT-692`

A rejected · B rejected · C rejected

### G1 layout

`0010110101` from R01 to R10. Ribs present · R03, R05, R06, R08, R10. Mass **158.010 g**. Cost index **171.580**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.63571958 | -0.08571958 | 250.10803 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.63571958 | 0.01428042 | 250.10803 | 0 | nominal stress |
| C | Rejected | 0.73107752 | -0.18107752 | 287.62423 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `fe91da56b189a5969864e1c711122250df829a94f9886a5abc66fa17e4205982`
- C · `83f7298fab8c0059c16d496f585143cf9a12b81c91d1c6f3d5d161d28b7af9b2`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
