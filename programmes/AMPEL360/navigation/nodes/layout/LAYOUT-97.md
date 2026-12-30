[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 97 · G1

`AMPEL360/LAYOUT-97`

A rejected · B rejected · C rejected

### G1 layout

`1000011000` from R01 to R10. Ribs present · R01, R06, R07. Mass **150.769 g**. Cost index **153.373**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.29743398 | -0.74743398 | 311.58967 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.29743398 | -0.64743398 | 311.58967 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.49204908 | -0.94204908 | 358.32812 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e72c644680be478e2dc560c8c0f85a25df786c749e0cba541bb7176359e77d5c`
- C · `ba464eeff9555a338a0d41ec2108a245dd3c7184bd0e17ebeb11db225ba231aa`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
