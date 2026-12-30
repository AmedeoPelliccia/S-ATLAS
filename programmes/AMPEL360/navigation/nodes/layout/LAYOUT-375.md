[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 375 · G1

`AMPEL360/LAYOUT-375`

A dominated · B dominated · C rejected

### G1 layout

`1110111010` from R01 to R10. Ribs present · R01, R02, R03, R05, R06, R07, R09. Mass **164.373 g**. Cost index **233.215**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.47942806 | 0.07057194 | 104.51983 | 0 | — |
| B | Dominated | 0.47942806 | 0.17057194 | 104.51983 | 0 | — |
| C | Rejected | 0.55134227 | -0.00134227 | 120.19781 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 77. Layout 886 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `d28e90d2d35be4ab519b59ec7dc2e7e4fd94b8b2f85c98cf26db45ea46a9d048`
- C · `58aaed71b171cac494434c384478c4b5bacf51b10f8f86fb25a878f68edd4a2b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 886 · G1](LAYOUT-886.md) · `LAYOUT-886`
