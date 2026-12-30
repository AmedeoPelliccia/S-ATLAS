[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 950 · G1

`AMPEL360/LAYOUT-950`

A dominated · B dominated · C dominated

### G1 layout

`0110110111` from R01 to R10. Ribs present · R02, R03, R05, R06, R08, R09, R10. Mass **165.521 g**. Cost index **204.461**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.43772488 | 0.11227512 | 85.54911 | 0 | — |
| B | Dominated | 0.43772488 | 0.21227512 | 85.54911 | 0 | — |
| C | Dominated | 0.50338361 | 0.04661639 | 98.38147 | 0 | — |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 68. Layout 921 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `281a4b2e3b542387e1dde0d388c459856bffdbad6a381856be2a62df4e1130bb`
- C · `5e7ae68e390c992815fb6ce19e7f48d57bf8cba9af43473e8d32779ca712b0ae`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 921 · G1](LAYOUT-921.md) · `LAYOUT-921`

## Incoming relationships

- [Bracket 875 · G1](LAYOUT-875.md) → has as its last dominating layout → This node · `LAYOUT-875`
