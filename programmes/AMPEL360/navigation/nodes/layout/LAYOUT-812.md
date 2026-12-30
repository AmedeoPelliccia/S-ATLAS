[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 812 · G1

`AMPEL360/LAYOUT-812`

A rejected · B rejected · C rejected

### G1 layout

`0011010011` from R01 to R10. Ribs present · R03, R04, R06, R09, R10. Mass **158.381 g**. Cost index **169.320**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.93623652 | -0.38623652 | 241.81528 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.93623652 | -0.28623652 | 241.81528 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.07667200 | -0.52667200 | 278.08757 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `4cee401995fb0392bb7dcbb37f2cf705222d8e0a6d2a781a0ec68f1849ad1c76`
- C · `3fb0262cced42ac5b941458982282bad192a1b3e38682fd32b330746cac5bcd7`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
