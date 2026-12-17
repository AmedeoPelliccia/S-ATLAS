[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 1020 · G1

`AMPEL360/LAYOUT-1020`

A rejected · B rejected · C rejected

### G1 layout

`0011111111` from R01 to R10. Ribs present · R03, R04, R05, R06, R07, R08, R09, R10. Mass **167.448 g**. Cost index **232.714**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.50972112 | 0.04027888 | 236.98104 | 2 | nominal stress, access |
| B | Rejected | 0.50972112 | 0.14027888 | 236.98104 | 2 | nominal stress, access |
| C | Rejected | 0.58617928 | -0.03617928 | 272.52820 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `1723dd29a742148fe4c7decd66067231119f61303810862ce6a7944cb1256cbd`
- C · `796d943625ff0dd54434b0869e03c5aa4e936f26c7d1dc6750dc90c2024fd37f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
