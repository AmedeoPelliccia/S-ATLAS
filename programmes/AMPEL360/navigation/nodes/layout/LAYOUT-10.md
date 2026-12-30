[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 10 · G1

`AMPEL360/LAYOUT-10`

A rejected · B rejected · C rejected

### G1 layout

`0101000000` from R01 to R10. Ribs present · R02, R04. Mass **150.909 g**. Cost index **119.964**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.94167370 | -2.39167370 | 534.71182 | 0 | tip deflection, nominal stress |
| B | Rejected | 2.94167370 | -2.29167370 | 534.71182 | 0 | tip deflection, nominal stress |
| C | Rejected | 3.38292476 | -2.83292476 | 614.91860 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ecdfe668c43b8667b89fda12858c5128e67fe378daa86c2037f9a27d5dcfede9`
- C · `abc49507029d1eb349cba0efe937272b5fe8529f07cdb942f392ea768881de31`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
