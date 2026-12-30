[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 599 · G1

`AMPEL360/LAYOUT-599`

A dominated · B dominated · C rejected

### G1 layout

`1110101001` from R01 to R10. Ribs present · R01, R02, R03, R05, R07, R10. Mass **161.270 g**. Cost index **210.699**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.52390489 | 0.02609511 | 92.41646 | 0 | — |
| B | Dominated | 0.52390489 | 0.12609511 | 92.41646 | 0 | — |
| C | Rejected | 0.60249062 | -0.05249062 | 106.27893 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 43. Layout 921 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `c16bcbc18d9146db4f461d11e5b434e5a4e7e4d17dcbc2e32bfb82b67447845f`
- C · `c48068639e4f47547a54f4e98c9321c1ed843a6582e9ee186308fb29518e8068`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
