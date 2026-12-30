[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 209 · G1

`AMPEL360/LAYOUT-209`

A rejected · B rejected · C rejected

### G1 layout

`1000101100` from R01 to R10. Ribs present · R01, R05, R07, R08. Mass **152.957 g**. Cost index **175.795**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.23901572 | -0.68901572 | 298.31619 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.23901572 | -0.58901572 | 298.31619 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.42486808 | -0.87486808 | 343.06362 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `65842efb4da570ba545b5877bbba30eb6d21001bbbdc5dbd8bcb9b39c003a9cb`
- C · `3d5b9babe544c83f1f834e5f8d0daf4fcc7388ea576b53516884b44d83da572a`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
