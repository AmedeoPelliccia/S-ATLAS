[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 201 · G1

`AMPEL360/LAYOUT-201`

A rejected · B rejected · C rejected

### G1 layout

`1001001100` from R01 to R10. Ribs present · R01, R04, R07, R08. Mass **155.284 g**. Cost index **165.308**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.14702572 | -0.59702572 | 287.09984 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.14702572 | -0.49702572 | 287.09984 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.31907958 | -0.76907958 | 330.16482 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ef01e72edc814799dc6cba2deaeda3b0adcff983afc8cc7f13fdee3cfac17c5c`
- C · `747a2214a08480e1257a9c351d8129fd490eef493822301430a3211cd74d7258`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
