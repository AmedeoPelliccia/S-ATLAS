[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 2 · G1

`AMPEL360/LAYOUT-2`

A rejected · B rejected · C rejected

### G1 layout

`0100000000` from R01 to R10. Ribs present · R02. Mass **145.776 g**. Cost index **110.628**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 4.01172638 | -3.46172638 | 561.32365 | 0 | tip deflection, nominal stress |
| B | Rejected | 4.01172638 | -3.36172638 | 561.32365 | 0 | tip deflection, nominal stress |
| C | Rejected | 4.61348534 | -4.06348534 | 645.52220 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `373c842cb90744af146b80c1fa5e11883aac200eae746ae6c05ad76c3f0b8598`
- C · `d2b86f819ac4a9c290554643a2be56b0f0153c22fb12f2b031a41bd6c663c658`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
