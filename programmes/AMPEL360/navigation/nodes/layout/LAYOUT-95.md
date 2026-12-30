[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 95 · G1

`AMPEL360/LAYOUT-95`

A rejected · B rejected · C rejected

### G1 layout

`1111101000` from R01 to R10. Ribs present · R01, R02, R03, R04, R05, R07. Mass **163.071 g**. Cost index **221.370**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.93637424 | -0.38637424 | 310.54572 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.93637424 | -0.28637424 | 310.54572 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.07683037 | -0.52683037 | 357.12758 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `7c63b599e4d52a359952512120a0627601c3a24d3aa8df544be65ca517347626`
- C · `027577f235e79b07fe28d0eaec7b0c95d87cf9000e62b4dfbc779eb7bb703199`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
