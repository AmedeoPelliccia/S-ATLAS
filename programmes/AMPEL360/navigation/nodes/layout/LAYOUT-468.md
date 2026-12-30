[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 468 · G1

`AMPEL360/LAYOUT-468`

A rejected · B rejected · C rejected

### G1 layout

`0010101110` from R01 to R10. Ribs present · R03, R05, R07, R08, R09. Mass **154.479 g**. Cost index **188.285**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.62439452 | -0.07439452 | 249.17072 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.62439452 | 0.02560548 | 249.17072 | 1 | nominal stress, access |
| C | Rejected | 0.71805370 | -0.16805370 | 286.54633 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c950e8982fc451bce6b4437ffd65b3e806627b7438f070a376634f08a73adff9`
- C · `158e69931c1aa50b8b9df1de152f8492976c11e110826774d447a0f552f88054`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
