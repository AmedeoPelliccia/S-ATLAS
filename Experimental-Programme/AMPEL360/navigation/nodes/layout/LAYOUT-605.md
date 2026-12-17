[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 605 · G1

`AMPEL360/LAYOUT-605`

A rejected · B rejected · C rejected

### G1 layout

`1011101001` from R01 to R10. Ribs present · R01, R03, R04, R05, R07, R10. Mass **160.822 g**. Cost index **211.907**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.50473951 | 0.04526049 | 93.35669 | 1 | access |
| B | Rejected | 0.50473951 | 0.14526049 | 93.35669 | 1 | access |
| C | Rejected | 0.58045044 | -0.03045044 | 107.36019 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `2d9a7750454a37d385f4df0f3397fc6b19d8d48f05943bdbff82d6bd3836019b`
- C · `33fce8663e87908e21e72bb696f8d72ca4ec5a5215cfe083a2bd4832da17cc55`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
