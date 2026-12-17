[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 797 · G1

`AMPEL360/LAYOUT-797`

A rejected · B rejected · C rejected

### G1 layout

`1011100011` from R01 to R10. Ribs present · R01, R03, R04, R05, R09, R10. Mass **160.376 g**. Cost index **210.117**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.82957429 | -0.27957429 | 248.12388 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.82957429 | -0.17957429 | 248.12388 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.95401043 | -0.40401043 | 285.34246 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `3072bccd2c1277fd0303bc2bcd11da140fccbd12a1ea15938eea2da854c5e669`
- C · `9f273fab8b172218325e33606e7af9bac56af437c265123005899be15c15fb55`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
