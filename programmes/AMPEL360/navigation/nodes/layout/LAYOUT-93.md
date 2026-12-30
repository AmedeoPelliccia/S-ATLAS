[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 93 · G1

`AMPEL360/LAYOUT-93`

A rejected · B rejected · C rejected

### G1 layout

`1011101000` from R01 to R10. Ribs present · R01, R03, R04, R05, R07. Mass **157.490 g**. Cost index **204.242**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.95155131 | -0.40155131 | 310.51633 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.95155131 | -0.30155131 | 310.51633 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.09428401 | -0.54428401 | 357.09378 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `604d66dd09ef5a6bcdfbacfdda34113078113f450de38b6164a4af64ef3e1e10`
- C · `79d45e8c0c0ace9ec5cebb9b6f79d7428937f85ea858bd37f1601fe9de82850e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
