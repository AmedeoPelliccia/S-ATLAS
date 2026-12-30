[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 634 · G1

`AMPEL360/LAYOUT-634`

A dominated · B dominated · C rejected

### G1 layout

`0101111001` from R01 to R10. Ribs present · R02, R04, R05, R06, R07, R10. Mass **163.925 g**. Cost index **180.924**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.49016693 | 0.05983307 | 90.18465 | 0 | — |
| B | Dominated | 0.49016693 | 0.15983307 | 90.18465 | 0 | — |
| C | Rejected | 0.56369197 | -0.01369197 | 103.71235 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 25. Layout 922 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `d3e8de4d10a3bacf6994e6e04fcbb9923711d73716842456c94f0af7ed0c2616`
- C · `899dd0c52ac5750470e593372394e8098e621c1a99c057cc4edafbbe9e681f2f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 922 · G1](LAYOUT-922.md) · `LAYOUT-922`
