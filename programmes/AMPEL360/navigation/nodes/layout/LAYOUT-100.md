[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 100 · G1

`AMPEL360/LAYOUT-100`

A rejected · B rejected · C rejected

### G1 layout

`0010011000` from R01 to R10. Ribs present · R03, R06, R07. Mass **150.363 g**. Cost index **152.609**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.08910154 | -0.53910154 | 310.35063 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.08910154 | -0.43910154 | 310.35063 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.25246677 | -0.70246677 | 356.90322 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `bc8cbbe23283eb71674442006ed82572f302822393ce46ff0b25b5b46509a4fd`
- C · `b3a6b522c089d7056c03627186ac11a28717e2e9b92db812ba2f55a82f04093d`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
