[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 612 · G1

`AMPEL360/LAYOUT-612`

A rejected · B rejected · C rejected

### G1 layout

`0010011001` from R01 to R10. Ribs present · R03, R06, R07, R10. Mass **153.694 g**. Cost index **160.274**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.64429767 | -0.09429767 | 250.31504 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.64429767 | 0.00570233 | 250.31504 | 0 | nominal stress |
| C | Rejected | 0.74094232 | -0.19094232 | 287.86229 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `a3a173fff96f1dda84ded5a13d1fc3e598860bb223f45c5415ab73088a689847`
- C · `36f6dda184c22e740b5fa1283a13e03576b3478282d4c901dac8cf1496a50b49`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
