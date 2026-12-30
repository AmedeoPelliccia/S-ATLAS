[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 911 · G1

`AMPEL360/LAYOUT-911`

A rejected · B rejected · C rejected

### G1 layout

`1111000111` from R01 to R10. Ribs present · R01, R02, R03, R04, R08, R09, R10. Mass **167.038 g**. Cost index **213.948**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.76753391 | -0.21753391 | 234.44535 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.76753391 | -0.11753391 | 234.44535 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.88266399 | -0.33266399 | 269.61215 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d835b47e4391f2d8d93c4329158edfe9e1a3486908bb07180d0b4a9e60ae1573`
- C · `be7630f6e750fcf04662323b920691920daf39726f69c0746e4daf1889a0bd28`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
