[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 378 · G1

`AMPEL360/LAYOUT-378`

A dominated · B dominated · C rejected

### G1 layout

`0101111010` from R01 to R10. Ribs present · R02, R04, R05, R06, R07, R09. Mass **162.523 g**. Cost index **186.513**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.49663362 | 0.05336638 | 104.19770 | 0 | — |
| B | Dominated | 0.49663362 | 0.15336638 | 104.19770 | 0 | — |
| C | Rejected | 0.57112867 | -0.02112867 | 119.82735 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 26. Layout 409 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `a5e1b230bcf170841cb2c484a71c038114350551ffb86cab357989e9eae5fd94`
- C · `ddf50975a18ad4734624f313b03151a35582c97ef5652e11ff17d11c86b1aad4`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 409 · G1](LAYOUT-409.md) · `LAYOUT-409`
