[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 886 · G1

`AMPEL360/LAYOUT-886`

A dominated · B dominated · C dominated

### G1 layout

`0110111011` from R01 to R10. Ribs present · R02, R03, R05, R06, R07, R09, R10. Mass **164.009 g**. Cost index **214.479**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.44645716 | 0.10354284 | 85.97799 | 0 | — |
| B | Dominated | 0.44645716 | 0.20354284 | 85.97799 | 0 | — |
| C | Dominated | 0.51342573 | 0.03657427 | 98.87469 | 0 | — |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 69. Layout 921 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `1446df0a692c33c378a1611dd8c82a8454392fcc6b9f15f592436ee6166ec6e0`
- C · `11f27f5925ef5070bcbb4d85e513560cd422e853ef7a38603ce7511627394e94`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 921 · G1](LAYOUT-921.md) · `LAYOUT-921`

## Incoming relationships

- [Bracket 375 · G1](LAYOUT-375.md) → has as its last dominating layout → This node · `LAYOUT-375`
- [Bracket 859 · G1](LAYOUT-859.md) → has as its last dominating layout → This node · `LAYOUT-859`
- [Bracket 871 · G1](LAYOUT-871.md) → has as its last dominating layout → This node · `LAYOUT-871`
- [Bracket 919 · G1](LAYOUT-919.md) → has as its last dominating layout → This node · `LAYOUT-919`
