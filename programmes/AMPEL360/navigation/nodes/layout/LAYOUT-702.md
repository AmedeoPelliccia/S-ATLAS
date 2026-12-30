[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 702 · G1

`AMPEL360/LAYOUT-702`

A rejected · B rejected · C rejected

### G1 layout

`0111110101` from R01 to R10. Ribs present · R02, R03, R04, R05, R06, R08, R10. Mass **168.724 g**. Cost index **200.544**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.46589400 | 0.08410600 | 87.58957 | 1 | access |
| B | Rejected | 0.46589400 | 0.18410600 | 87.58957 | 1 | access |
| C | Rejected | 0.53577810 | 0.01422190 | 100.72800 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `0557c6f78d4116bdc97969115c4f6d90d834188f64dec2bf8ae588f5db41e29d`
- C · `e02e57b9977f6537caab5c42bf857058d57dbfd76dfd8ca3cd8c48f8feffeadd`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
