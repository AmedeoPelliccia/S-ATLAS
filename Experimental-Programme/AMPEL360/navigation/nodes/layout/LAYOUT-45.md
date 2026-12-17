[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 45 · G1

`AMPEL360/LAYOUT-45`

A rejected · B rejected · C rejected

### G1 layout

`1011010000` from R01 to R10. Ribs present · R01, R03, R04, R06. Mass **156.814 g**. Cost index **175.802**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.84639671 | -1.29639671 | 449.97090 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.84639671 | -1.19639671 | 449.97090 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.12335622 | -1.57335622 | 517.46654 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `550c335c6ccdaea44a28a06502d9ce8212dab4bafa10fe656b944df83a1d0e3d`
- C · `4d311e404572ac4d511600d95821321985d19eb49960dc1faf70e5f1029c06c0`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
