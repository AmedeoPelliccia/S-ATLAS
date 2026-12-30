[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 960 · G1

`AMPEL360/LAYOUT-960`

A rejected · B rejected · C rejected

### G1 layout

`0000001111` from R01 to R10. Ribs present · R07, R08, R09, R10. Mass **151.718 g**. Cost index **154.489**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.14859729 | -1.59859729 | 405.33919 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 2.14859729 | -1.49859729 | 405.33919 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.47088689 | -1.92088689 | 466.14007 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `cdab513c99ca60639aeaa9886ad37f16ad8841090b15a6bca2068217849f79bb`
- C · `742e7c680122f3fe1d1342093e39661e06992da85d0d29dbdf226e1fc910a0a5`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
