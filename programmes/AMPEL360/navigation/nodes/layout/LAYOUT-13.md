[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 13 · G1

`AMPEL360/LAYOUT-13`

A rejected · B rejected · C rejected

### G1 layout

`1011000000` from R01 to R10. Ribs present · R01, R03, R04. Mass **152.310 g**. Cost index **165.374**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.87118921 | -2.32118921 | 532.76735 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 2.87118921 | -2.22118921 | 532.76735 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 3.30186759 | -2.75186759 | 612.68246 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `43712666528c1d08904784a7f6dea402f4c787cc9fb43ba43f201dad931f0d20`
- C · `55e025e794fab058455cb44f5870c8b3210537c604057f7acc125e0aa1443d33`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
