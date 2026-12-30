[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 506 · G1

`AMPEL360/LAYOUT-506`

A rejected · B rejected · C rejected

### G1 layout

`0101111110` from R01 to R10. Ribs present · R02, R04, R05, R06, R07, R08, R09. Mass **166.410 g**. Cost index **202.039**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.44666463 | 0.10333537 | 94.86673 | 1 | access |
| B | Rejected | 0.44666463 | 0.20333537 | 94.86673 | 1 | access |
| C | Rejected | 0.51366433 | 0.03633567 | 109.09674 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `14deb9905175a704b67424f38cac5c2d0fc4ba952abed7fb9a9a27e9cac14e31`
- C · `db1aa30b5a4e1084eac35cf7da997cdc363ebcacfabb78841e88bb46c2ff3939`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
