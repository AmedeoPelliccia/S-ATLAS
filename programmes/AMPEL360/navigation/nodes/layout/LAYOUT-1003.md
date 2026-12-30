[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 1003 · G1

`AMPEL360/LAYOUT-1003`

A rejected · B rejected · C rejected

### G1 layout

`1101011111` from R01 to R10. Ribs present · R01, R02, R04, R06, R07, R08, R09, R10. Mass **170.630 g**. Cost index **217.783**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.42648718 | 0.12351282 | 70.86815 | 1 | access |
| B | Rejected | 0.42648718 | 0.22351282 | 70.86815 | 1 | access |
| C | Rejected | 0.49046026 | 0.05953974 | 81.49837 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `edf5319e81a63d0aa75eb6d6650eeb0217b293848ad561963b48fd2263302261`
- C · `3c6684e1ed070c224c34b6ea1f3d3ebb682e11a3940550a529d598acb365c65f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
