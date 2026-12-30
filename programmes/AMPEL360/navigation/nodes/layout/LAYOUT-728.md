[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 728 · G1

`AMPEL360/LAYOUT-728`

A rejected · B rejected · C rejected

### G1 layout

`0001101101` from R01 to R10. Ribs present · R04, R05, R07, R08, R10. Mass **157.726 g**. Cost index **168.895**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.60845959 | -0.05845959 | 247.16028 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.60845959 | 0.04154041 | 247.16028 | 1 | nominal stress, access |
| C | Rejected | 0.69972853 | -0.14972853 | 284.23432 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `dde220d9af09fe9b527bfdf62e454d6691506a0209a5958c1dced0b1b0d8ea6b`
- C · `1b6c34e8d0943d0bc0a02f29a74e74d2c1eb02720b277a30dd00afc349fbdea0`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
