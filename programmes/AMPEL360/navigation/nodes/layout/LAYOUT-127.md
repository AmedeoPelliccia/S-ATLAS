[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 127 · G1

`AMPEL360/LAYOUT-127`

A rejected · B rejected · C rejected

### G1 layout

`1111111000` from R01 to R10. Ribs present · R01, R02, R03, R04, R05, R06, R07. Mass **167.576 g**. Cost index **238.297**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.89732937 | -0.34732937 | 310.97967 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.89732937 | -0.24732937 | 310.97967 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.03192877 | -0.48192877 | 357.62662 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `5fd2e44c950d483540e639e51ffbf2b3639f726429eec10dcc9e3b97d6c243ee`
- C · `6de9a4c301d6bfd16a0ff82c0944b448c419b275d6d8609af5678e6442e21a46`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
