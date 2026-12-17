[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 423 · G1

`AMPEL360/LAYOUT-423`

A dominated · B dominated · C rejected

### G1 layout

`1110010110` from R01 to R10. Ribs present · R01, R02, R03, R06, R08, R09. Mass **163.079 g**. Cost index **199.374**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.48427217 | 0.06572783 | 99.18450 | 0 | — |
| B | Dominated | 0.48427217 | 0.16572783 | 99.18450 | 0 | — |
| C | Rejected | 0.55691300 | -0.00691300 | 114.06217 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 48. Layout 921 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `59e6937ceaea9656ea3f2782853cf2da502ae4bf014dad63cfd3dc70b27cd45a`
- C · `5ad8c07e5845d370eb4e261bd38f74595da66a05df67cc4298189302300554ea`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
