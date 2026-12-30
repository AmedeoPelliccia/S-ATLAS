[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 1010 · G1

`AMPEL360/LAYOUT-1010`

A rejected · B rejected · C rejected

### G1 layout

`0100111111` from R01 to R10. Ribs present · R02, R05, R06, R07, R08, R09, R10. Mass **164.608 g**. Cost index **201.868**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.71544698 | -0.16544698 | 234.46545 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.71544698 | -0.06544698 | 234.46545 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.82276403 | -0.27276403 | 269.63527 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `cf9d56259cb1da86610d7c363735ced778a0c83f14a1ea46b6d322b75c0bfd04`
- C · `a4e074a020cc8e154ed0b7c8649a40abb80e3f378253c62cc9637a80e2af51cb`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
