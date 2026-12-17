[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 680 · G1

`AMPEL360/LAYOUT-680`

A rejected · B rejected · C rejected

### G1 layout

`0001010101` from R01 to R10. Ribs present · R04, R06, R08, R10. Mass **157.050 g**. Cost index **128.956**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.66406574 | -0.11406574 | 246.86037 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.66406574 | -0.01406574 | 246.86037 | 0 | tip deflection, nominal stress |
| C | Rejected | 0.76367560 | -0.21367560 | 283.88942 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e869219c0f926724e726d8651da9203337c8b44feb9571ab8ce1298855014fa8`
- C · `2095b82ff05eccc861d1077e3eaa9d3fe7e92f339dbefa851b6720c5edd212f2`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
